/* Canvas Bridge - Chrome extension service worker. */

const HELPER = "http://localhost:47652";
const HDR = { "X-Canvas-Bridge": "1" };

/* ------------------------------------------------------------ menus -- */

chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.removeAll(() => {
    chrome.contextMenus.create({
      id: "cb-send-image",
      title: "Send image to Photoshop",
      contexts: ["image", "page", "link", "video", "frame"]
    });
    chrome.contextMenus.create({
      id: "cb-attach-canvas",
      title: "Attach Photoshop canvas here",
      contexts: ["editable", "page", "frame"]
    });
  });
});

chrome.contextMenus.onClicked.addListener((info, tab) => {
  if (!tab || tab.id == null) return;
  if (info.menuItemId === "cb-send-image") sendImage(info, tab);
  if (info.menuItemId === "cb-attach-canvas") attachCanvas(tab, info.frameId || 0, false);
});

chrome.commands.onCommand.addListener((cmd, tab) => {
  if (cmd === "attach-canvas" && tab) attachCanvas(tab, null, false);
});

chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
  if (msg && msg.type === "cb-popup-attach") {
    chrome.tabs.query({ active: true, currentWindow: true }, ([tab]) => {
      if (tab) attachCanvas(tab, 0, true);
    });
  }
  if (msg && msg.type === "cb-status") {
    helperStatus().then(sendResponse);
    return true;
  }
});

/* ---------------------------------------------------------- helpers -- */

function abToB64(buf) {
  const u8 = new Uint8Array(buf);
  let s = "";
  const CH = 0x8000;
  for (let i = 0; i < u8.length; i += CH) {
    s += String.fromCharCode.apply(null, u8.subarray(i, i + CH));
  }
  return btoa(s);
}

function b64ToU8(b64) {
  const bin = atob(b64);
  const u8 = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
  return u8;
}

async function helperStatus() {
  try {
    const r = await fetch(`${HELPER}/status`, { headers: HDR });
    if (!r.ok) return { helper: false, error: `helper answered ${r.status}` };
    const j = await r.json();
    return { helper: true, panel: !!j.panelConnected, version: j.version };
  } catch (e) {
    return { helper: false, error: String((e && e.message) || e) };
  }
}

/* Small message in the corner of the page. */
async function toast(tabId, frameId, text, kind) {
  try {
    await chrome.scripting.executeScript({
      target: frameId != null ? { tabId, frameIds: [frameId] } : { tabId },
      func: (text, kind) => {
        const id = "__canvas_bridge_toast";
        let el = document.getElementById(id);
        if (!el) {
          el = document.createElement("div");
          el.id = id;
          el.style.cssText = [
            "position:fixed", "right:16px", "bottom:16px", "z-index:2147483647",
            "max-width:340px", "padding:10px 14px", "border-radius:6px",
            "font:13px/1.4 -apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif",
            "box-shadow:0 4px 18px rgba(0,0,0,.35)", "transition:opacity .3s"
          ].join(";");
          (document.body || document.documentElement).appendChild(el);
        }
        el.textContent = text;
        el.style.background = kind === "err" ? "#5a1d1d" : "#1e1e1e";
        el.style.color = "#f2f2f2";
        el.style.opacity = "1";
        clearTimeout(el.__t);
        el.__t = setTimeout(() => { el.style.opacity = "0"; setTimeout(() => el.remove(), 400); },
          kind === "busy" ? 60000 : 4500);
      },
      args: [text, kind || "ok"]
    });
  } catch (e) { /* page doesn't allow scripts (e.g. chrome:// pages) */ }
}

/* --------------------------------------------- Chrome -> Photoshop -- */

async function grabInPage(tabId, frameId, url) {
  // Runs inside the page, so blob: URLs, same-origin and logged-in images work.
  const [res] = await chrome.scripting.executeScript({
    target: { tabId, frameIds: [frameId || 0] },
    world: "MAIN",
    func: async (url) => {
      const toB64 = async (blob) => {
        const buf = await blob.arrayBuffer();
        const u8 = new Uint8Array(buf);
        let s = "";
        for (let i = 0; i < u8.length; i += 0x8000) s += String.fromCharCode.apply(null, u8.subarray(i, i + 0x8000));
        return { b64: btoa(s), type: blob.type };
      };
      try {
        const r = await fetch(url, { credentials: "include" });
        if (r.ok) return await toB64(await r.blob());
      } catch (e) { /* fall through to canvas */ }
      // Last resort: draw the on-page image into a canvas.
      const img = [...document.images].find((i) => (i.currentSrc || i.src) === url);
      if (img && img.complete && img.naturalWidth) {
        try {
          const c = document.createElement("canvas");
          c.width = img.naturalWidth; c.height = img.naturalHeight;
          c.getContext("2d").drawImage(img, 0, 0);
          const blob = await new Promise((ok) => c.toBlob(ok, "image/png"));
          if (blob) return await toB64(blob);
        } catch (e) { /* cross-origin image without CORS */ }
      }
      return null;
    },
    args: [url]
  });
  if (!res || !res.result) return null;
  return { bytes: b64ToU8(res.result.b64), type: res.result.type };
}

async function fetchImage(url, tab, frameId) {
  if (/^https?:/i.test(url)) {
    try {
      const r = await fetch(url, { credentials: "include" });
      if (r.ok) {
        const blob = await r.blob();
        if (blob.size > 0 && (!blob.type || blob.type.startsWith("image/") || blob.type === "application/octet-stream")) {
          return { bytes: new Uint8Array(await blob.arrayBuffer()), type: blob.type };
        }
      }
    } catch (e) { /* try from inside the page */ }
  }
  if (/^data:/i.test(url)) {
    const m = url.match(/^data:([^;,]+)?(;base64)?,(.*)$/i);
    if (m && m[2]) return { bytes: b64ToU8(m[3]), type: m[1] || "image/png" };
  }
  return grabInPage(tab.id, frameId, url);
}

async function sendImage(info, tab) {
  const frameId = info.frameId || 0;
  let url = info.mediaType === "image" ? info.srcUrl : null;
  if (!url) {
    try {
      const last = await chrome.tabs.sendMessage(tab.id, { type: "cb-last-image" }, { frameId });
      if (last && last.url) url = last.url;
    } catch (e) { /* content script not in this tab yet (reload the page) */ }
  }
  if (!url && info.srcUrl) url = info.srcUrl;
  if (!url) {
    toast(tab.id, frameId, "Canvas Bridge: no image found under the pointer. If this tab was open before the extension was installed, reload it.", "err");
    return;
  }
  toast(tab.id, frameId, "Sending to Photoshop…", "busy");
  try {
    const img = await fetchImage(url, tab, frameId);
    if (!img || !img.bytes || !img.bytes.length) throw new Error("Couldn't download that image.");
    const r = await fetch(`${HELPER}/image`, {
      method: "POST",
      headers: {
        ...HDR,
        "Content-Type": img.type || "application/octet-stream",
        "X-Source-Url": encodeURIComponent(url.startsWith("data:") ? tab.url || "" : url),
        "X-Page-Title": encodeURIComponent(tab.title || "")
      },
      body: img.bytes
    });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(j.error || `helper answered ${r.status}`);
    if (j.panelConnected) {
      toast(tab.id, frameId, "Sent to Photoshop.");
    } else {
      toast(tab.id, frameId, "Sent, but the Canvas Bridge panel isn't open in Photoshop. Open it within 15 minutes and the image will be placed.", "err");
    }
  } catch (e) {
    toast(tab.id, frameId, `Canvas Bridge: ${helperHint(e)}`, "err");
  }
}

function helperHint(e) {
  const m = String((e && e.message) || e);
  if (/Failed to fetch|NetworkError|ERR_CONNECTION/i.test(m)) {
    return "can't reach the helper on this Mac. Is it running? (see the README)";
  }
  return m;
}

/* --------------------------------------------- Photoshop -> Chrome -- */

async function attachCanvas(tab, frameId, fromPopup) {
  const busyFrame = frameId == null ? 0 : frameId;
  toast(tab.id, busyFrame, "Getting the canvas from Photoshop…", "busy");
  let b64;
  try {
    const r = await fetch(`${HELPER}/canvas?wait=60`, { headers: HDR });
    if (!r.ok) {
      const j = await r.json().catch(() => ({}));
      throw new Error(j.error || `helper answered ${r.status}`);
    }
    b64 = abToB64(await r.arrayBuffer());
  } catch (e) {
    toast(tab.id, busyFrame, `Canvas Bridge: ${helperHint(e)}`, "err");
    return;
  }

  const stamp = new Date().toISOString().replace(/[-:]/g, "").slice(0, 15);
  const filename = `photoshop-canvas-${stamp}.png`;
  const target = frameId == null
    ? { tabId: tab.id, allFrames: true }
    : { tabId: tab.id, frameIds: [frameId] };

  let results = [];
  try {
    results = await chrome.scripting.executeScript({
      target,
      world: "MAIN",
      func: attachInPage,
      args: [b64, filename, frameId == null, fromPopup]
    });
  } catch (e) {
    toast(tab.id, busyFrame, `Canvas Bridge: can't attach on this page (${e.message || e}).`, "err");
    return;
  }
  const hit = results.map((x) => x && x.result).find((x) => x && !x.skipped);
  const where = results.find((x) => x && x.result && !x.result.skipped);
  const tf = where ? where.frameId : busyFrame;
  if (!hit) {
    toast(tab.id, busyFrame, "Canvas Bridge: click in the prompt box first, then try again.", "err");
  } else if (hit.ok && hit.how === "clipboard") {
    toast(tab.id, tf, "This page didn't take the file directly, so the canvas is on your clipboard. Press Cmd+V in the prompt box.");
  } else if (hit.ok) {
    toast(tab.id, tf, `Canvas attached (${hit.how}).`);
  } else {
    toast(tab.id, tf, `Canvas Bridge: couldn't attach (${hit.error || "unknown"}).`, "err");
  }
}

/* Runs in the page. Tries, in order: a paste event, a drop event, the
   page's file input, and finally the clipboard. */
async function attachInPage(b64, filename, onlyIfFocused, fromPopup) {
  if (onlyIfFocused && !document.hasFocus()) return { skipped: true };
  const bin = atob(b64);
  const u8 = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
  const file = new File([u8], filename, { type: "image/png", lastModified: Date.now() });
  const mkDT = () => { const dt = new DataTransfer(); dt.items.add(file); return dt; };

  const deepActive = () => {
    let el = document.activeElement;
    while (el && el.shadowRoot && el.shadowRoot.activeElement) el = el.shadowRoot.activeElement;
    return el && el !== document.body && el !== document.documentElement ? el : null;
  };
  const isEditable = (el) => el && (el.isContentEditable || el.tagName === "TEXTAREA" ||
    (el.tagName === "INPUT" && /^(text|search|)$/i.test(el.type || "")));

  let target = deepActive();
  if (!isEditable(target)) {
    const guess = document.querySelector("#prompt-textarea, [contenteditable='true'][role='textbox'], [contenteditable='true'], textarea");
    if (guess) { try { guess.focus(); } catch (e) {} target = guess; }
    else if (!fromPopup && onlyIfFocused) target = null;
  }

  // 1. Paste
  if (target) {
    const ev = new ClipboardEvent("paste", { clipboardData: mkDT(), bubbles: true, cancelable: true, composed: true });
    target.dispatchEvent(ev);
    if (ev.defaultPrevented) return { ok: true, how: "paste" };
  }

  // 2. Drop
  const dropTarget = target || document.querySelector("main") || document.body;
  if (dropTarget) {
    const dt = mkDT();
    const opts = { dataTransfer: dt, bubbles: true, cancelable: true, composed: true };
    dropTarget.dispatchEvent(new DragEvent("dragenter", opts));
    dropTarget.dispatchEvent(new DragEvent("dragover", opts));
    const drop = new DragEvent("drop", opts);
    dropTarget.dispatchEvent(drop);
    if (drop.defaultPrevented) return { ok: true, how: "drop" };
  }

  // 3. File input
  const inputs = [...document.querySelectorAll("input[type='file']")];
  const inp = inputs.find((i) => /image|\*/i.test(i.accept || "*")) || inputs[0];
  if (inp) {
    inp.files = mkDT().files;
    inp.dispatchEvent(new Event("input", { bubbles: true }));
    inp.dispatchEvent(new Event("change", { bubbles: true }));
    return { ok: true, how: "upload field" };
  }

  // 4. Clipboard
  try {
    await navigator.clipboard.write([new ClipboardItem({ "image/png": file })]);
    return { ok: true, how: "clipboard" };
  } catch (e) {
    return { ok: false, error: e.message || String(e) };
  }
}
