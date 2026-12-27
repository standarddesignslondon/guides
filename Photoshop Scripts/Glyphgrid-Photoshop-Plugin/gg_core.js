"use strict";
/* Glyphgrid core: turns a picture into a grid of characters. No Photoshop calls here, so it can be tested in Node.
   Glyphs come from Photoshop's own type engine (main.js sets each character in the chosen font and reads its pixels).

   A glyph capture: { ch, w, h, a: Float32Array(w*h) coverage 0..1, ox, by }
     ox = x of the character's origin inside the capture, by = y of its baseline inside the capture.
   Geometry (all in pixels at the output size):
     cellW, cellH, base = baseline's distance from the cell top, centre = true to centre each glyph's ink across the cell
     (proportional fonts). */

const clamp01 = v => v < 0 ? 0 : v > 1 ? 1 : v;

// The cell window of one glyph capture, as coverage, plus where it sits (dx) so raster output can use the whole capture.
function cellOf(g, geo) {
  const { cellW, cellH, base } = geo, a = new Float32Array(cellW * cellH);
  let dx = 0;
  if (geo.centre) { // centre the ink across the cell
    let x0 = g.w, x1 = -1;
    for (let y = 0; y < g.h; y++) for (let x = 0; x < g.w; x++) if (g.a[y * g.w + x] > 0.02) { if (x < x0) x0 = x; if (x > x1) x1 = x; }
    dx = x1 >= x0 ? Math.round(cellW / 2 - (x0 + x1 + 1) / 2) : -g.ox;
  } else dx = -g.ox; // capture x + dx = cell x
  const dy = base - g.by;
  for (let y = 0; y < cellH; y++) { const sy = y - dy; if (sy < 0 || sy >= g.h) continue;
    for (let x = 0; x < cellW; x++) { const sx = x - dx; if (sx < 0 || sx >= g.w) continue; a[y * cellW + x] = g.a[sy * g.w + sx]; } }
  return { a, dx, dy };
}

// Area-average a w x h plane down to W x H.
function boxResize(src, w, h, W, H) {
  const out = new Float32Array(W * H), sx = w / W, sy = h / H;
  for (let Y = 0; Y < H; Y++) { const y0 = Y * sy, y1 = y0 + sy;
    for (let X = 0; X < W; X++) { const x0 = X * sx, x1 = x0 + sx; let s = 0, n = 0;
      for (let y = Math.floor(y0); y < Math.min(h, Math.ceil(y1)); y++) { const wy = Math.min(y + 1, y1) - Math.max(y, y0); if (wy <= 0) continue;
        for (let x = Math.floor(x0); x < Math.min(w, Math.ceil(x1)); x++) { const wx = Math.min(x + 1, x1) - Math.max(x, x0); if (wx <= 0) continue; s += src[y * w + x] * wx * wy; n += wx * wy; } }
      out[Y * W + X] = n ? s / n : 0; } }
  return out;
}

// Sub-grid used to compare shapes: about 3 across, more down for tall cells.
function subGrid(geo, detail) {
  const gx = Math.max(2, Math.round(detail || 3)), gy = Math.max(2, Math.min(12, Math.round(gx * geo.cellH / geo.cellW)));
  return [gx, gy];
}

/* Prepare the character set: each glyph's coverage in its cell, its mean ink, and its shape on the sub-grid. */
function prepareGlyphs(captures, geo, detail) {
  const [gx, gy] = subGrid(geo, detail);
  const glyphs = captures.map(g => { const c = cellOf(g, geo); let m = 0; for (const v of c.a) m += v; m /= c.a.length;
    return { ch: g.ch, cap: g, cell: c.a, dx: c.dx, dy: c.dy, mean: m, sub: boxResize(c.a, geo.cellW, geo.cellH, gx, gy) }; });
  // drop characters that look identical (same shape to within a hair): the first one typed wins
  const out = [];
  for (const g of glyphs) { if (!out.some(o => { let d = 0; for (let i = 0; i < g.sub.length; i++) d = Math.max(d, Math.abs(o.sub[i] - g.sub[i])); return d < 0.004; })) out.push(g); }
  let lo = Infinity, hi = -Infinity; for (const g of out) { if (g.mean < lo) lo = g.mean; if (g.mean > hi) hi = g.mean; }
  return { glyphs: out, gx, gy, lo, hi, dropped: glyphs.length - out.length };
}

// Luminance of RGB planes (sRGB values), with the operator's adjustments, as "how light" 0..1.
function tones(planes, n, o) {
  const Y = new Float32Array(n);
  for (let i = 0; i < n; i++) Y[i] = 0.2126 * planes[0][i] + 0.7152 * planes[1][i] + 0.0722 * planes[2][i];
  if (o.autoLevels !== false) { // stretch the 0.5% and 99.5% points to black and white
    const hist = new Uint32Array(1024); for (let i = 0; i < n; i++) hist[Math.min(1023, Math.max(0, Math.round(Y[i] * 1023)))]++;
    let c = 0, lo = 0, hi = 1023; const a = n * 0.005, b = n * 0.995;
    for (let k = 0; k < 1024; k++) { c += hist[k]; if (c <= a) lo = k; if (c < b) hi = k + 1; }
    const L = lo / 1023, H = Math.max(L + 0.02, Math.min(1, hi / 1023));
    for (let i = 0; i < n; i++) Y[i] = clamp01((Y[i] - L) / (H - L));
  }
  const con = o.contrast === undefined ? 1 : o.contrast, bri = o.brightness || 0, gam = o.gamma || 1;
  for (let i = 0; i < n; i++) { let v = Math.pow(clamp01(Y[i]), 1 / gam); v = (v - 0.5) * con + 0.5 + bri; Y[i] = clamp01(v); }
  return Y;
}

/* The conversion. lum: lightness 0..1 of the picture (W x H). Returns rows of text and the chosen glyph per cell.
   o: cols, rows, lightOnDark (true: ink is light, as on a screen), shape (0..1: how much the characters' shapes count
   against their overall darkness), dither (true: carry each cell's tone error to its neighbours), even (true: spread the
   characters evenly along the tone scale instead of by their measured ink). */
function convert(lum, W, H, set, o) {
  const cols = Math.max(1, Math.round(o.cols)), rows = Math.max(1, Math.round(o.rows)), { glyphs, gx, gy, lo, hi } = set;
  const SX = cols * gx, SY = rows * gy, small = boxResize(lum, W, H, SX, SY), N = gx * gy;
  const order = glyphs.slice().sort((p, q) => p.mean - q.mean), rank = new Map(order.map((g, k) => [g, order.length > 1 ? k / (order.length - 1) : 0]));
  const ink = g => o.even ? rank.get(g) : (hi > lo ? (g.mean - lo) / (hi - lo) : 0); // a glyph's tone on 0..1
  const w = o.shape === undefined ? 0.3 : clamp01(o.shape);
  // the target, per sub-cell, as ink wanted 0..1 (light-on-dark: light picture = much ink)
  const tgt = new Float32Array(SX * SY); for (let i = 0; i < tgt.length; i++) tgt[i] = o.lightOnDark === false ? 1 - small[i] : small[i];
  // glyph shapes on the same 0..1 scale as the target
  const sc = hi > lo ? 1 / (hi - lo) : 0, gsub = glyphs.map(g => { const s = new Float32Array(N); for (let i = 0; i < N; i++) s[i] = clamp01((g.sub[i] - lo) * sc); return s; });
  const gink = glyphs.map(ink);
  const err = new Float32Array((cols + 2) * (rows + 1)), E = (x, y) => (y * (cols + 2) + x + 1);
  const idx = new Int32Array(cols * rows), lines = [];
  for (let r = 0; r < rows; r++) {
    let line = "";
    for (let c = 0; c < cols; c++) {
      let m = 0; const cell = new Float32Array(N);
      for (let j = 0; j < gy; j++) for (let i = 0; i < gx; i++) { const v = tgt[(r * gy + j) * SX + c * gx + i]; cell[j * gx + i] = v; m += v; }
      m /= N; const want = clamp01(m + (o.dither ? err[E(c, r)] : 0)), shift = want - m;
      let best = 0, bs = Infinity;
      for (let k = 0; k < glyphs.length; k++) {
        const dm = gink[k] - want; let s = (1 - w) * dm * dm;
        if (w > 0) { const gs = gsub[k]; let d = 0; for (let i = 0; i < N; i++) { const e = gs[i] - (cell[i] + shift); d += e * e; } s += w * d / N; }
        if (s < bs) { bs = s; best = k; }
      }
      idx[r * cols + c] = best; line += glyphs[best].ch;
      if (o.dither) { const e = want - gink[best]; err[E(c + 1, r)] += e * 7 / 16; err[E(c - 1, r + 1)] += e * 3 / 16; err[E(c, r + 1)] += e * 5 / 16; err[E(c + 1, r + 1)] += e / 16; }
    }
    lines.push(o.trimRight ? line.replace(/\s+$/, "") : line);
  }
  return { cols, rows, idx, lines };
}

/* Raster output: every glyph's whole capture drawn at its cell (ink that spills past the cell is kept), then coloured.
   Returns coverage (cols*cellW + 2*mx) x (rows*cellH + 2*my). */
function rasterCoverage(res, set, geo, mx, my) {
  const { cellH } = geo, step = geo.adv || geo.cellW, OW = Math.round(res.cols * step) + 2 * mx, OH = res.rows * cellH + 2 * my, cov = new Float32Array(OW * OH);
  for (let r = 0; r < res.rows; r++) for (let c = 0; c < res.cols; c++) {
    const g = set.glyphs[res.idx[r * res.cols + c]], cap = g.cap, X0 = mx + Math.round(c * step) + g.dx, Y0 = my + r * cellH + g.dy;
    for (let y = 0; y < cap.h; y++) { const Y = Y0 + y; if (Y < 0 || Y >= OH) continue;
      for (let x = 0; x < cap.w; x++) { const X = X0 + x; if (X < 0 || X >= OW) continue; const v = cap.a[y * cap.w + x]; if (v > cov[Y * OW + X]) cov[Y * OW + X] = v; } }
  }
  return { w: OW, h: OH, cov };
}

// Bilinear resample of a coverage plane (for fitting the pixel output to the document).
function resample(src, w, h, W, H) {
  if (W === w && H === h) return src;
  if (W < w || H < h) return boxResize(src, w, h, W, H);
  const out = new Float32Array(W * H);
  for (let Y = 0; Y < H; Y++) { const fy = Math.min(h - 1, Math.max(0, (Y + 0.5) * h / H - 0.5)), y0 = Math.floor(fy), y1 = Math.min(h - 1, y0 + 1), ty = fy - y0;
    for (let X = 0; X < W; X++) { const fx = Math.min(w - 1, Math.max(0, (X + 0.5) * w / W - 0.5)), x0 = Math.floor(fx), x1 = Math.min(w - 1, x0 + 1), tx = fx - x0;
      out[Y * W + X] = (src[y0 * w + x0] * (1 - tx) + src[y0 * w + x1] * tx) * (1 - ty) + (src[y1 * w + x0] * (1 - tx) + src[y1 * w + x1] * tx) * ty; } }
  return out;
}

// Characters typed by the user: each one once, in the order typed. Tabs and line breaks are dropped.
function uniqueChars(s) { const out = []; for (const ch of Array.from(s || "")) { if (ch === "\t" || ch === "\n" || ch === "\r") continue; if (out.indexOf(ch) < 0) out.push(ch); } return out; }


/* Cell geometry from the captures: width = the font's advance (monospaced) or the widest ink (proportional), height =
   line spacing x size, and the baseline placed so the set's ink (tallest ascender to deepest descender) sits centred. */
function geometry(captures, adv, size, lineSpacing, mono) {
  let A = 0, D = 0, wmax = 0;
  for (const g of captures) { let x0 = g.w, x1 = -1;
    for (let y = 0; y < g.h; y++) for (let x = 0; x < g.w; x++) if (g.a[y * g.w + x] > 0.02) { if (g.by - y > A) A = g.by - y; if (y + 1 - g.by > D) D = y + 1 - g.by; if (x < x0) x0 = x; if (x > x1) x1 = x; }
    if (x1 >= x0) wmax = Math.max(wmax, x1 - x0 + 1); }
  const cellW = Math.max(1, Math.round(mono ? adv : Math.max(wmax + Math.round(size * 0.08), adv * 0.5)));
  const cellH = Math.max(1, Math.round(size * (lineSpacing || 1.15)));
  const base = Math.round(A + (cellH - (A + D)) / 2);
  return { cellW, cellH, base, centre: !mono, ascent: A, descent: D, adv: mono ? adv : cellW }; // adv: the true (fractional) step between columns
}

const SETS = {
  ramp10: { label: "Short ramp ( .:-=+*#%@)", chars: " .:-=+*#%@" },
  ramp70: { label: "Long ramp (70 characters)", chars: " .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$" },
  ascii: { label: "All printable ASCII (95)", chars: Array.from({ length: 95 }, (_, k) => String.fromCharCode(32 + k)).join("") },
  upper: { label: "Capitals and space", chars: " ABCDEFGHIJKLMNOPQRSTUVWXYZ" },
  digits: { label: "Digits and space", chars: " 0123456789" },
  binary: { label: "0 and 1", chars: "01" },
  punct: { label: "Punctuation only", chars: " .,:;'\"`^-_~!|/\\()[]{}<>=+*#%&@$?" },
  blocks: { label: "Blocks and shades (font must have them)", chars: " \u2591\u2592\u2593\u2588\u2580\u2584\u258C\u2590\u2596\u2597\u2598\u259D" },
  custom: { label: "My own (type them below)", chars: null }
};

const api = { geometry, convert, prepareGlyphs, tones, rasterCoverage, resample, boxResize, uniqueChars, cellOf, subGrid, SETS };
if (typeof module !== "undefined" && module.exports) module.exports = api;
if (typeof globalThis !== "undefined") globalThis.GGCore = api;
