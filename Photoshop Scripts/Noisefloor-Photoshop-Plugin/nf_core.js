// Noisefloor — core helpers: hashing, noise functions, blurs, rank filters, colour.
// Everything random is a pure function of (global x, global y, seed), so a picture
// rendered in strips, or as a preview crop, is identical to one rendered in one go.

const NF_CORE = (() => {
    // ---------------------------------------------------------------- hashing
    function hash3(x, y, s) {
        let h = Math.imul(x | 0, 0x27d4eb2d) ^ Math.imul(y | 0, 0x165667b1) ^ Math.imul(s | 0, 0x9e3779b1);
        h = Math.imul(h ^ (h >>> 15), 0x85ebca6b);
        h = Math.imul(h ^ (h >>> 13), 0xc2b2ae35);
        return (h ^ (h >>> 16)) >>> 0;
    }
    const INV32 = 1 / 4294967296;
    function rnd(x, y, s) { return hash3(x, y, s) * INV32; }                    // [0,1)
    function srnd(x, y, s) { return hash3(x, y, s) * INV32 * 2 - 1; }           // [-1,1)
    function gauss(x, y, s) {                                                   // N(0,1)
        const u = (hash3(x, y, s) + 0.5) * INV32, v = hash3(x, y, s ^ 0x5bd1e995) * INV32;
        return Math.sqrt(-2 * Math.log(u)) * Math.cos(6.283185307179586 * v);
    }
    // Poisson-distributed count with mean m, from one uniform (inverse CDF)
    function poisson(m, u) {
        if (m <= 0) return 0;
        if (m > 30) { const g = Math.sqrt(m) * Math.sqrt(-2 * Math.log(Math.max(u, 1e-9))) * Math.cos(6.2831853 * ((u * 7919) % 1)); return Math.max(0, Math.round(m + g)); }
        let k = 0, p = Math.exp(-m), c = p;
        while (u > c && k < 200) { k++; p *= m / k; c += p; }
        return k;
    }

    // ---------------------------------------------------------------- lattice noise
    // Value noise with cubic (smootherstep) interpolation, lattice values ~N(0,1)-ish (uniform scaled to unit variance)
    const SQ3 = 1.7320508;
    function lat(ix, iy, s) { return srnd(ix, iy, s) * SQ3; }
    function fade(t) { return t * t * t * (t * (t * 6 - 15) + 10); }
    function valueNoise(x, y, s) {
        const ix = Math.floor(x), iy = Math.floor(y), fx = fade(x - ix), fy = fade(y - iy);
        const a = lat(ix, iy, s), b = lat(ix + 1, iy, s), c = lat(ix, iy + 1, s), d = lat(ix + 1, iy + 1, s);
        const ab = a + (b - a) * fx, cd = c + (d - c) * fx;
        return (ab + (cd - ab) * fy) * 1.6; // smooth interpolation loses variance; ~1.6 brings it back near 1
    }
    // Gradient (Perlin-style) noise
    function gradNoise(x, y, s) {
        const ix = Math.floor(x), iy = Math.floor(y), fx = x - ix, fy = y - iy, u = fade(fx), v = fade(fy);
        const g = (gx, gy, dx, dy) => { const a = rnd(gx, gy, s) * 6.283185307179586; return Math.cos(a) * dx + Math.sin(a) * dy; };
        const n00 = g(ix, iy, fx, fy), n10 = g(ix + 1, iy, fx - 1, fy), n01 = g(ix, iy + 1, fx, fy - 1), n11 = g(ix + 1, iy + 1, fx - 1, fy - 1);
        const a = n00 + (n10 - n00) * u, b = n01 + (n11 - n01) * u;
        return (a + (b - a) * v) * 2.6;
    }
    // Cellular (Worley): returns [F1, F2] distances in cell units
    function cellular(x, y, s, jitter) {
        const ix = Math.floor(x), iy = Math.floor(y);
        let f1 = 9, f2 = 9;
        for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) {
            const cx = ix + i, cy = iy + j;
            const px = cx + 0.5 + (rnd(cx, cy, s) - 0.5) * jitter, py = cy + 0.5 + (rnd(cx, cy, s + 1) - 0.5) * jitter;
            const dx = px - x, dy = py - y, d = Math.sqrt(dx * dx + dy * dy);
            if (d < f1) { f2 = f1; f1 = d; } else if (d < f2) f2 = d;
        }
        return [f1, f2];
    }

    // ---------------------------------------------------------------- coloured noise field
    // A noise field over the buffer, built from octaves so its spectrum falls as 1/f^beta (2D):
    // beta 0 white, 1 pink, 2 brown; below 0 the low frequencies are taken out (blue, violet).
    // size = the finest scale in px. Anisotropy: angle (deg) and stretch (>1 = streaks along the angle).
    function colouredField(w, h, x0, y0, opt) {
        const out = new Float32Array(w * h);
        const size = Math.max(0.5, opt.size || 1), beta = opt.beta || 0, seed = opt.seed | 0;
        const stretch = Math.max(1, opt.stretch || 1), ang = (opt.angle || 0) * Math.PI / 180, ca = Math.cos(ang), sa = Math.sin(ang);
        const maxScale = Math.max(4, opt.maxScale || 512);
        const octs = [];
        let s = size, k = 0;
        const top = beta > 0 ? maxScale : size;
        while (s <= top * 1.0001 && k < 12) { octs.push({ s, a: Math.pow(s / size, (Math.max(0, beta) - 2) / 2) }); s *= 2; k++; }
        let norm = 0; for (const o of octs) norm += o.a * o.a; norm = 1 / Math.sqrt(norm);
        const white = size <= 1.0001 && stretch === 1;
        for (let y = 0; y < h; y++) {
            const gy = y + y0;
            for (let x = 0; x < w; x++) {
                const gx = x + x0;
                const u = (gx * ca + gy * sa) / stretch, v = (-gx * sa + gy * ca);
                let n = 0;
                for (let o = 0; o < octs.length; o++) {
                    const sc = octs[o].s;
                    if (o === 0 && white) n += octs[o].a * gauss(gx, gy, seed);
                    else n += octs[o].a * valueNoise(u / sc, v / sc, seed + o * 101);
                }
                out[y * w + x] = n * norm;
            }
        }
        if (beta < 0) { // high-pass: subtract a blurred copy; violet (-2) takes out more
            const g = Math.min(1, -beta / 2) * 0.97, r = Math.max(1, Math.round(size));
            const lo = boxBlur(out, w, h, r, r);
            const N = (2 * r + 1) * (2 * r + 1), sd = Math.sqrt(Math.max(0.05, 1 - 2 * g / N + g * g / N));
            for (let i = 0; i < out.length; i++) out[i] = (out[i] - g * lo[i]) / sd;
        }
        return out;
    }

    // ---------------------------------------------------------------- blurs
    // Separable box blur (running sums), edge-clamped. rx, ry radii in px (integers).
    function boxBlur(src, w, h, rx, ry) {
        let a = src, b = new Float32Array(w * h);
        if (rx > 0) {
            const n = 2 * rx + 1;
            for (let y = 0; y < h; y++) {
                const o = y * w; let s = 0;
                for (let i = -rx; i <= rx; i++) s += a[o + Math.min(w - 1, Math.max(0, i))];
                for (let x = 0; x < w; x++) {
                    b[o + x] = s / n;
                    s += a[o + Math.min(w - 1, x + rx + 1)] - a[o + Math.max(0, x - rx)];
                }
            }
            a = b; b = new Float32Array(w * h);
        }
        if (ry > 0) {
            const n = 2 * ry + 1;
            for (let x = 0; x < w; x++) {
                let s = 0;
                for (let i = -ry; i <= ry; i++) s += a[Math.min(h - 1, Math.max(0, i)) * w + x];
                for (let y = 0; y < h; y++) {
                    b[y * w + x] = s / n;
                    s += a[Math.min(h - 1, y + ry + 1) * w + x] - a[Math.max(0, y - ry) * w + x];
                }
            }
            a = b;
        }
        return a === src ? Float32Array.from(src) : a;
    }
    // Gaussian approximated by three box blurs
    function gaussBlur(src, w, h, sigma) {
        if (!(sigma > 0.3)) return Float32Array.from(src);
        const n = 3, wIdeal = Math.sqrt(12 * sigma * sigma / n + 1);
        let wl = Math.floor(wIdeal); if (wl % 2 === 0) wl--;
        const m = Math.round((12 * sigma * sigma - n * wl * wl - 4 * n * wl - 3 * n) / (-4 * wl - 4));
        let a = src;
        for (let i = 0; i < n; i++) { const r = ((i < m ? wl : wl + 2) - 1) / 2; a = boxBlur(a, w, h, r, r); }
        return a;
    }
    // Directional blur along one axis only (for streaks)
    function axisBlur(src, w, h, sigma, vertical) {
        if (!(sigma > 0.3)) return Float32Array.from(src);
        const r = Math.max(1, Math.round(sigma * 1.7));
        let a = vertical ? boxBlur(src, w, h, 0, r) : boxBlur(src, w, h, r, 0);
        a = vertical ? boxBlur(a, w, h, 0, r) : boxBlur(a, w, h, r, 0);
        return a;
    }

    // ---------------------------------------------------------------- rank filters
    // Separable sliding max (or min) over a square of radius r (monotonic deque, O(n))
    function slideMax(src, w, h, r, isMin) {
        if (r < 1) return Float32Array.from(src);
        const better = isMin ? (p, q) => p <= q : (p, q) => p >= q;
        const tmp = new Float32Array(w * h), out = new Float32Array(w * h);
        const dq = new Int32Array(Math.max(w, h) + 2 * r + 2);
        const pass = (get, set, len, lines) => {
            for (let L = 0; L < lines; L++) {
                let hd = 0, tl = 0;
                for (let i = 0; i < len + r; i++) {
                    if (i < len) { const v = get(L, i); while (tl > hd && better(v, get(L, dq[tl - 1]))) tl--; dq[tl++] = i; }
                    const c = i - r;
                    if (c >= 0) { while (dq[hd] < c - r) hd++; set(L, c, get(L, dq[hd])); }
                }
            }
        };
        pass((y, x) => src[y * w + x], (y, x, v) => { tmp[y * w + x] = v; }, w, h);
        pass((x, y) => tmp[y * w + x], (x, y, v) => { out[y * w + x] = v; }, h, w);
        return out;
    }

    // ---------------------------------------------------------------- colour
    function luma(r, g, b) { return 0.2126 * r + 0.7152 * g + 0.0722 * b; }
    const LIN = new Float32Array(4097);
    for (let i = 0; i <= 4096; i++) { const c = i / 4096; LIN[i] = c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }
    function toLin(c) { c = c < 0 ? 0 : (c > 1 ? 1 : c); return LIN[Math.round(c * 4096)]; }
    function toSRGB(l) { if (l <= 0) return l * 12.92; return l <= 0.0031308 ? l * 12.92 : 1.055 * Math.pow(l, 1 / 2.4) - 0.055; }
    function rgb2hsl(r, g, b) {
        const mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2;
        if (mx - mn < 1e-6) return [0, 0, l];
        const d = mx - mn, s = l > 0.5 ? d / (2 - mx - mn) : d / (mx + mn);
        let hh;
        if (mx === r) hh = (g - b) / d + (g < b ? 6 : 0); else if (mx === g) hh = (b - r) / d + 2; else hh = (r - g) / d + 4;
        return [hh * 60, s, l];
    }
    function clamp(v, lo, hi) { return v < lo ? lo : (v > hi ? hi : v); }
    // Tone weight: Bernstein blend of shadow / mid / highlight weights (all 1 = even everywhere)
    function toneWeight(L, s, m, hgh) { const t = clamp(L, 0, 1), u = 1 - t; return s * u * u + m * 2 * t * u + hgh * t * t; }

    return { hash3, rnd, srnd, gauss, poisson, valueNoise, gradNoise, cellular, colouredField, boxBlur, gaussBlur, axisBlur, slideMax, luma, toLin, toSRGB, rgb2hsl, clamp, toneWeight };
})();
if (typeof module !== "undefined") module.exports = NF_CORE;
