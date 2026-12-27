/* VideoLook 1.10: early computer screens and the machines of early computer art. Picture-source kinds that remake the
 * photo the way a 1957-77 computer would have put it on a screen or on film. Options live in source.inst. Sources in
 * VideoLook-References/_research/R_early_screens_and_computer_art.md.
 *
 *   'points'  A point-plotting (random-position) display: the computer plots one dot at a time at an X-Y address, with
 *             no frame buffer. DEC Type 30 (PDP-1, 1959-62): 1024 x 1024 addressable positions on a 16-inch P7 tube,
 *             about 20,000 points a second, and a three-bit brightness field in the plot instruction [SEC Wikipedia PDP-1;
 *             Neukirchen, "Computer Graphics on the PDP-1"]. A photo has no list of points, so it is shown either as a
 *             lattice of dots whose brightness follows the picture ('tone'), or as dotted contour lines ('edges'),
 *             the way Sketchpad (TX-2, 1963) built its lines from display spots [SEC Sketchpad display file; spacing EST].
 *   'bars'    Short horizontal and vertical bars placed where the picture is dark, after A. Michael Noll's "Computer
 *             Composition With Lines" (1964), drawn by an IBM 7094 on a Stromberg-Carlson SC-4020 microfilm recorder
 *             [SEC ZKM catalogue]. Noll placed his bars with pseudorandom numbers; here the photo sets where they go and
 *             which way they lie (along its edges), so this is VideoLook's interpretation [EST].
 *   'beflix'  Ken Knowlton's BEFLIX (Bell Labs, 1963): frames of 252 x 184 cells, each holding one of eight grey values,
 *             exposed on the SC-4020's Charactron tube by picking characters (and defocusing the beam) to give the greys
 *             [SEC Wikipedia BEFLIX]. Each cell here is drawn as a small pattern of beam dots; patterns and blur [EST].
 */
"use strict";
const VC = (typeof require !== "undefined") ? require("./vl_core.js") : globalThis.VLCore;
const CAM = (typeof require !== "undefined") ? require("./vl_camera.js") : globalThis.VLCamera;
const SY = (typeof require !== "undefined") ? require("./vl_synth.js") : globalThis.VLSynth;

const lum = (r, g, b) => 0.299 * r + 0.587 * g + 0.114 * b;
const clamp01 = v => v < 0 ? 0 : v > 1 ? 1 : v;
function luma(grid) { const n = grid[0].length, Y = new Float32Array(n); for (let i = 0; i < n; i++) Y[i] = clamp01(lum(grid[0][i], grid[1][i], grid[2][i])); return Y; }
function prep(Y, o) { // the operator's contrast and brightness before conversion [EST]
  const con = o.contrast === undefined ? 1 : o.contrast, bri = o.brightness || 0, gam = o.gamma || 1, inv = !!o.invert;
  for (let i = 0; i < Y.length; i++) { let x = (Y[i] - 0.5) * con + 0.5 + bri; x = clamp01(x); if (gam !== 1) x = Math.pow(x, gam); Y[i] = inv ? 1 - x : x; }
  return Y;
}
// a soft round dot (Gaussian, sigma in lines; the grid's samples are kx times narrower than its lines are tall)
function dot(acc, ns, nl, X, Y, sig, kx, v) {
  const sx = sig * kx, rx = Math.ceil(3 * sx), ry = Math.ceil(3 * sig), x0 = Math.max(0, Math.floor(X - rx)), x1 = Math.min(ns - 1, Math.ceil(X + rx)), y0 = Math.max(0, Math.floor(Y - ry)), y1 = Math.min(nl - 1, Math.ceil(Y + ry));
  const ax = 1 / (2 * sx * sx), ay = 1 / (2 * sig * sig);
  for (let y = y0; y <= y1; y++) { const dy = y - Y, ey = Math.exp(-dy * dy * ay); if (ey < 1e-3) continue; const o = y * ns; for (let x = x0; x <= x1; x++) { const dx = x - X; acc[o + x] += v * ey * Math.exp(-dx * dx * ax); } }
}
function rect(acc, ns, nl, xa, ya, xb, yb, v) { // filled rectangle with soft (anti-aliased) edges, grid coordinates
  const X0 = Math.max(0, Math.floor(xa)), X1 = Math.min(ns - 1, Math.ceil(xb)), Y0 = Math.max(0, Math.floor(ya)), Y1 = Math.min(nl - 1, Math.ceil(yb));
  for (let y = Y0; y <= Y1; y++) { const cy = Math.max(0, Math.min(y + 1, yb) - Math.max(y, ya)); if (cy <= 0) continue;
    for (let x = X0; x <= X1; x++) { const cx = Math.max(0, Math.min(x + 1, xb) - Math.max(x, xa)); if (cx > 0) acc[y * ns + x] += v * cx * cy; } }
}
const BAYER4 = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];

/* ---------------- point-plotting display ---------------- */
function points(grid, g, o) {
  const ns = g.ns, nl = g.lines, asp = o.aspect > 0 ? o.aspect : 1, kx = ns / (nl * asp);
  const Yf = prep(luma(grid), o), acc = new Float32Array(ns * nl);
  const addr = Math.max(64, Math.round(o.addr || 1024)); // addressable positions across
  const q = (X, Y) => o.snap === false ? [X, Y] : [Math.round(X / ns * addr) * ns / addr, Math.round(Y / nl * addr) * nl / addr]; // plotted only at addresses
  const gain = o.gain || 1.2, sigL = (o.dot !== undefined ? o.dot : 0.45);
  if (o.mode === "edges") {
    // dotted contour lines: Sketchpad-style lines made of spots [SEC]; contour tracing as the vector looks [EST]
    const cw = Math.max(24, Math.round(o.cells || 160)), ch = Math.max(16, Math.round(cw / asp));
    const Y = VC.resize(Yf, ns, nl, cw, ch); CAM.blur2D(Y, cw, ch, 1, 1);
    const nLev = Math.max(1, Math.round(o.contours || 3)), step = Math.max(0.2, o.step || 0.6), sx = ns / (cw - 1), sy = nl / (ch - 1);
    const sig = sigL * nl / ch; const b = o.dotBright || 1;
    for (let li = 0; li < nLev; li++) {
      const level = (li + 1) / (nLev + 1);
      for (const line of SY.chainSegments(SY.contourSegments(Y, cw, ch, level))) {
        let len = 0; for (let k = 1; k < line.length; k++) len += Math.hypot(line[k][0] - line[k - 1][0], line[k][1] - line[k - 1][1]);
        if (len < (o.minLen || 3)) continue;
        const pts = SY.simplify(line, o.simplify !== undefined ? o.simplify : 0.3);
        let carry = 0;
        for (let k = 1; k < pts.length; k++) {
          const ax = pts[k - 1][0], ay = pts[k - 1][1], bx = pts[k][0], by = pts[k][1], L = Math.hypot(bx - ax, by - ay);
          for (let t = carry; t <= L; t += step) { const f = L > 0 ? t / L : 0, p = q((ax + (bx - ax) * f) * sx, (ay + (by - ay) * f) * sy); dot(acc, ns, nl, p[0], p[1], sig, kx, b); }
          carry = (carry - L) % step; if (carry < 0) carry += step;
        }
      }
    }
  } else {
    // a lattice of dots, each plotted at one of the display's brightness levels [SEC three-bit field; levels linear EST]
    const W = Math.max(8, Math.round(o.across || 200)), H = Math.max(6, Math.round(W / asp));
    const L = VC.resize(Yf, ns, nl, W, H), levels = Math.max(1, Math.min(16, Math.round(o.levels || 8)));
    const val = new Float32Array(W * H);
    if (o.dither === "fs") { const e = Float32Array.from(L);
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = y * W + x, v = clamp01(e[i]), k = Math.round(v * levels) / levels, err = e[i] - k; val[i] = k;
        if (x + 1 < W) e[i + 1] += err * 7 / 16; if (y + 1 < H) { if (x > 0) e[i + W - 1] += err * 3 / 16; e[i + W] += err * 5 / 16; if (x + 1 < W) e[i + W + 1] += err / 16; } } }
    else for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = y * W + x, t = o.dither === "bayer" ? ((BAYER4[(y & 3) * 4 + (x & 3)] + 0.5) / 16 - 0.5) / levels : 0; val[i] = Math.round(clamp01(L[i] + t) * levels) / levels; }
    const sx = ns / W, sy = nl / H, sig = sigL * sy, rnd = VC.mulberry32(((o.seed || 1) * 2654435761) >>> 0), jit = o.jitter || 0;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const v = val[y * W + x]; if (v <= 0) continue;
      const p = q((x + 0.5 + jit * (rnd() - 0.5)) * sx, (y + 0.5 + jit * (rnd() - 0.5)) * sy); dot(acc, ns, nl, p[0], p[1], sig, kx, v); }
  }
  // a dot's peak should reach full drive at the top level
  const norm = gain; for (let i = 0; i < acc.length; i++) acc[i] = Math.min(1.09, acc[i] * norm);
  return [acc, Float32Array.from(acc), Float32Array.from(acc)];
}

/* ---------------- Noll-style composition with lines ---------------- */
function bars(grid, g, o) {
  const ns = g.ns, nl = g.lines, asp = o.aspect > 0 ? o.aspect : 1, kx = ns / (nl * asp);
  const Yf = prep(luma(grid), o), acc = new Float32Array(ns * nl);
  const W = Math.max(8, Math.round(o.cells || 56)), H = Math.max(6, Math.round(W / asp));
  const Y = VC.resize(Yf, ns, nl, W, H), Ys = Float32Array.from(Y); CAM.blur2D(Ys, W, H, 1.2, 1.2);
  const rnd = VC.mulberry32(((o.seed || 1) * 40503 + 7) >>> 0), dens = o.density !== undefined ? o.density : 1, maxLen = Math.max(1, o.len || 3);
  const cwx = ns / W, chy = nl / H, thick = (o.width !== undefined ? o.width : 0.22) * chy, circ = !!o.circle;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    if (circ) { const u = (x + 0.5) / W - 0.5, v = ((y + 0.5) / H - 0.5) / asp; if (u * u + v * v > 0.2025 / 1) continue; } // a round field, as in Noll's 1964 picture
    const d = 1 - Y[y * W + x]; // bars where the picture is dark
    if (rnd() > Math.pow(clamp01(d * dens * 1.15), o.curve || 1.3)) continue;
    // lie along the picture's edges where there are any, otherwise either way
    const gx = Ys[y * W + Math.min(W - 1, x + 1)] - Ys[y * W + Math.max(0, x - 1)], gy = Ys[Math.min(H - 1, y + 1) * W + x] - Ys[Math.max(0, y - 1) * W + x];
    const strong = Math.hypot(gx, gy) > (o.edgeThr || 0.06);
    const vertical = o.orient === "random" || !strong ? rnd() < 0.5 : Math.abs(gx) > Math.abs(gy);
    const len = (0.6 + rnd() * (maxLen - 0.6)), cx = (x + 0.5) * cwx, cy = (y + 0.5) * chy;
    if (vertical) rect(acc, ns, nl, cx - thick * kx / 2, cy - len * chy / 2, cx + thick * kx / 2, cy + len * chy / 2, 1);
    else rect(acc, ns, nl, cx - len * cwx / 2, cy - thick / 2, cx + len * cwx / 2, cy + thick / 2, 1);
  }
  for (let i = 0; i < acc.length; i++) acc[i] = Math.min(1, acc[i]);
  if (o.soft) CAM.blur2D(acc, ns, nl, o.soft * kx, o.soft);
  return [acc, Float32Array.from(acc), Float32Array.from(acc)];
}

/* ---------------- BEFLIX ---------------- */
function beflix(grid, g, o) {
  const ns = g.ns, nl = g.lines, asp = o.aspect > 0 ? o.aspect : 252 / 184, kx = ns / (nl * asp);
  const W = Math.max(16, Math.round(o.w || 252)), H = Math.max(12, Math.round(o.h || 184)), levels = Math.max(2, Math.min(16, Math.round(o.levels || 8)));
  const Yf = prep(luma(grid), o), L = VC.resize(Yf, ns, nl, W, H), acc = new Float32Array(ns * nl);
  const cwx = ns / W, chy = nl / H, sub = 4, sig = (o.dot !== undefined ? o.dot : 0.16) * chy;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const k = Math.round(clamp01(L[y * W + x]) * (levels - 1)); if (!k) continue; // values 0..7 [SEC]
    const thr = k / (levels - 1) * 16;
    for (let b = 0; b < sub; b++) for (let a = 0; a < sub; a++) if (BAYER4[b * 4 + a] < thr) dot(acc, ns, nl, (x + (a + 0.5) / sub) * cwx, (y + (b + 0.5) / sub) * chy, sig, kx, 1);
  }
  const def = o.defocus || 0; if (def > 0) CAM.blur2D(acc, ns, nl, def * chy * kx, def * chy);
  const gain = o.gain || 1; for (let i = 0; i < acc.length; i++) acc[i] = Math.min(1.09, acc[i] * gain);
  return [acc, Float32Array.from(acc), Float32Array.from(acc)];
}

const KINDS = { points: "Point-plotting display (dots)", bars: "Composition with lines (bars)", beflix: "BEFLIX grey cells (microfilm)" };
function vdu(grid, g, o) {
  if (o.kind === "points") return points(grid, g, o);
  if (o.kind === "bars") return bars(grid, g, o);
  if (o.kind === "beflix") return beflix(grid, g, o);
  return grid;
}
const api = { vdu, KINDS };
if (typeof module !== "undefined" && module.exports) module.exports = api;
if (typeof globalThis !== "undefined") globalThis.VLVdu = api;
