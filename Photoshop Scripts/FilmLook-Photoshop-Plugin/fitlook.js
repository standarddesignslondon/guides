// FilmLook "New look from stills": measures a set of reference frames and fits
// the panel's settings to them, the same way the calibration toolkit does
// (_toolkit/statsmod.py, agg.py, fit.py, castfit.py, writecal.py grain step).
// Pure JS so the panel and Node tests share it.
(function (root) {
"use strict";
const E = (typeof module !== "undefined" && module.exports) ? require("./engine.js") : root.FilmEngine;

const EDGES = [0, 16, 32, 56, 88, 120, 152, 184, 216, 256];
const PCTS = [0.5, 1, 5, 25, 50, 75, 95, 99, 99.8];
// Median grain proxy (majority frame type) of the 51 calibrated reference sets (ShotDeck overlay
// stills, about 967 px wide), used as the "nominal grain" point, as in writecal.py.
const REF_GRAIN_MEDIAN = 1.9;
const MEASURE_WIDTH = 967;

// ------------------------------------------------------------------ helpers
function percentile(sorted, q) {          // numpy linear interpolation
    const n = sorted.length; if (!n) return NaN;
    const pos = (q / 100) * (n - 1), lo = Math.floor(pos), hi = Math.min(n - 1, lo + 1);
    return sorted[lo] + (sorted[hi] - sorted[lo]) * (pos - lo);
}
function sortF(a) { const s = Float32Array.from(a); s.sort(); return s; }
function median(a) { return percentile(sortF(a), 50); }
function r1(v) { return Math.round(v * 10) / 10; }

// PIL ImagingBoxBlur: n fractional box passes along rows, then n along columns,
// edge pixels extended, each pass rounded to 8 bits (as Pillow stores it).
function line1(src, dst, n, stride, off, ri, fr, norm) {
    const at = (i) => src[off + Math.min(n - 1, Math.max(0, i)) * stride];
    let s = 0;
    for (let i = -ri; i <= ri; i++) s += at(i);
    for (let x = 0; x < n; x++) {
        const v = s + fr * (at(x - ri - 1) + at(x + ri + 1));
        dst[off + x * stride] = Math.min(255, Math.max(0, Math.round(v * norm)));
        s += at(x + ri + 1) - at(x - ri);
    }
}
function boxBlur(src, W, H, radius, passes) {
    const ri = Math.floor(radius), fr = radius - ri, norm = 1 / (2 * radius + 1);
    let a = Float32Array.from(src), b = new Float32Array(W * H);
    for (let p = 0; p < passes; p++) { for (let y = 0; y < H; y++) line1(a, b, W, 1, y * W, ri, fr, norm); const t = a; a = b; b = t; }
    for (let p = 0; p < passes; p++) { for (let x = 0; x < W; x++) line1(a, b, H, W, x, ri, fr, norm); const t = a; a = b; b = t; }
    return a;
}
function gaussPIL(src, W, H, sigma) {     // Pillow GaussianBlur: radius from sigma for 3 box passes
    const s2 = sigma * sigma / 3, L = Math.sqrt(12 * s2 + 1), l = Math.floor((L - 1) / 2);
    const a = (2 * l + 1) * (l * (l + 1) - 3 * s2) / (6 * (s2 - (l + 1) * (l + 1)));
    return boxBlur(src, W, H, l + a, 3);
}

// ------------------------------------------------------------------ per-frame stats
// data: 8-bit RGB(A) chunky. Returns the same fields as statsmod.stats().
function measure(data, W, H, comps, name) {
    // crop black bars
    const rowM = new Float32Array(H), rowS = new Float32Array(H), colM = new Float32Array(W), colS = new Float32Array(W);
    const colQ = new Float64Array(W);
    for (let y = 0; y < H; y++) {
        let s = 0, q = 0;
        for (let x = 0; x < W; x++) {
            const i = (y * W + x) * comps, l = (data[i] + data[i + 1] + data[i + 2]) / 3;
            s += l; q += l * l; colM[x] += l; colQ[x] += l * l;
        }
        rowM[y] = s / W; rowS[y] = Math.sqrt(Math.max(0, q / W - rowM[y] * rowM[y]));
    }
    for (let x = 0; x < W; x++) { colM[x] /= H; colS[x] = Math.sqrt(Math.max(0, colQ[x] / H - colM[x] * colM[x])); }
    const rows = [], cols = [];
    for (let y = 0; y < H; y++) if (rowM[y] > 9 || rowS[y] > 6) rows.push(y);
    for (let x = 0; x < W; x++) if (colM[x] > 9 || colS[x] > 6) cols.push(x);
    let x0 = 0, x1 = W, y0 = 0, y1 = H;
    if (rows.length > 20 && cols.length > 20) { y0 = rows[0]; y1 = rows[rows.length - 1] + 1; x0 = cols[0]; x1 = cols[cols.length - 1] + 1; }
    const w = x1 - x0, h = y1 - y0;
    // inner 92%
    const iy0 = y0 + Math.floor(h * 0.04), iy1 = y0 + Math.floor(h * 0.96);
    const ix0 = x0 + Math.floor(w * 0.04), ix1 = x0 + Math.floor(w * 0.96);
    let n = (iy1 - iy0) * (ix1 - ix0);
    const step = n > 400000 ? Math.floor(n / 400000) : 1;
    const cnt = Math.ceil(n / step);
    const R = new Float32Array(cnt), G = new Float32Array(cnt), B = new Float32Array(cnt), L = new Float32Array(cnt), S = new Float32Array(cnt);
    let k = 0, j = 0;
    for (let y = iy0; y < iy1; y++) for (let x = ix0; x < ix1; x++, j++) {
        if (j % step) continue;
        const i = (y * W + x) * comps, r = data[i], g = data[i + 1], b = data[i + 2];
        R[k] = r; G[k] = g; B[k] = b;
        L[k] = 0.2126 * r + 0.7152 * g + 0.0722 * b;
        const mx = Math.max(r, g, b), mn = Math.min(r, g, b);
        S[k] = (mx - mn) / Math.max(mx, 1); k++;
    }
    n = k;
    // hue coherence of mid-tone chroma
    let midN = 0; for (let i = 0; i < n; i++) if (L[i] > 40 && L[i] < 220) midN++;
    const useMid = midN > 100;
    let sx = 0, sy = 0, sz = 0, sn = 0;
    for (let i = 0; i < n; i++) {
        if (useMid && !(L[i] > 40 && L[i] < 220)) continue;
        const m = (R[i] + G[i] + B[i]) / 3, cr = R[i] - m, cg = G[i] - m, cb = B[i] - m;
        const nn = Math.sqrt(cr * cr + cg * cg + cb * cb);
        if (nn > 3) { const d = Math.max(nn, 1e-3); sx += cr / d; sy += cg / d; sz += cb / d; sn++; }
    }
    const hueCoh = sn > 100 ? Math.sqrt(sx * sx + sy * sy + sz * sz) / sn : 1;
    const Ss = sortF(S.subarray(0, n));
    const satMed = percentile(Ss, 50), satP90 = percentile(Ss, 90);
    const cls = satP90 < 0.05 ? "mono" : (hueCoh > 0.85 && satP90 < 0.45 ? "toned" : "colour");
    const Ls = sortF(L.subarray(0, n));
    const pct = PCTS.map((q) => r1(percentile(Ls, q)));
    // tone ramp: per luminance bin, median RGB and median of the 40% least saturated
    const ramp = [];
    for (let b = 0; b < EDGES.length - 1; b++) {
        const idx = [];
        for (let i = 0; i < n; i++) if (L[i] >= EDGES[b] && L[i] < EDGES[b + 1]) idx.push(i);
        if (idx.length < 200) { ramp.push(null); continue; }
        const ss = sortF(idx.map((i) => S[i])), cut = percentile(ss, 40);
        const low = idx.filter((i) => S[i] <= cut);
        const med = (arr, ch) => median(arr.map((i) => ch[i]));
        ramp.push([med(idx, R), med(idx, G), med(idx, B), med(low, R), med(low, G), med(low, B)].map(r1).concat([Math.round(idx.length / n * 1e4) / 1e4]));
    }
    // grain proxy: high-pass rms in flat mid-tone areas of the cropped frame
    const g = new Float32Array(w * h);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
        const i = ((y + y0) * W + x + x0) * comps;
        g[y * w + x] = Math.floor((data[i] * 299 + data[i + 1] * 587 + data[i + 2] * 114 + 500) / 1000);
    }
    const gb = gaussPIL(g, w, h, 1.5);
    const hp = new Float32Array(w * h), ah = new Float32Array(w * h);
    for (let i = 0; i < w * h; i++) { hp[i] = g[i] - gb[i]; ah[i] = Math.min(255, Math.floor(Math.abs(hp[i]))); }
    const loc = boxBlur(ah, w, h, 6, 1);
    const lcut = percentile(sortF(loc), 30);
    let gs = 0, gq = 0, gn = 0;
    for (let i = 0; i < w * h; i++) if (gb[i] > 50 && gb[i] < 200 && loc[i] < lcut) { gs += hp[i]; gq += hp[i] * hp[i]; gn++; }
    const grain = gn > 500 ? Math.round(Math.sqrt(Math.max(0, gq / gn - (gs / gn) * (gs / gn))) * 100) / 100 : null;
    return { file: name || "", size: [W, H], active: [w, h], aspect: Math.round(w / h * 1000) / 1000, cls,
             hue_coh: Math.round(hueCoh * 1000) / 1000, sat_med: Math.round(satMed * 1000) / 1000, sat_p90: Math.round(satP90 * 1000) / 1000,
             pct, ramp, grain };
}

// ------------------------------------------------------------------ aggregate (agg.py)
function agg(res, cls) {
    let rs = res.filter((r) => !r.error);
    if (cls && cls.length) rs = rs.filter((r) => cls.indexOf(r.cls) >= 0);
    if (!rs.length) return null;
    const pct = PCTS.map((_, i) => median(rs.map((r) => r.pct[i])));
    const zone = (ix) => {
        const acc = [0, 0, 0]; let wsum = 0;
        for (const r of rs) for (const i of ix) { const b = r.ramp[i]; if (b) { for (let c = 0; c < 3; c++) acc[c] += b[3 + c] * b[6]; wsum += b[6]; } }
        return wsum ? acc.map((v) => v / wsum) : null;
    };
    const z = [zone([1, 2]), zone([3, 4, 5]), zone([6, 7, 8])];
    const zc = z.map((v) => v ? v.map((x) => x - (v[0] + v[1] + v[2]) / 3) : null);
    const gr = rs.map((r) => r.grain).filter((v) => v !== null && v !== undefined);
    return { n: rs.length, p1: pct[1], p50: pct[4], p99: pct[7], p998: pct[8],
             sat: median(rs.map((r) => r.sat_med)), sat90: median(rs.map((r) => r.sat_p90)),
             zones: zc, zabs: z, grain: gr.length ? median(gr) : null,
             width: median(rs.map((r) => r.active[0])), aspect: median(rs.map((r) => r.aspect)) };
}

// majority frame type, as the toolkit's class filter
function classes(res) {
    const c = { mono: 0, toned: 0, colour: 0 };
    for (const r of res) if (!r.error) c[r.cls]++;
    return c;
}

// ------------------------------------------------------------------ fit (fit.py + castfit.py)
// base: complete engine opts (the panel's current look). test: [{data,w,h,comps}].
// settings: { cls: [..] | null, k: 0.3..0.8, grain: bool, aspect: bool, researchGrain: number|null }
// progress(msg) may return a promise (lets the panel repaint).
async function fit(base, res, test, settings, progress) {
    settings = settings || {};
    const tick = async (m) => { if (progress) await progress(m); };
    const ref = agg(res, settings.cls);
    if (!ref) throw new Error("No usable frames for that frame type.");
    const fitBase = Object.assign(E.merge(base), { frame: "none", titleOn: false, amount: 1, seed: 1,
        fringeLat: 0, fringeAxial: 0, fringeRx: 0, fringeRy: 0, fringeBx: 0, fringeBy: 0 });
    const ex = {};
    const val = (key) => ex[key] !== undefined ? ex[key] : fitBase[key];
    let renders = 0;
    const renderAgg = async () => {
        renders++;
        await tick("Fitting: test render " + renders + "…");
        const o = Object.assign({}, fitBase, JSON.parse(JSON.stringify(ex)));
        const out = [];
        for (const t of test) {
            const px = E.render(t.data, t.w, t.h, t.comps, o, {});
            out.push(measure(px, t.w, t.h, 4));
        }
        return agg(out, null);
    };
    // levels and contrast (fit.py); run again after the colour step, which moves them
    let r;
    const rr = ref.p998 - ref.p1;
    const levels = async (iters) => {
        for (let it = 0; it < iters; it++) {
            r = await renderAgg();
            const rn = r.p998 - r.p1;
            ex.contrast = round3(clamp(val("contrast") * Math.pow(rr / Math.max(rn, 1), 0.9), 0.6, 2.2));
            r = await renderAgg();
            ex.gradeWhite = round3(clamp(val("gradeWhite") * ref.p998 / Math.max(r.p998, 1), 0.5, 1.1));
            ex.gradeBlack = round3(clamp(val("gradeBlack") + (ref.p1 - r.p1) / 255 * 0.9, -0.1, 0.2));
            r = await renderAgg();
            if (Math.abs(ref.p998 - r.p998) < 4 && Math.abs(ref.p1 - r.p1) < 3 && Math.abs(rr - (r.p998 - r.p1)) < 6) break;
        }
    };
    await levels(4);
    // colour (castfit.py): only when the frames are in colour and the look renders colour
    const colourRef = settings.colour !== undefined ? settings.colour : (settings.cls ? settings.cls.indexOf("colour") >= 0 : classes(res).colour * 2 > ref.n);
    const k = settings.k !== undefined ? settings.k : 0.6;
    let didColour = false;
    if (colourRef && fitBase.mode !== "bw") {
        didColour = true;
        for (let it = 0; it < 3; it++) {
            if (ref.sat > 0.02 && r.sat > 0.02) {
                const f = clamp(Math.pow(ref.sat / r.sat, 0.5), 0.6, 1.5);
                ex.saturation = round3(clamp(val("saturation") * f, 0.3, 1.35));
                r = await renderAgg();
            }
            const d = ref.zones.map((a, i) => (a === null || r.zones[i] === null) ? null : a.map((v, c) => v - r.zones[i][c]));
            const [zs, zm, zh] = d;
            if (zs) { const lift = val("gradeLift"); ex.gradeLift = [0, 1, 2].map((i) => round4(lift[i] + k * zs[i] / 255 * 1.6)); }
            if (zh) {
                const gg = val("gradeGain"), lvl = Math.max(mean3(ref.zabs[2]), 60);
                ex.gradeGain = [0, 1, 2].map((i) => round4(gg[i] * (1 + k * zh[i] / lvl * 2.2)));
            }
            if (zm) {
                const t = val("timing"), lvl = Math.max(mean3(ref.zabs[1]), 40);
                ex.timing = [0, 1, 2].map((i) => Math.round(clamp(t[i] + k * 0.5 * zm[i] / lvl * 2.2 / 0.06, -16, 16) * 100) / 100);
            }
            r = await renderAgg();
        }
        await levels(2);
    }
    // grain, relative to the reference sets (writecal.py)
    let grainNote = "";
    if (settings.grain !== false && ref.grain) {
        const g0 = settings.researchGrain !== undefined && settings.researchGrain !== null ? settings.researchGrain : fitBase.grain;
        const f = clamp(Math.pow(ref.grain / REF_GRAIN_MEDIAN, 0.7), 0.55, 1.6);
        ex.grain = round3(g0 * f);
        if (ref.width < 800) grainNote = "frames are small, so grain is a rough guess";
    }
    if (settings.aspect !== false && ref.aspect) ex.aspect = Math.round(ref.aspect * 100) / 100;
    return { extra: ex, ref, rend: r, colour: didColour, grainNote, renders };
}

function clamp(v, lo, hi) { return Math.min(hi, Math.max(lo, v)); }
function round3(v) { return Math.round(v * 1000) / 1000; }
function round4(v) { return Math.round(v * 10000) / 10000; }
function mean3(a) { return (a[0] + a[1] + a[2]) / 3; }

function fmt(a) {
    if (!a) return "-";
    return "blacks " + Math.round(a.p1) + ", whites " + Math.round(a.p998) + ", mid " + Math.round(a.p50) + ", sat " + a.sat.toFixed(2);
}

// test images: "FLR1" | u16 count | per image: u16 w, u16 h, w*h*3 RGB bytes
function readTestPack(buf) {
    const u8 = new Uint8Array(buf);
    const dv = new DataView(u8.buffer, u8.byteOffset, u8.byteLength);
    if (String.fromCharCode(u8[0], u8[1], u8[2], u8[3]) !== "FLR1") throw new Error("Bad test image pack.");
    const n = dv.getUint16(4, true); let off = 6; const out = [];
    for (let i = 0; i < n; i++) {
        const w = dv.getUint16(off, true), h = dv.getUint16(off + 2, true); off += 4;
        out.push({ w, h, comps: 3, data: u8.slice(off, off + w * h * 3) }); off += w * h * 3;
    }
    return out;
}

const api = { measure, agg, classes, fit, fmt, readTestPack, REF_GRAIN_MEDIAN, MEASURE_WIDTH };
if (typeof module !== "undefined" && module.exports) module.exports = api;
root.FilmFit = api;
})(typeof globalThis !== "undefined" ? globalThis : this);
