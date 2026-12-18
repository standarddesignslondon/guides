/* =========================================================================
   Canvas Bridge v1.0
   Photoshop UXP panel. Talks to the Canvas Bridge helper on this Mac
   (http://localhost:47652), which in turn talks to the Canvas Bridge
   Chrome extension.
     - Chrome asks for the canvas  -> flattened PNG copy is exported and sent
     - Chrome sends an image       -> placed as a new layer in the active doc
   ========================================================================= */

const { app, core, action, constants } = require("photoshop");
const uxp = require("uxp");
const fs = uxp.storage.localFileSystem;
const formats = uxp.storage.formats;

const HELPER = "http://localhost:47652";
const HDR = { "X-Canvas-Bridge": "1" };

const $ = (id) => document.getElementById(id);
const els = {};
["dot", "conn", "retryBtn", "placeMode", "exportEdge", "status", "log"]
  .forEach((id) => (els[id] = $(id)));

/* ---------------------------------------------------------- settings -- */

function settings() {
  return {
    placeMode: els.placeMode.value || "fit",
    exportEdge: parseInt(els.exportEdge.value, 10) || 0
  };
}
function persist() {
  localStorage.setItem("cb.placeMode", els.placeMode.value);
  localStorage.setItem("cb.exportEdge", els.exportEdge.value);
}
function restore() {
  const p = localStorage.getItem("cb.placeMode");
  const e = localStorage.getItem("cb.exportEdge");
  if (p) els.placeMode.value = p;
  if (e) els.exportEdge.value = e;
}

/* ---------------------------------------------------------------- ui -- */

function status(msg, isErr) {
  els.status.textContent = msg;
  els.status.className = isErr ? "err" : "";
}
const logLines = [];
function logLine(msg) {
  const t = new Date();
  const hh = String(t.getHours()).padStart(2, "0");
  const mm = String(t.getMinutes()).padStart(2, "0");
  logLines.unshift(`${hh}:${mm}  ${msg}`);
  logLines.length = Math.min(logLines.length, 8);
  els.log.textContent = logLines.join("\n");
}
function setConnected(on, text) {
  els.dot.className = on ? "on" : "";
  els.conn.textContent = text;
}

/* ------------------------------------------------------ photoshop ops -- */

async function batchPlay(cmds) {
  return action.batchPlay(cmds, { synchronousExecution: false });
}

/* Flattened PNG copy of the active document. Returns an ArrayBuffer. */
async function exportCanvasPng() {
  let bytes = null;
  await core.executeAsModal(async () => {
    const doc = app.activeDocument;
    if (!doc) throw new Error("No document is open in Photoshop.");
    const dup = await doc.duplicate("Canvas Bridge export");
    try {
      await dup.flatten();
      // PNG needs RGB, 8 or 16 bit. Convert anything else on the copy only.
      try {
        if (dup.mode !== constants.DocumentMode.RGB) {
          await dup.changeMode(constants.ChangeMode.RGB);
        }
      } catch (e) { /* already RGB */ }
      try {
        if (dup.bitsPerChannel === constants.BitsPerChannelType.THIRTYTWO) {
          dup.bitsPerChannel = constants.BitsPerChannelType.EIGHT;
        }
      } catch (e) { /* fine */ }
      const edge = settings().exportEdge;
      const longEdge = Math.max(dup.width, dup.height);
      if (edge && longEdge > edge) {
        const s = edge / longEdge;
        await dup.resizeImage(Math.round(dup.width * s), Math.round(dup.height * s));
      }
      const tmp = await fs.getTemporaryFolder();
      const file = await tmp.createFile("canvas-bridge-export.png", { overwrite: true });
      await dup.saveAs.png(file, { compression: 3 }, true);
      bytes = await file.read({ format: formats.binary });
    } finally {
      await dup.closeWithoutSaving();
      try { app.activeDocument = doc; } catch (e) {}
    }
  }, { commandName: "Canvas Bridge: export canvas" });
  return bytes;
}

function safeLayerName(name) {
  const n = (name || "Chrome image").replace(/[\r\n\t]+/g, " ").trim();
  return n.length > 60 ? n.slice(0, 57) + "…" : n;
}

/* Put an image file into the active document as a new layer. */
async function placeImageFile(file, layerName) {
  let note = "";
  await core.executeAsModal(async (ctx) => {
    const target = app.activeDocument;
    if (!target) {
      // Nothing open: just open the image as its own document.
      await app.open(file);
      note = "No document was open, so the image opened as a new document.";
      return;
    }
    const tw = target.width, th = target.height;
    const mode = settings().placeMode;

    const src = await app.open(file);
    try {
      // GIFs open in Indexed colour; layers can't move between docs from that.
      try {
        if (src.mode === constants.DocumentMode.INDEXEDCOLOR) {
          await src.changeMode(constants.ChangeMode.RGB);
        }
      } catch (e) {}
      if (src.layers.length > 1) await src.flatten();
      const sw = src.width, sh = src.height;
      if (mode === "fit") {
        const s = Math.min(tw / sw, th / sh);
        if (Math.abs(s - 1) > 0.001) {
          await src.resizeImage(Math.max(1, Math.round(sw * s)), Math.max(1, Math.round(sh * s)));
        }
      }
      // Same ppi so the cross-document duplicate keeps the pixel size.
      try { src.resolution = target.resolution; } catch (e) {}

      app.activeDocument = target;
      const suspension = await ctx.hostControl.suspendHistory({
        documentID: target.id,
        name: "Canvas Bridge: place image"
      });
      try {
        const layer = await src.layers[0].duplicate(target);
        layer.name = safeLayerName(layerName);
        const b = layer.bounds;
        const lw = b.right - b.left, lh = b.bottom - b.top;
        const dx = (tw - lw) / 2 - b.left;
        const dy = (th - lh) / 2 - b.top;
        if (Math.abs(dx) > 0.5 || Math.abs(dy) > 0.5) await layer.translate(dx, dy);
        note = `Placed as "${layer.name}" (${Math.round(lw)} x ${Math.round(lh)} px). Cmd+Z removes it.`;
      } finally {
        await ctx.hostControl.resumeHistory(suspension);
      }
    } finally {
      await src.closeWithoutSaving();
      try { app.activeDocument = target; } catch (e) {}
    }
  }, { commandName: "Canvas Bridge: place image" });
  return note;
}

/* ------------------------------------------------------- event loop -- */

async function handleExport(req) {
  try {
    status("Chrome asked for the canvas. Exporting…");
    const bytes = await exportCanvasPng();
    const r = await fetch(`${HELPER}/panel/canvas?req=${encodeURIComponent(req)}`, {
      method: "POST",
      headers: { ...HDR, "Content-Type": "image/png" },
      body: bytes
    });
    if (!r.ok) throw new Error(`helper answered ${r.status}`);
    const kb = Math.round(bytes.byteLength / 1024);
    status(`Canvas sent to Chrome (${kb} KB).`);
    logLine("Canvas sent to Chrome");
  } catch (e) {
    const msg = (e && e.message) || String(e);
    status(`Couldn't export the canvas: ${msg}`, true);
    logLine("Canvas export failed");
    try {
      await fetch(`${HELPER}/panel/error?req=${encodeURIComponent(req)}`, {
        method: "POST", headers: HDR, body: msg
      });
    } catch (e2) {}
  }
}

async function handleImage(ev) {
  try {
    status(`Receiving image from Chrome…`);
    const r = await fetch(`${HELPER}/panel/image/${encodeURIComponent(ev.id)}`, { headers: HDR });
    if (!r.ok) throw new Error(`helper answered ${r.status}`);
    const buf = await r.arrayBuffer();
    const tmp = await fs.getTemporaryFolder();
    const file = await tmp.createFile(`canvas-bridge-in-${Date.now()}.${ev.ext || "png"}`, { overwrite: true });
    await file.write(buf, { format: formats.binary });
    const note = await placeImageFile(file, ev.name);
    status(note);
    logLine(`Placed: ${safeLayerName(ev.name)}`);
    try { await file.delete(); } catch (e) {}
  } catch (e) {
    status(`Couldn't place the image: ${(e && e.message) || e}`, true);
    logLine("Image place failed");
  }
}

let loopRunning = false;
let loopGen = 0;

async function pollLoop() {
  if (loopRunning) return;
  loopRunning = true;
  const myGen = ++loopGen;
  let failures = 0;
  while (myGen === loopGen) {
    try {
      const r = await fetch(`${HELPER}/panel/events?wait=25`, { headers: HDR });
      failures = 0;
      setConnected(true, "Connected to the helper");
      if (r.status === 204) continue;
      if (!r.ok) throw new Error(`helper answered ${r.status}`);
      const ev = await r.json();
      if (ev.type === "export") await handleExport(ev.req);
      else if (ev.type === "image") await handleImage(ev);
    } catch (e) {
      failures++;
      const msg = (e && e.message) || String(e);
      setConnected(false, failures > 1
        ? "Helper not reachable. Is it running?"
        : "Reconnecting…");
      if (failures === 2) {
        status(`Can't reach the Canvas Bridge helper at ${HELPER}.\n${msg}`, true);
      }
      await new Promise((res) => setTimeout(res, Math.min(10000, 1500 * failures)));
    }
  }
  loopRunning = false;
}

/* ---------------------------------------------------------------- init -- */

els.placeMode.addEventListener("change", persist);
els.exportEdge.addEventListener("change", persist);
els.retryBtn.addEventListener("click", () => {
  loopGen++;              // stop the current loop after its pending request
  loopRunning = false;
  status("Retrying…");
  pollLoop();
});

restore();
pollLoop();
