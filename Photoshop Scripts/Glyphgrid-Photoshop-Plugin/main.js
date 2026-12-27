"use strict";
/* Glyphgrid 1.0.0: a picture as rows and columns of characters, set in a font of your choice.
   Each character of the set is typeset by Photoshop (createTextLayer, PS 24.2+), rasterised and read back, so the
   matching and the pixel output use the font exactly as Photoshop draws it. */
const { app, core, action, imaging, constants } = require("photoshop");
const batchPlay = action.batchPlay;
const GG = require("./gg_core.js");

const $ = (id) => document.getElementById(id);
const clamp = (v, a, b) => v < a ? a : v > b ? b : v;
function setStatus(t, err) { const s = $("status"); s.textContent = t; s.className = err ? "err" : ""; }

// ------------------------------------------------------------------ settings kept between sessions
const KEEP = ["font", "set", "chars", "cols", "rows", "autoRows", "size", "lineSp", "border", "shape", "detail", "even", "dither", "source", "auto", "contrast", "brightness", "gamma", "scheme", "fg", "bg", "output"];
function save() { try { const o = {}; for (const id of KEEP) { const el = $(id); o[id] = el.type === "checkbox" ? el.checked : el.value; } localStorage.setItem("glyphgrid.state", JSON.stringify(o)); } catch (e) { /* storage unavailable */ } }
function restore() { try { const o = JSON.parse(localStorage.getItem("glyphgrid.state") || "null"); if (!o) return; for (const id of KEEP) { const el = $(id); if (!el || o[id] === undefined) continue; if (el.type === "checkbox") el.checked = !!o[id]; else el.value = o[id]; } } catch (e) { /* ignore */ } }
function showVals() { for (const id of ["lineSp", "shape", "contrast", "brightness", "gamma"]) $(id + "_v").textContent = parseFloat($(id).value).toFixed(2); }

// ------------------------------------------------------------------ character sets
function fillSets() { const s = $("set"); s.innerHTML = ""; for (const k in GG.SETS) { const o = document.createElement("option"); o.value = k; o.textContent = GG.SETS[k].label; s.appendChild(o); } }
function setChanged() { const k = $("set").value; if (GG.SETS[k] && GG.SETS[k].chars !== null) $("chars").value = GG.SETS[k].chars; save(); }
function charsEdited() { const k = $("set").value; if (!GG.SETS[k] || GG.SETS[k].chars !== $("chars").value) $("set").value = "custom"; save(); }

// ------------------------------------------------------------------ colours
function schemeChanged() { const s = $("scheme").value; if (s === "screen") { $("fg").value = "FFFFFF"; $("bg").value = "000000"; } else if (s === "paper") { $("fg").value = "000000"; $("bg").value = "FFFFFF"; } save(); }
function hex(s, d) { const m = /^#?([0-9a-f]{6})$/i.exec((s || "").trim()); const v = m ? m[1] : d; return [parseInt(v.slice(0, 2), 16), parseInt(v.slice(2, 4), 16), parseInt(v.slice(4, 6), 16)]; }
const lumOf = (c) => (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / 255;
function solid(c) { const s = new app.SolidColor(); s.rgb.red = c[0]; s.rgb.green = c[1]; s.rgb.blue = c[2]; return s; }

// ------------------------------------------------------------------ font list (same approach as VideoLook: read only when asked)
let FONTS = null;
async function loadFontList() {
    setStatus("Loading your font list…");
    const out = {}; const add = (fam, ps, sty) => { if (fam && ps) (out[fam] = out[fam] || []).push([ps, sty || ps]); };
    try {
        const r = await batchPlay([{ _obj: "get", _target: [{ _property: "fontList" }, { _ref: "application", _enum: "ordinal", _value: "targetEnum" }] }], {});
        const fl = r && r[0] && r[0].fontList;
        if (fl) { const keys = Object.keys(fl), find = (re) => { const k = keys.find(x => re.test(x) && Array.isArray(fl[x])); return k ? fl[k] : null; };
            const ps = find(/postscript/i), fam = find(/family/i), sty = find(/style/i); if (ps && fam) for (let i = 0; i < ps.length; i++) add(fam[i], ps[i], sty ? sty[i] : ""); }
    } catch (e) { /* fall back below */ }
    if (!Object.keys(out).length) {
        let n = 0; try { n = app.fonts.length; } catch (e) { n = 0; }
        for (let i = 0; i < n; i++) { try { const f = app.fonts[i]; add(f.family, f.postScriptName, f.style); } catch (e) { /* skip */ } if (i % 50 === 49) await new Promise(r => setTimeout(r, 0)); }
    }
    if (!Object.keys(out).length) { setStatus("Couldn't read the font list from Photoshop. Type a PostScript name instead.", true); return; }
    for (const f in out) out[f].sort((a, b) => a[1].localeCompare(b[1]));
    FONTS = out; fillFamilies(); setStatus(Object.keys(out).length + " font families loaded.");
}
function fillFamilies() {
    if (!FONTS) return; const f = ($("famFilter").value || "").toLowerCase(), s = $("fam"); s.innerHTML = "";
    const fams = Object.keys(FONTS).filter(x => !f || x.toLowerCase().indexOf(f) >= 0).sort((a, b) => a.localeCompare(b));
    const cur = $("font").value; let pick = "";
    for (const fam of fams) { const o = document.createElement("option"); o.value = fam; o.textContent = fam; s.appendChild(o); if (FONTS[fam].some(p => p[0] === cur)) pick = fam; }
    if (pick) s.value = pick; fillFaces(true);
}
function fillFaces(keep) {
    const s = $("face"); s.innerHTML = ""; const fam = $("fam").value; if (!FONTS || !FONTS[fam]) return;
    for (const [ps, sty] of FONTS[fam]) { const o = document.createElement("option"); o.value = ps; o.textContent = sty; s.appendChild(o); }
    if (keep && FONTS[fam].some(p => p[0] === $("font").value)) s.value = $("font").value; else { $("font").value = s.value; save(); }
}

// ------------------------------------------------------------------ measuring the font
let CACHE = null; // { key, caps, adv, mono, size, usedFont }
function inkRuns(cov, w, h) { // rows that hold ink, grouped into runs [top, bottom]
    const runs = []; let start = -1;
    for (let y = 0; y < h; y++) { let any = false; for (let x = 0; x < w; x++) if (cov[y * w + x] > 0.05) { any = true; break; }
        if (any && start < 0) start = y; if (!any && start >= 0) { runs.push([start, y - 1]); start = -1; } }
    if (start >= 0) runs.push([start, h - 1]);
    return runs;
}
function rightEdge(cov, w, y0, y1) { let r = -1; for (let y = y0; y <= y1; y++) for (let x = w - 1; x > r; x--) if (cov[y * w + x] > 0.05) { r = x; break; } return r; }
function leftEdge(cov, w, y0, y1) { let l = w; for (let y = y0; y <= y1; y++) for (let x = 0; x < l; x++) if (cov[y * w + x] > 0.05) { l = x; break; } return l; }
async function readCoverage(doc, layerID, b) { // coverage 0..1 of a rasterised text layer inside bounds b
    const got = await imaging.getPixels({ documentID: doc.id, layerID, componentSize: 8, colorSpace: "RGB", sourceBounds: b });
    const img = got.imageData, d = await img.getData({ chunky: true }), w = img.width, h = img.height, c = img.components, sb = got.sourceBounds;
    const W = b.right - b.left, H = b.bottom - b.top, cov = new Float32Array(W * H);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const X = sb.left - b.left + x, Y = sb.top - b.top + y; if (X < 0 || X >= W || Y < 0 || Y >= H) continue; const o = (y * w + x) * c;
        cov[Y * W + X] = c === 4 ? d[o + 3] / 255 : 1 - (d[o] + d[o + 1] + d[o + 2]) / 765; } // black type: alpha, or darkness if no alpha came back
    img.dispose(); return cov;
}
async function makeText(doc, contents, font, S, x, y, leading) {
    const lay = await doc.createTextLayer({ name: "Glyphgrid measuring (temporary)", contents, fontName: font, fontSize: S, position: { x, y }, textColor: solid([0, 0, 0]) });
    let used = font; try { const cs = lay.textItem.characterStyle; if (leading) { cs.useAutoLeading = false; cs.leading = leading; } used = cs.font || font; } catch (e) { /* older API */ }
    return { lay, used };
}
/* Set the measuring lines in one text layer, one per line: "M" x 61, "i" x 60 + "M", "M", then each character.
   The M lines give the advance (right edges), whether the font is monospaced, and the true baselines and line step. */
async function measureFont(chars, font, S) {
    const key = [font, S, chars.join("\u0001")].join("|");
    if (CACHE && CACHE.key === key) return CACHE;
    const Ls = Math.round(2.5 * S), n = chars.length, X0 = 2 * S, Y0 = 2 * S;
    const W = 66 * S, H = Y0 + (n + 3) * Ls + 2 * S, origin = app.activeDocument;
    const tmp = await app.documents.add({ width: W, height: H, resolution: 72, mode: "RGBColorMode", fill: "white" });
    try {
        const lines = ["M".repeat(61), "i".repeat(60) + "M", "M"].concat(chars);
        const { lay, used } = await makeText(tmp, lines.join("\r"), font, S, X0, Y0, Ls);
        await lay.rasterize(constants.RasterizeType.ENTIRELAYER);
        const top = await readCoverage(tmp, lay.id, { left: 0, top: 0, right: W, bottom: Math.min(H, Y0 + 3 * Ls) });
        const runs = inkRuns(top, W, Math.min(H, Y0 + 3 * Ls));
        let caps = null, adv, mono, lstep;
        if (runs.length >= 3) {
            const b0 = runs[0][1] + 1, b2 = runs[2][1] + 1; lstep = (b2 - b0) / 2;
            const r0 = rightEdge(top, W, runs[0][0], runs[0][1]), r1 = rightEdge(top, W, runs[1][0], runs[1][1]), r2 = rightEdge(top, W, runs[2][0], runs[2][1]);
            adv = (r0 - r2) / 60; mono = Math.abs(r0 - r1) <= Math.max(2, 0.4 * adv);
            const ml = leftEdge(top, W, runs[2][0], runs[2][1]), ox = Math.abs(ml - X0) > 0.3 * S ? ml - Math.round(0.06 * S) : X0;
            if (lstep > S && adv > 0) {
                const by = Math.round(1.5 * S), ch = Math.round(2.4 * S), cw = 3 * S, left = ox - S;
                const yTop = Math.round(b0 + 3 * lstep) - by, yBot = Math.min(H, Math.round(b0 + (n + 2) * lstep) - by + ch);
                const all = await readCoverage(tmp, lay.id, { left, top: yTop, right: left + cw, bottom: yBot }), AH = yBot - yTop;
                caps = chars.map((c, k) => { const y0 = Math.round(b0 + (k + 3) * lstep) - by - yTop, a = new Float32Array(cw * ch);
                    for (let y = 0; y < ch; y++) { const Y = y0 + y; if (Y < 0 || Y >= AH) continue; for (let x = 0; x < cw; x++) a[y * cw + x] = all[Y * cw + x]; }
                    return { ch: c, w: cw, h: ch, ox: S, by, a }; });
            }
        }
        await lay.delete();
        if (!caps) { // line breaks weren't honoured: one layer per character instead (slower)
            const one = async (txt) => { const t = await makeText(tmp, txt, font, S, X0, Y0, 0); await t.lay.rasterize(constants.RasterizeType.ENTIRELAYER);
                const cw = 3 * S, ch = Math.round(2.4 * S), by = Math.round(1.5 * S), left = X0 - S, topY = Y0 - by;
                const a = await readCoverage(tmp, t.lay.id, { left, top: topY, right: left + cw, bottom: topY + ch }); await t.lay.delete(); return { a, cw, ch, by }; };
            const wide = async (txt) => { const t = await makeText(tmp, txt, font, S, X0, Y0, 0); await t.lay.rasterize(constants.RasterizeType.ENTIRELAYER);
                const b = { left: 0, top: Math.max(0, Y0 - 2 * S), right: W, bottom: Y0 + S }, cov = await readCoverage(tmp, t.lay.id, b), h = b.bottom - b.top;
                await t.lay.delete(); return { r: rightEdge(cov, W, 0, h - 1), runs: inkRuns(cov, W, h), top: b.top }; };
            const m21 = await wide("M".repeat(61)), m1 = await wide("M"), i20 = await wide("i".repeat(60) + "M");
            adv = (m21.r - m1.r) / 60; mono = Math.abs(m21.r - i20.r) <= Math.max(2, 0.4 * adv);
            const baseShift = m1.runs.length ? (m1.top + m1.runs[0][1] + 1) - Y0 : 0; // where Photoshop really put the baseline
            caps = [];
            for (const c of chars) { const g = await one(c); caps.push({ ch: c, w: g.cw, h: g.ch, ox: S, by: g.by + baseShift, a: g.a }); }
        }
        CACHE = { key, caps, adv, mono, size: S, usedFont: used };
        return CACHE;
    } finally {
        try { tmp.closeWithoutSaving(); } catch (e) { /* already closed */ }
        try { app.activeDocument = origin; } catch (e) { /* no document */ }
    }
}

// ------------------------------------------------------------------ the picture
function allLayers(layers, out) { out = out || []; for (const l of layers) { out.push(l); if (l.layers && l.layers.length) allLayers(l.layers, out); } return out; }
async function readPicture(doc, fromLayer) {
    const bits = doc.bitsPerChannel === constants.BitsPerChannelType.SIXTEEN ? 16 : (doc.bitsPerChannel === constants.BitsPerChannelType.THIRTYTWO ? 32 : 8);
    if (bits === 32) throw new Error("32-bit documents aren't supported; convert to 16-bit first.");
    const W = Math.round(doc.width), H = Math.round(doc.height), hidden = [];
    const req = { documentID: doc.id, componentSize: bits, colorSpace: "RGB", sourceBounds: { left: 0, top: 0, right: W, bottom: H } };
    if (fromLayer) { const l = doc.activeLayers[0]; if (!l) throw new Error("Select a layer, or set Read from to Whole image."); if (l.kind === constants.LayerKind.GROUP) throw new Error("Select a pixel layer, not a group."); req.layerID = l.id; }
    else for (const l of allLayers(doc.layers)) if (l.name.indexOf("Glyphgrid") === 0 && l.visible) { l.visible = false; hidden.push(l); }
    try {
        const got = await imaging.getPixels(req), img = got.imageData, gw = img.width, gh = img.height, c = img.components, gb = got.sourceBounds, d = await img.getData({ chunky: true });
        img.dispose();
        const MAXV = bits === 16 ? 32768 : 255, n = W * H, pl = [new Float32Array(n), new Float32Array(n), new Float32Array(n)];
        if (fromLayer) for (let k = 0; k < 3; k++) pl[k].fill(0); // outside the layer counts as black
        for (let y = 0; y < gh; y++) { const Y = gb.top + y; if (Y < 0 || Y >= H) continue; for (let x = 0; x < gw; x++) { const X = gb.left + x; if (X < 0 || X >= W) continue;
            const o = (y * gw + x) * c, i = Y * W + X, al = c === 4 ? d[o + 3] / MAXV : 1; pl[0][i] = d[o] / MAXV * al; pl[1][i] = d[o + 1] / MAXV * al; pl[2][i] = d[o + 2] / MAXV * al; } }
        return { W, H, planes: pl, bits };
    } finally { for (const l of hidden) { try { l.visible = true; } catch (e) { /* gone */ } } }
}

// ------------------------------------------------------------------ output helpers
function rgbaFrom(cov, w, h, fg, bg) {
    const out = new Uint8Array(w * h * 4);
    for (let i = 0; i < w * h; i++) { const a = clamp(cov[i], 0, 1); out[i * 4] = Math.round(bg[0] + (fg[0] - bg[0]) * a); out[i * 4 + 1] = Math.round(bg[1] + (fg[1] - bg[1]) * a); out[i * 4 + 2] = Math.round(bg[2] + (fg[2] - bg[2]) * a); out[i * 4 + 3] = 255; }
    return out;
}
async function newPixelLayer(doc, name, rgba, w, h, left, top) {
    await batchPlay([{ _obj: "make", _target: [{ _ref: "layer" }], using: { _obj: "layer", name } }], {});
    const dst = doc.activeLayers[0];
    const im = await imaging.createImageDataFromBuffer(rgba, { width: w, height: h, components: 4, colorSpace: "RGB", chunky: true });
    await imaging.putPixels({ documentID: doc.id, layerID: dst.id, imageData: im, targetBounds: { left, top }, replace: true });
    im.dispose(); return dst;
}

// ------------------------------------------------------------------ make
let lastText = null;
function readUI() {
    return { font: ($("font").value || "").trim() || "Menlo-Regular", chars: GG.uniqueChars($("chars").value), cols: clamp(parseInt($("cols").value, 10) || 100, 4, 1000), rows: clamp(parseInt($("rows").value, 10) || 40, 2, 1000),
        autoRows: $("autoRows").checked, size: clamp(parseInt($("size").value, 10) || 16, 6, 128), lineSp: parseFloat($("lineSp").value) || 1.15, border: clamp(parseInt($("border").value, 10) || 0, 0, 20),
        shape: parseFloat($("shape").value), detail: parseInt($("detail").value, 10) || 3, even: $("even").checked, dither: $("dither").checked, fromLayer: $("source").value === "layer",
        autoLevels: $("auto").checked, contrast: parseFloat($("contrast").value), brightness: parseFloat($("brightness").value), gamma: parseFloat($("gamma").value),
        fg: hex($("fg").value, "FFFFFF"), bg: hex($("bg").value, "000000"), output: $("output").value };
}
async function make() {
    const u = readUI(), t0 = Date.now();
    if (u.chars.length < 2) throw new Error("Give at least two characters to choose between.");
    if (!app.activeDocument) throw new Error("Open a picture first.");
    let msg = "";
    await core.executeAsModal(async () => {
        const doc = app.activeDocument;
        const pic = await readPicture(doc, u.fromLayer);
        setStatus("Measuring " + u.chars.length + " characters in " + u.font + "…");
        const m = await measureFont(u.chars, u.font, u.size);
        if (m.usedFont && m.usedFont !== u.font) msg += "Photoshop set the type in " + m.usedFont + " (" + u.font + " wasn't found). ";
        const geo = GG.geometry(m.caps, m.adv, u.size, u.lineSp, m.mono);
        const set = GG.prepareGlyphs(m.caps, geo, u.detail);
        const rows = u.autoRows ? Math.max(2, Math.round(u.cols * (pic.H / pic.W) * (geo.cellW / geo.cellH))) : u.rows;
        if (u.autoRows) { $("rows").value = rows; save(); }
        const lightOnDark = lumOf(u.fg) >= lumOf(u.bg); // ink is the lighter colour, so light parts of the picture get more ink
        const lum = GG.tones(pic.planes, pic.W * pic.H, u);
        const res = GG.convert(lum, pic.W, pic.H, set, { cols: u.cols, rows, lightOnDark, shape: u.shape, dither: u.dither, even: u.even });
        lastText = res.lines.join("\n");
        const mx = u.border * geo.cellW, my = u.border * geo.cellH, OW = Math.round(u.cols * geo.adv) + 2 * mx, OH = rows * geo.cellH + 2 * my;
        const label = "Glyphgrid · " + (m.usedFont || u.font) + " · " + u.cols + " x " + rows;
        if (u.output === "fit") {
            const rc = GG.rasterCoverage(res, set, geo, mx, my), sc = Math.min(pic.W / rc.w, pic.H / rc.h), tw = Math.max(1, Math.round(rc.w * sc)), th = Math.max(1, Math.round(rc.h * sc));
            const cov = new Float32Array(pic.W * pic.H), rs = GG.resample(rc.cov, rc.w, rc.h, tw, th), ox = Math.floor((pic.W - tw) / 2), oy = Math.floor((pic.H - th) / 2);
            for (let y = 0; y < th; y++) for (let x = 0; x < tw; x++) cov[(y + oy) * pic.W + x + ox] = rs[y * tw + x];
            await batchPlay([{ _obj: "select", _target: [{ _ref: "layer", _id: doc.layers[0].id }], makeVisible: false }], {});
            const lay = await newPixelLayer(doc, label, rgbaFrom(cov, pic.W, pic.H, u.fg, u.bg), pic.W, pic.H, 0, 0);
            const top = doc.layers[0]; if (top && top.id !== lay.id) await lay.move(top, constants.ElementPlacement.PLACEBEFORE);
            msg += u.cols + " x " + rows + " characters, fitted to the document.";
            return;
        }
        const nd = await app.documents.add({ width: OW, height: OH, resolution: 72, mode: "RGBColorMode", fill: "white" });
        const bgBuf = new Uint8Array(OW * OH * 4); for (let i = 0; i < OW * OH; i++) { bgBuf[i * 4] = u.bg[0]; bgBuf[i * 4 + 1] = u.bg[1]; bgBuf[i * 4 + 2] = u.bg[2]; bgBuf[i * 4 + 3] = 255; }
        await newPixelLayer(nd, "Glyphgrid background", bgBuf, OW, OH, 0, 0);
        if (u.output === "pixels" || u.output === "both") {
            const rc = GG.rasterCoverage(res, set, geo, mx, my);
            const lay = await newPixelLayer(nd, label + " (pixels)", rgbaFrom(rc.cov, rc.w, rc.h, u.fg, u.bg), rc.w, rc.h, 0, 0);
            if (u.output === "both") { try { lay.visible = false; } catch (e) { /* keep visible */ } }
        }
        if (u.output === "text" || u.output === "both") {
            const x = mx + (geo.centre ? 0 : 0), y = my + geo.base, textRows = res.lines;
            const tl = await nd.createTextLayer({ name: label + " (text)", contents: textRows.join("\r"), fontName: u.font, fontSize: u.size, position: { x, y }, textColor: solid(u.fg) });
            try { const cs = tl.textItem.characterStyle; cs.useAutoLeading = false; cs.leading = geo.cellH; cs.tracking = 0; } catch (e) { msg += "Couldn't set the line spacing on the text layer. "; }
            let b = null; try { b = tl.bounds; } catch (e) { b = null; }
            if (b && rows > 2 && (b.bottom - b.top) < geo.cellH * (rows - 1) * 0.5) { // the line breaks didn't take: one text layer per row instead
                await tl.delete();
                for (let r = 0; r < rows; r++) { const l = await nd.createTextLayer({ name: "Glyphgrid row " + (r + 1), contents: textRows[r], fontName: u.font, fontSize: u.size, position: { x, y: y + r * geo.cellH }, textColor: solid(u.fg) }); void l; }
                msg += "The text is one layer per row. ";
            }
            if (!m.mono) msg += "This font isn't monospaced, so the text layer's columns won't line up; the pixel layer centres each character in its cell. ";
        }
        msg += u.cols + " x " + rows + " characters, " + OW + " x " + OH + " px, cell " + geo.cellW + " x " + geo.cellH + (set.dropped ? ", " + set.dropped + " look-alike characters left out" : "") + ".";
    }, { commandName: "Glyphgrid" });
    return msg + " " + ((Date.now() - t0) / 1000).toFixed(1) + " s";
}
async function saveText() {
    if (!lastText) { setStatus("Make characters first, then save them.", true); return; }
    const f = await require("uxp").storage.localFileSystem.getFileForSaving("Glyphgrid.txt", { types: ["txt"] });
    if (!f) return; await f.write(lastText); setStatus("Saved " + (f.nativePath || f.name) + ".");
}

// ------------------------------------------------------------------ wiring
function wire() {
    fillSets(); restore(); if (!$("chars").value) setChanged(); showVals();
    for (const id of KEEP) { const el = $(id); if (el) el.addEventListener(el.type === "range" ? "input" : "change", () => { showVals(); save(); }); }
    $("set").addEventListener("change", setChanged);
    $("chars").addEventListener("input", charsEdited);
    $("scheme").addEventListener("change", schemeChanged);
    $("fg").addEventListener("change", () => { $("scheme").value = "custom"; save(); });
    $("bg").addEventListener("change", () => { $("scheme").value = "custom"; save(); });
    $("rows").addEventListener("change", () => { $("autoRows").checked = false; save(); });
    $("loadFonts").addEventListener("click", () => loadFontList().catch(e => setStatus("Font list: " + (e.message || e), true)));
    $("famFilter").addEventListener("input", fillFamilies);
    $("fam").addEventListener("change", () => fillFaces(false));
    $("face").addEventListener("change", () => { $("font").value = $("face").value; save(); });
    $("forget").addEventListener("click", () => { CACHE = null; setStatus("The font will be measured again next time."); });
    $("saveTxt").addEventListener("click", () => saveText().catch(e => setStatus("Save: " + (e.message || e), true)));
    $("renderBtn").addEventListener("click", async () => {
        const b = $("renderBtn"); b.disabled = true; setStatus("Working…");
        try { setStatus(await make()); } catch (e) { setStatus("Error: " + (e.message || e), true); } finally { b.disabled = false; }
    });
    setStatus("Ready.");
}
wire();
