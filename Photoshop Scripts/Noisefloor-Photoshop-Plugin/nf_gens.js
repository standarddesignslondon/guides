// Noisefloor — generators (phase 1: chemical, sensor, audio-born, digital, pixel-randomising).
// Each generator: { id, name, family, hint, params:[{id,name,min,max,step,def,hint}], options:[{id,name,choices,def}],
//   margin(p) -> px of context it needs around a strip, run(ctx, p) -> { P: [r,g,b,a], reach? } }
// ctx = { w, h, x0, y0 (global position of the buffer), P: [r,g,b,a] Float32Arrays 0..1, mask (area 0..1 or null), seed }
// All sizes are in document pixels. Randomness is keyed to global pixel coordinates.

const NF_GENS = (() => {
    const C = (typeof NF_CORE !== "undefined") ? NF_CORE : require("./nf_core.js");
    const { rnd, srnd, gauss, poisson, valueNoise, gradNoise, cellular, colouredField, boxBlur, gaussBlur, axisBlur, slideMax, luma, toLin, toSRGB, clamp } = C;

    const copy = (P) => P.map(a => Float32Array.from(a));
    const lumaOf = (P, n) => { const L = new Float32Array(n); for (let i = 0; i < n; i++) L[i] = luma(P[0][i], P[1][i], P[2][i]); return L; };
    const COLOUR3 = [["mono", "Monochrome"], ["rgb", "Each channel its own"], ["mixed", "Mixed (luma + some colour)"]];
    // distribute a scalar noise per channel by colour mode; returns three fields
    function colourise(mode, make, chroma) {
        if (mode === "mono") { const f = make(0); return [f, f, f]; }
        if (mode === "rgb") return [make(0), make(1), make(2)];
        const L = make(0), a = make(1), b = make(2), c = chroma == null ? 0.35 : chroma, n = L.length;
        const R = new Float32Array(n), G = new Float32Array(n), B = new Float32Array(n);
        for (let i = 0; i < n; i++) { R[i] = L[i] + c * a[i]; G[i] = L[i] - c * 0.5 * (a[i] + b[i]); B[i] = L[i] + c * b[i]; }
        return [R, G, B];
    }
    function applyDist(v, dist) {
        if (dist === "uniform") return clamp(v / 1.7, -1, 1) * 1.7;
        if (dist === "impulse") return Math.abs(v) > 2.1 ? Math.sign(v) * 3 : 0;
        if (dist === "binary") return v >= 0 ? 1 : -1;
        if (dist === "lognormal") return Math.exp(v * 0.6) - 1.2;
        return v;
    }

    const G = [];

    // =========================================================== 1. Chemical and photographic

    // Silver grain: a Boolean model, as in Newson, Faraj, Delon and Galerne (IPOL 2017): grains are discs of random
    // radius dropped as a Poisson process whose density is set by the local tone, so the covered fraction matches it.
    // Grains are drawn onto a K x K super-sampled grid, averaged down to pixels, then softened by the enlarger (a Gaussian).
    G.push({
        id: "silver", name: "Silver grain (physical model)", family: "Chemical and photographic",
        hint: "Grains of silver dropped at random, as many as the tone needs, then printed through a slightly soft enlarger lens. Grain radius is a fraction of a pixel for a fine scan; larger for pushed film or big enlargements. Bigger softness = smoother, quieter grain.",
        params: [
            { id: "radius", name: "Grain radius (px)", min: 0.05, max: 4, step: 0.01, def: 0.25 },
            { id: "spread", name: "Size variation", min: 0, max: 1, step: 0.01, def: 0.4, hint: "Spread of grain sizes (log-normal)." },
            { id: "soft", name: "Enlarger softness (px)", min: 0.3, max: 4, step: 0.05, def: 0.75 },
            { id: "clump", name: "Clumping", min: 0, max: 1, step: 0.01, def: 0.15, hint: "Grains bunch together in places, as in fast or badly agitated film." },
            { id: "clumpSize", name: "Clump size (px)", min: 1, max: 80, step: 0.5, def: 4 },
            { id: "quality", name: "Sub-samples per side", min: 1, max: 5, step: 1, def: 3, hint: "3 is good; 4 or 5 for very fine grain (slower)." },
            { id: "dyeColour", name: "Colour in dye grain", min: 0, max: 1, step: 0.01, def: 0.35, hint: "Dye layers only: how much the three layers' grain differs. Prints show far less colour than the raw layers." }
        ],
        options: [
            { id: "colour", name: "Grain on", choices: [["mono", "Lightness (black-and-white film)"], ["dye", "Each channel (colour dye layers)"]], def: "mono" },
            { id: "polarity", name: "Polarity", choices: [["neg", "Print from a negative"], ["pos", "Slide (reversal film)"]], def: "neg" }
        ],
        margin: p => Math.ceil(2 * p.radius * Math.exp(2.5 * p.spread) * 1.35 + 3 * p.soft + 4),
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, seed = ctx.seed;
            const out = copy(P);
            const L = lumaOf(P, n);
            const K = Math.max(1, Math.round(p.quality)), SW = w * K, SH = h * K;
            const chans = p.colour === "dye" ? [0, 1, 2] : [-1];
            const dyeScale = [1.0, 0.9, 1.35]; // blue-sensitive layer coarsest
            const grid = new Uint8Array(SW * SH);
            for (const ch of chans) {
                grid.fill(0);
                const tone = ch < 0 ? L : P[ch];
                const rs = ch < 0 ? 1 : dyeScale[ch], sd = seed + (ch + 1) * 7777;
                const r0 = p.radius * rs, er2 = r0 * r0 * Math.exp(2 * p.spread * p.spread), rmx = Math.min(30, r0 * Math.exp(2.5 * p.spread));
                const csz = Math.max(1, Math.ceil(rmx * 1.35));
                const cx0 = Math.floor((x0 - csz) / csz), cx1 = Math.floor((x0 + w + csz) / csz), cy0 = Math.floor((y0 - csz) / csz), cy1 = Math.floor((y0 + h + csz) / csz);
                for (let cy = cy0; cy <= cy1; cy++) for (let cx = cx0; cx <= cx1; cx++) {
                    const bx = clamp(Math.floor((cx + 0.5) * csz) - x0, 0, w - 1), by = clamp(Math.floor((cy + 0.5) * csz) - y0, 0, h - 1);
                    let u = tone[by * w + bx]; if (p.polarity === "neg") u = 1 - u; // negative: dense where the print is dark
                    u = clamp(u, 0.0005, 0.995);
                    let lam = -Math.log(1 - u) / (Math.PI * er2);
                    if (p.clump > 0) { const cl = valueNoise(cx * csz / p.clumpSize, cy * csz / p.clumpSize, sd + 5); lam *= Math.max(0.05, 1 + p.clump * cl * 0.8); u = 1 - Math.exp(-lam * Math.PI * er2); }
                    const cnt = poisson(lam * csz * csz, rnd(cx, cy, sd));
                    for (let k = 0; k < cnt; k++) {
                        const gxp = (cx + rnd(cx * 131 + k, cy, sd + 1)) * csz, gyp = (cy + rnd(cx, cy * 131 + k, sd + 2)) * csz;
                        const r = Math.min(rmx, r0 * Math.exp(p.spread * gauss(cx * 17 + k, cy * 13 - k, sd + 3))), r2 = r * r * K * K;
                        // splat onto the super-sampled grid
                        const sx = (gxp - x0) * K, sy = (gyp - y0) * K, rr = r * K;
                        const ax = Math.max(0, Math.ceil(sx - rr - 0.5)), bxx = Math.min(SW - 1, Math.floor(sx + rr - 0.5)), ay = Math.max(0, Math.ceil(sy - rr - 0.5)), byy = Math.min(SH - 1, Math.floor(sy + rr - 0.5));
                        for (let yy = ay; yy <= byy; yy++) { const dy = yy + 0.5 - sy, o = yy * SW; for (let xx = ax; xx <= bxx; xx++) { const dx = xx + 0.5 - sx; if (dx * dx + dy * dy < r2) grid[o + xx] = 1; } }
                    }
                }
                const cov = new Float32Array(n), inv = 1 / (K * K);
                for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let s = 0; for (let j = 0; j < K; j++) { const o = (y * K + j) * SW + x * K; for (let i = 0; i < K; i++) s += grid[o + i]; } cov[y * w + x] = s * inv; }
                const sm = gaussBlur(cov, w, h, p.soft);
                if (p.polarity === "neg") for (let i = 0; i < n; i++) sm[i] = 1 - sm[i];
                if (ch < 0) { for (let i = 0; i < n; i++) { const d = sm[i] - L[i]; out[0][i] = P[0][i] + d; out[1][i] = P[1][i] + d; out[2][i] = P[2][i] + d; } }
                else out[ch] = sm;
            }
            if (p.colour === "dye" && p.dyeColour < 1) {
                const k = p.dyeColour;
                for (let i = 0; i < n; i++) {
                    const d0 = out[0][i] - P[0][i], d1 = out[1][i] - P[1][i], d2 = out[2][i] - P[2][i], m = (d0 + d1 + d2) / 3;
                    out[0][i] = P[0][i] + m + (d0 - m) * k; out[1][i] = P[1][i] + m + (d1 - m) * k; out[2][i] = P[2][i] + m + (d2 - m) * k;
                }
            }
            return { P: out };
        }
    });

    // Development: the darkroom's own faults
    G.push({
        id: "develop", name: "Development faults", family: "Chemical and photographic",
        hint: "Mottle in flat areas, reticulation (the emulsion crazing after a temperature shock), adjacency effects and Mackie lines at edges, bromide drag streaks, and drying marks.",
        params: [
            { id: "amount", name: "Strength", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "scale", name: "Scale (px)", min: 1, max: 300, step: 1, def: 40, hint: "Mottle blotch size, reticulation cell size, edge-effect width, drag length or mark size." },
            { id: "detail", name: "Detail", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "angle", name: "Drag direction (°)", min: 0, max: 359, step: 1, def: 90, hint: "Bromide drag only: 90 flows down the frame." }
        ],
        options: [{ id: "kind", name: "Fault", choices: [["mottle", "Mottle (uneven density)"], ["retic", "Reticulation"], ["adjacency", "Adjacency effect and Mackie lines"], ["drag", "Bromide drag"], ["drying", "Drying marks"]], def: "mottle" }],
        margin: p => p.kind === "drag" ? Math.ceil(p.scale * 3) + 4 : Math.ceil(p.scale * 1.5) + 4,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P), L = lumaOf(P, n), a = p.amount;
            const addL = (i, d) => { out[0][i] += d; out[1][i] += d; out[2][i] += d; };
            if (p.kind === "mottle") {
                const f = colouredField(w, h, x0, y0, { size: p.scale, beta: 2 - p.detail, seed: sd, maxScale: p.scale * 8 });
                // strongest in flat areas: local contrast of the blurred tone
                const bl = gaussBlur(L, w, h, Math.max(1, p.scale / 6));
                for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                    const i = y * w + x, gx = Math.abs(bl[y * w + Math.min(w - 1, x + 1)] - bl[y * w + Math.max(0, x - 1)]), gy = Math.abs(bl[Math.min(h - 1, y + 1) * w + x] - bl[Math.max(0, y - 1) * w + x]);
                    const flat = Math.exp(-(gx + gy) * 40), t = L[i];
                    addL(i, a * 0.12 * f[i] * flat * 4 * t * (1 - t));
                }
            } else if (p.kind === "retic") {
                const sc = Math.max(1.5, p.scale / 6);
                for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                    const gx = x + x0, gy = y + y0;
                    const wob = p.detail * 0.6;
                    const u = gx / sc + wob * valueNoise(gx / (sc * 3), gy / (sc * 3), sd + 9), v = gy / sc + wob * valueNoise(gx / (sc * 3) + 50, gy / (sc * 3), sd + 10);
                    const [f1, f2] = cellular(u, v, sd, 1);
                    const ridge = Math.exp(-(f2 - f1) * 9); // 1 on the crack network
                    const i = y * w + x, t = L[i];
                    addL(i, a * 0.5 * (ridge - 0.25) * (0.3 + 2.8 * t * (1 - t)) * (gauss(gx, gy, sd + 11) * 0.15 + 1));
                }
            } else if (p.kind === "adjacency") {
                const r = Math.max(0.8, p.scale / 10);
                const b1 = gaussBlur(L, w, h, r), b2 = gaussBlur(L, w, h, r * 3);
                for (let i = 0; i < n; i++) addL(i, a * (1.5 * (L[i] - b1[i]) + 2.5 * p.detail * (b1[i] - b2[i])));
            } else if (p.kind === "drag") {
                // exhausted developer flowing on from dense (bright-printing) areas: leaky trail along the direction
                const ang = p.angle * Math.PI / 180, dx = Math.round(Math.cos(ang)), dy = Math.round(Math.sin(ang));
                const vertical = Math.abs(dy) >= Math.abs(dx), dir = vertical ? (dy >= 0 ? 1 : -1) : (dx >= 0 ? 1 : -1);
                const decay = Math.exp(-1 / Math.max(1, p.scale)), trail = new Float32Array(n);
                const ex = (i) => Math.max(0, L[i] - 0.6) * 2.5;
                if (vertical) {
                    for (let x = 0; x < w; x++) { let s = 0; for (let k = 0; k < h; k++) { const y = dir > 0 ? k : h - 1 - k, i = y * w + x; s = s * decay + ex(i) * (1 - decay); trail[i] = s * (1 + 0.6 * p.detail * valueNoise((x + x0) / 2.5, 0, sd)); } }
                } else {
                    for (let y = 0; y < h; y++) { let s = 0; for (let k = 0; k < w; k++) { const x = dir > 0 ? k : w - 1 - k, i = y * w + x; s = s * decay + ex(i) * (1 - decay); trail[i] = s * (1 + 0.6 * p.detail * valueNoise(0, (y + y0) / 2.5, sd)); } }
                }
                for (let i = 0; i < n; i++) addL(i, a * 0.6 * Math.max(0, trail[i] - ex(i) * 0.5) * (1 - L[i] * 0.5));
            } else { // drying marks: sparse soft rings
                const cs = Math.max(8, Math.round(p.scale * 2)), dens = 0.15 + p.detail * 0.6;
                for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                    const gx = x + x0, gy = y + y0, cx = Math.floor(gx / cs), cy = Math.floor(gy / cs);
                    let v = 0;
                    for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) {
                        const qx = cx + i, qy = cy + j;
                        if (rnd(qx, qy, sd) > dens) continue;
                        const mx = (qx + rnd(qx, qy, sd + 1)) * cs, my = (qy + rnd(qx, qy, sd + 2)) * cs, R = p.scale * (0.3 + 0.7 * rnd(qx, qy, sd + 3));
                        const d = Math.hypot(gx - mx, gy - my) / R;
                        if (d < 1.15) v += (d < 1 ? 0.25 * d * d : 0) + Math.exp(-Math.pow((d - 1) * 14, 2)) * (0.8 + 0.4 * valueNoise(gx / 3, gy / 3, sd + 4));
                    }
                    const i = y * w + x; addL(i, -a * 0.12 * v);
                }
            }
            return { P: out };
        }
    });

    // =========================================================== 2. Electronic sensors

    G.push({
        id: "sensor", name: "Sensor noise", family: "Electronic sensors",
        hint: "A digital sensor, worked in linear light: shot noise grows with brightness, read noise sits in the shadows, plus fixed-pattern noise, banding, hot pixels, Bayer colour blotches and noise-reduction smear.",
        params: [
            { id: "iso", name: "Gain (ISO)", min: 0, max: 1, step: 0.01, def: 0.35, hint: "Shot noise. 0.2 is about ISO 800 on a small sensor, 1 is a phone in the dark." },
            { id: "read", name: "Read noise", min: 0, max: 1, step: 0.01, def: 0.25 },
            { id: "prnu", name: "Pixel gain pattern (PRNU)", min: 0, max: 1, step: 0.01, def: 0.1 },
            { id: "dsnu", name: "Dark offset pattern (DSNU)", min: 0, max: 1, step: 0.01, def: 0.1 },
            { id: "rows", name: "Row banding", min: 0, max: 1, step: 0.01, def: 0.1 },
            { id: "cols", name: "Column banding", min: 0, max: 1, step: 0.01, def: 0.05 },
            { id: "hot", name: "Hot pixels (per megapixel)", min: 0, max: 2000, step: 1, def: 30, hint: "Dark current: long exposures and warm sensors make more." },
            { id: "chromaBlur", name: "Colour blotch size (px)", min: 0, max: 12, step: 0.1, def: 1.5 },
            { id: "nr", name: "Noise reduction smear", min: 0, max: 1, step: 0.01, def: 0, hint: "The watercolour look of a phone's noise reduction." },
            { id: "pxSize", name: "Sensor pixel (px)", min: 1, max: 8, step: 1, def: 1, hint: "Larger than 1 treats the picture as coming from a lower-resolution sensor." }
        ],
        options: [{ id: "bayer", name: "Colour filter", choices: [["bayer", "Bayer mosaic (colour blotches)"], ["mono", "Monochrome sensor"], ["full", "Full colour per pixel (Foveon, 3CCD)"]], def: "bayer" }],
        margin: p => Math.ceil(p.chromaBlur * 3 + p.nr * 6 + p.pxSize * 2 + 4),
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, ps = Math.max(1, Math.round(p.pxSize));
            const lin = [new Float32Array(n), new Float32Array(n), new Float32Array(n)];
            for (let c = 0; c < 3; c++) for (let i = 0; i < n; i++) lin[c][i] = toLin(P[c][i]);
            const kShot = 0.0025 + p.iso * p.iso * 0.06, sRead = p.read * p.read * 0.02 + p.read * 0.004;
            const hotP = p.hot / 1e6 * ps * ps;
            const N = [new Float32Array(n), new Float32Array(n), new Float32Array(n)];
            // noise per sensor site; site (sx,sy) covers ps x ps document px
            const siteNoise = (sx, sy, c, sig) => {
                let v = 0;
                v += Math.sqrt(Math.max(0, sig) * kShot) * gauss(sx, sy, sd + c * 3);
                v += sRead * gauss(sx, sy, sd + 50 + c);
                v += sig * p.prnu * 0.04 * gauss(sx, sy, 0x51ed + c);           // fixed pattern: seed doesn't change it
                v += p.dsnu * 0.006 * gauss(sx, sy, 0x7a11 + c) + p.dsnu * 0.004 * gauss(sx, 0, 0x7a12);
                v += p.rows * 0.01 * gauss(0, sy, sd + 90) + p.cols * 0.008 * gauss(sx, 0, 0x6c01);
                if (hotP > 0 && rnd(sx, sy, 0x4f7 + c) < hotP) v += 0.2 + 0.8 * rnd(sx, sy, 0x4f8);
                return v;
            };
            const cfa = (sx, sy) => ((sy & 1) === 0 ? ((sx & 1) === 0 ? 0 : 1) : ((sx & 1) === 0 ? 1 : 2));
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, sx = Math.floor((x + x0) / ps), sy = Math.floor((y + y0) / ps);
                if (p.bayer === "mono") { const v = siteNoise(sx, sy, 0, luma(lin[0][i], lin[1][i], lin[2][i])); N[0][i] = N[1][i] = N[2][i] = v; }
                else if (p.bayer === "full") { for (let c = 0; c < 3; c++) N[c][i] = siteNoise(sx, sy, c, lin[c][i]); }
                else {
                    // bilinear demosaic of the noise: each channel's noise at this pixel = mean of the nearest sites of that colour
                    for (let c = 0; c < 3; c++) {
                        let s = 0, k = 0;
                        for (let j = -1; j <= 1; j++) for (let q = -1; q <= 1; q++) {
                            const tx = sx + q, ty = sy + j;
                            if (cfa(tx, ty) !== c) continue;
                            if (c === 1 && q !== 0 && j !== 0) continue; // green: the four edge neighbours
                            s += siteNoise(tx, ty, 0, lin[c][i]); k++;
                        }
                        N[c][i] = k ? s / k : 0;
                    }
                }
            }
            // colour blotch size: blur the chroma part of the noise
            if (p.chromaBlur > 0.3 && p.bayer !== "mono") {
                const Ln = new Float32Array(n); for (let i = 0; i < n; i++) Ln[i] = (N[0][i] + N[1][i] + N[2][i]) / 3;
                for (let c = 0; c < 3; c++) { const ch = new Float32Array(n); for (let i = 0; i < n; i++) ch[i] = N[c][i] - Ln[i]; const b = gaussBlur(ch, w, h, p.chromaBlur); for (let i = 0; i < n; i++) N[c][i] = Ln[i] + b[i] * (1 + p.chromaBlur * 0.6); }
            }
            const out = copy(P);
            for (let c = 0; c < 3; c++) for (let i = 0; i < n; i++) out[c][i] = toSRGB(lin[c][i] + N[c][i]);
            if (p.nr > 0) { // edge-preserving smoothing (a cheap bilateral on a small window), then mix
                const r = 1 + Math.round(p.nr * 3), sig = 0.02 + p.nr * 0.12;
                const Lr = lumaOf(out, n), res = [new Float32Array(n), new Float32Array(n), new Float32Array(n)];
                for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                    const i = y * w + x; let s0 = 0, s1 = 0, s2 = 0, ws = 0;
                    for (let j = -r; j <= r; j++) { const yy = clamp(y + j, 0, h - 1); for (let q = -r; q <= r; q++) { const xx = clamp(x + q, 0, w - 1), k = yy * w + xx, d = (Lr[k] - Lr[i]) / sig, wt = Math.exp(-d * d); s0 += out[0][k] * wt; s1 += out[1][k] * wt; s2 += out[2][k] * wt; ws += wt; } }
                    res[0][i] = s0 / ws; res[1][i] = s1 / ws; res[2][i] = s2 / ws;
                }
                for (let c = 0; c < 3; c++) for (let i = 0; i < n; i++) out[c][i] = out[c][i] + (res[c][i] - out[c][i]) * Math.min(1, p.nr * 1.3);
            }
            return { P: out };
        }
    });

    // =========================================================== 3. Audio-born noise

    G.push({
        id: "colour", name: "Coloured noise (white to brown)", family: "Audio-born noise",
        hint: "The colours of noise as a texture: white is even pixel hiss, pink (1/f) and brown (1/f²) add ever larger, softer blotches, blue and violet keep only the sharp grit. Also the quickest film grain.",
        params: [
            { id: "amount", name: "Amount (%)", min: 0, max: 60, step: 0.5, def: 8 },
            { id: "beta", name: "Colour (−2 violet … 0 white … 2 brown)", min: -2, max: 2.5, step: 0.05, def: 0 },
            { id: "size", name: "Finest size (px)", min: 0.5, max: 40, step: 0.1, def: 1 },
            { id: "largest", name: "Largest size (px)", min: 4, max: 2000, step: 1, def: 300, hint: "Where pink and brown stop adding bigger blotches." },
            { id: "angle", name: "Direction (°)", min: 0, max: 180, step: 1, def: 0 },
            { id: "stretch", name: "Stretch along the direction", min: 1, max: 40, step: 0.1, def: 1 },
            { id: "chroma", name: "Colour in Mixed mode", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "signal", name: "Follow the picture (grain-like)", min: 0, max: 1, step: 0.01, def: 0, hint: "Scales the noise by tone(1 − tone), like grain, so pure black and white stay clean." }
        ],
        options: [
            { id: "colour", name: "Colour", choices: COLOUR3, def: "mono" },
            { id: "dist", name: "Distribution", choices: [["gauss", "Gaussian"], ["uniform", "Even"], ["lognormal", "Skewed (bright sparks)"], ["impulse", "Impulse (sparse)"], ["binary", "Binary (±)"]], def: "gauss" }
        ],
        margin: p => p.beta < 0 ? Math.ceil(p.size) + 3 : 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P);
            const make = (k) => { const f = colouredField(w, h, x0, y0, { size: p.size, beta: p.beta, seed: sd + k * 1013, angle: p.angle, stretch: p.stretch, maxScale: p.largest }); if (p.dist !== "gauss") for (let i = 0; i < n; i++) f[i] = applyDist(f[i], p.dist); return f; };
            const F = colourise(p.colour, make, p.chroma), a = p.amount / 100;
            for (let i = 0; i < n; i++) {
                let g = a;
                if (p.signal > 0) { const t = luma(P[0][i], P[1][i], P[2][i]); g *= 1 - p.signal + p.signal * 4 * t * (1 - t); }
                out[0][i] += g * F[0][i]; out[1][i] += g * F[1][i]; out[2][i] += g * F[2][i];
            }
            return { P: out };
        }
    });

    G.push({
        id: "crackle", name: "Crackle, pops and hiss", family: "Audio-born noise",
        hint: "Record-surface noise as marks: sparse clicks drawn as short dashes along the scan direction, a few bigger pops, and fine hiss underneath.",
        params: [
            { id: "density", name: "Clicks (per megapixel)", min: 0, max: 20000, step: 10, def: 1500 },
            { id: "length", name: "Click length (px)", min: 1, max: 80, step: 0.5, def: 6 },
            { id: "width", name: "Click width (px)", min: 0.5, max: 6, step: 0.1, def: 1 },
            { id: "pops", name: "Pops (share of big ones)", min: 0, max: 1, step: 0.01, def: 0.08 },
            { id: "strength", name: "Click strength", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "hiss", name: "Hiss (%)", min: 0, max: 30, step: 0.5, def: 3 },
            { id: "soft", name: "Softness (px)", min: 0, max: 3, step: 0.05, def: 0.4 }
        ],
        options: [
            { id: "axis", name: "Scan direction", choices: [["h", "Across (rows)"], ["v", "Down (columns)"]], def: "h" },
            { id: "pol", name: "Clicks are", choices: [["both", "Light and dark"], ["light", "Light"], ["dark", "Dark"]], def: "both" }
        ],
        margin: p => Math.ceil(p.length * 3 + p.width * 4 + p.soft * 3 + 4),
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P), field = new Float32Array(n);
            const L = Math.max(1, p.length * 3), cs = Math.max(8, Math.ceil(L + p.width * 2)), dens = p.density / 1e6;
            const hz = p.axis === "h";
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const gx = x + x0, gy = y + y0, cx = Math.floor(gx / cs), cy = Math.floor(gy / cs);
                let v = 0;
                for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) {
                    const qx = cx + i, qy = cy + j, cnt = poisson(dens * cs * cs, rnd(qx, qy, sd));
                    for (let k = 0; k < cnt; k++) {
                        const mx = (qx + rnd(qx * 7 + k, qy, sd + 1)) * cs, my = (qy + rnd(qx, qy * 7 + k, sd + 2)) * cs;
                        const big = rnd(qx + k, qy - k, sd + 3) < p.pops, len = p.length * (big ? 3 : 0.5 + rnd(qx - k, qy + k, sd + 4)), wid = p.width * (big ? 2 : 0.6 + 0.8 * rnd(k, qx + qy, sd + 5));
                        const along = hz ? gx - mx : gy - my, across = hz ? gy - my : gx - mx;
                        if (Math.abs(along) > len || Math.abs(across) > wid * 2) continue;
                        const sgn = p.pol === "light" ? 1 : (p.pol === "dark" ? -1 : (rnd(qx, qy + k * 3, sd + 6) < 0.5 ? -1 : 1));
                        const fall = Math.exp(-Math.pow(across / wid, 2) * 2) * (1 - Math.pow(Math.abs(along) / len, 3));
                        v += sgn * fall * (big ? 1.4 : 1) * (0.5 + 0.5 * rnd(qx + k, qy + k, sd + 7));
                    }
                }
                field[y * w + x] = v;
            }
            const f2 = p.soft > 0.3 ? gaussBlur(field, w, h, p.soft) : field;
            const hs = p.hiss / 100;
            for (let i = 0; i < n; i++) { const y = (i / w) | 0, x = i - y * w; const d = p.strength * f2[i] + hs * gauss(x + x0, y + y0, sd + 99); out[0][i] += d; out[1][i] += d; out[2][i] += d; }
            return { P: out };
        }
    });

    G.push({
        id: "hum", name: "Hum, wow, flutter and dropouts", family: "Audio-born noise",
        hint: "Tape and line faults along the scan: mains hum as fine bands, wow (slow) and flutter (fast) wobbling each line sideways, and dropouts where the signal vanishes for a stretch.",
        params: [
            { id: "hum", name: "Hum (%)", min: 0, max: 30, step: 0.5, def: 3 },
            { id: "humFreq", name: "Hum bands per 1000 px", min: 1, max: 400, step: 1, def: 50 },
            { id: "harm", name: "Hum harmonics", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "wow", name: "Wow depth (px)", min: 0, max: 60, step: 0.5, def: 0 },
            { id: "wowRate", name: "Wow cycles per 1000 px", min: 0.2, max: 40, step: 0.1, def: 2 },
            { id: "flutter", name: "Flutter depth (px)", min: 0, max: 20, step: 0.1, def: 0.8 },
            { id: "flutterRate", name: "Flutter cycles per 1000 px", min: 5, max: 500, step: 1, def: 80 },
            { id: "drops", name: "Dropouts per 1000 lines", min: 0, max: 200, step: 0.5, def: 4 },
            { id: "dropLen", name: "Dropout length (% of line)", min: 1, max: 100, step: 1, def: 20 }
        ],
        options: [
            { id: "axis", name: "Lines run", choices: [["h", "Across (rows)"], ["v", "Down (columns)"]], def: "h" },
            { id: "fill", name: "Dropouts fill with", choices: [["hold", "The line before (held)"], ["black", "Black"], ["white", "White"], ["noise", "Noise"], ["grey", "Mid grey"]], def: "hold" }
        ],
        margin: p => Math.ceil(p.wow + p.flutter + 4) + (p.axis === "v" ? 0 : 2),
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, sd = ctx.seed, hz = p.axis === "h";
            const lines = hz ? h : w, len = hz ? w : h, l0 = hz ? y0 : x0, p0 = hz ? x0 : y0;
            const out = P.map(a => new Float32Array(a.length));
            const at = (ln, k) => hz ? ln * w + k : k * w + ln;
            for (let ln = 0; ln < lines; ln++) {
                const g = ln + l0;
                const wowOff = p.wow * (Math.sin(g * p.wowRate * 0.0062832 + sd) * 0.7 + 0.3 * valueNoise(g * p.wowRate / 1000, 0, sd + 3));
                const flOff = p.flutter * valueNoise(g * p.flutterRate / 1000, 7, sd + 4);
                const off = wowOff + flOff;
                // dropout on this line?
                let d0 = -1, d1 = -1;
                const dropP = p.drops / 1000;
                if (dropP > 0 && rnd(g, 0, sd + 5) < dropP) { const dl = p.dropLen / 100 * 1000 * (0.4 + rnd(g, 1, sd + 6)); d0 = Math.floor(rnd(g, 2, sd + 7) * 1400) - 200; d1 = d0 + dl; }
                const prev = Math.max(0, ln - 1);
                for (let k = 0; k < len; k++) {
                    const gp = k + p0, i = at(ln, k);
                    // resample along the line at k - off (linear)
                    const s = clamp(k - off, 0, len - 1), s0 = Math.floor(s), f = s - s0, s1 = Math.min(len - 1, s0 + 1);
                    let dropped = false;
                    if (d0 >= 0 || d1 > 0) { const rel = ((gp % 1000) + 1000) % 1000; dropped = rel >= d0 && rel < d1; }
                    for (let c = 0; c < 4; c++) {
                        let v = P[c][at(ln, s0)] * (1 - f) + P[c][at(ln, s1)] * f;
                        if (dropped && c < 3) {
                            if (p.fill === "hold") v = (ln > 0 ? out[c][at(prev, k)] : v);
                            else if (p.fill === "black") v = 0.02; else if (p.fill === "white") v = 0.97; else if (p.fill === "grey") v = 0.5;
                            else v = 0.5 + 0.25 * gauss(gp, g, sd + 8);
                        }
                        out[c][i] = v;
                    }
                }
                if (p.hum > 0) {
                    const ph = g * p.humFreq * 0.0062832, hv = (p.hum / 100) * (Math.sin(ph) + p.harm * 0.5 * Math.sin(2 * ph + 1) + p.harm * 0.3 * Math.sin(3 * ph + 2)) * (0.8 + 0.2 * Math.sin(g * 0.0021 + sd));
                    for (let k = 0; k < len; k++) { const i = at(ln, k); out[0][i] += hv; out[1][i] += hv; out[2][i] += hv; }
                }
            }
            return { P: out };
        }
    });

    G.push({
        id: "bitcrush", name: "Bitcrush and sample-rate", family: "Audio-born noise",
        hint: "Audio bitcrushing along the scan lines: each line is held at a lower sample rate (stair-steps) and squeezed to fewer bits. Drive pushes it into hard clipping first.",
        params: [
            { id: "bits", name: "Bits", min: 1, max: 8, step: 0.1, def: 4 },
            { id: "hold", name: "Sample hold (px)", min: 1, max: 128, step: 1, def: 4 },
            { id: "jitter", name: "Clock jitter", min: 0, max: 1, step: 0.01, def: 0.1 },
            { id: "drive", name: "Drive", min: 0, max: 1, step: 0.01, def: 0 }
        ],
        options: [
            { id: "axis", name: "Lines run", choices: [["h", "Across (rows)"], ["v", "Down (columns)"]], def: "h" },
            { id: "chan", name: "On", choices: [["rgb", "Each channel"], ["luma", "Lightness only"]], def: "rgb" },
            { id: "filter", name: "Anti-alias", choices: [["none", "None (aliasing)"], ["avg", "Average each step"]], def: "none" }
        ],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, hz = p.axis === "h", out = copy(P);
            const lv = Math.pow(2, p.bits) - 1, hold = Math.max(1, p.hold);
            const q = (v) => { if (p.drive > 0) v = clamp((v - 0.5) * (1 + p.drive * 6) + 0.5, 0, 1); return Math.round(clamp(v, 0, 1) * lv) / lv; };
            const lines = hz ? h : w, len = hz ? w : h, l0 = hz ? y0 : x0, p0 = hz ? x0 : y0, at = (ln, k) => hz ? ln * w + k : k * w + ln;
            for (let ln = 0; ln < lines; ln++) {
                const g = ln + l0;
                // step boundaries in global coordinates so strips agree
                let k = 0;
                while (k < len) {
                    const gp = k + p0, step = Math.max(1, Math.round(hold * (1 + p.jitter * srnd(Math.floor(gp / hold), g, sd))));
                    const start = Math.floor(gp / step) * step - p0, end = Math.min(len, start + step);
                    const a = Math.max(0, start), b = Math.max(a + 1, end);
                    for (let c = 0; c < 3; c++) {
                        let v = 0;
                        if (p.filter === "avg") { for (let t = a; t < b; t++) v += P[c][at(ln, t)]; v /= (b - a); } else v = P[c][at(ln, a)];
                        if (p.chan === "luma") { const i0 = at(ln, a); const Lv = luma(P[0][i0], P[1][i0], P[2][i0]); for (let t = a; t < b; t++) { const i = at(ln, t), Lp = luma(P[0][i], P[1][i], P[2][i]); out[c][i] = P[c][i] + (q(Lv) - Lp); } }
                        else { const qv = q(v); for (let t = a; t < b; t++) out[c][at(ln, t)] = qv; }
                    }
                    k = Math.max(k + 1, b);
                }
            }
            return { P: out };
        }
    });

    // =========================================================== 5. Digital and computational

    let BLUE = null; // 64x64 blue-noise-like threshold tile, made once
    function blueTile() {
        if (BLUE) return BLUE;
        const S = 64, N = S * S;
        let f = new Float32Array(N); for (let i = 0; i < N; i++) f[i] = rnd(i % S, (i / S) | 0, 4242);
        for (let it = 0; it < 4; it++) {
            // high-pass (wrapping) then re-rank to even values
            const b = new Float32Array(N);
            for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) { let s = 0; for (let j = -2; j <= 2; j++) for (let i = -2; i <= 2; i++) { const wgt = Math.exp(-(i * i + j * j) / 2.5); s += f[((y + j + S) % S) * S + ((x + i + S) % S)] * wgt; } b[y * S + x] = s; }
            const idx = Array.from({ length: N }, (_, i) => i).sort((p, q) => (f[p] - b[p] * 0.18) - (f[q] - b[q] * 0.18));
            const g = new Float32Array(N); idx.forEach((k, r) => { g[k] = (r + 0.5) / N; }); f = g;
        }
        BLUE = f; return f;
    }
    const BAYER = (k) => { let m = [[0]]; while (m.length < k) { const s = m.length, nm = []; for (let y = 0; y < 2 * s; y++) { nm.push([]); for (let x = 0; x < 2 * s; x++) { const q = m[y % s][x % s] * 4; nm[y].push(q + [[0, 2], [3, 1]][(y / s) | 0][(x / s) | 0]); } } m = nm; } const n = m.length * m.length; return m.map(r => r.map(v => (v + 0.5) / n)); };
    const BAYERS = { 2: BAYER(2), 4: BAYER(4), 8: BAYER(8) };

    G.push({
        id: "dither", name: "Quantise and dither", family: "Digital and computational",
        hint: "Fewer levels per channel, with the error spread as dither: ordered Bayer patterns, blue noise (even, fine grit), plain random, or error diffusion.",
        params: [
            { id: "levels", name: "Levels per channel", min: 2, max: 64, step: 1, def: 4 },
            { id: "dot", name: "Dot size (px)", min: 1, max: 12, step: 1, def: 1 },
            { id: "amt", name: "Dither strength", min: 0, max: 1.5, step: 0.01, def: 1 }
        ],
        options: [
            { id: "method", name: "Dither", choices: [["none", "None (posterise)"], ["bayer2", "Ordered 2×2"], ["bayer4", "Ordered 4×4"], ["bayer8", "Ordered 8×8"], ["blue", "Blue noise"], ["random", "Random (white)"], ["fs", "Error diffusion (Floyd–Steinberg)"], ["atk", "Error diffusion (Atkinson)"]], def: "blue" },
            { id: "chan", name: "On", choices: [["rgb", "Each channel"], ["luma", "Lightness only (grey levels)"], ["lumacol", "Lightness, keeping colour"]], def: "rgb" }
        ],
        margin: p => (p.method === "fs" || p.method === "atk") ? 24 : p.dot + 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P);
            const lv = Math.max(1, p.levels - 1), dot = Math.max(1, p.dot | 0);
            const thr = (gx, gy, c) => {
                const qx = Math.floor(gx / dot), qy = Math.floor(gy / dot);
                if (p.method === "blue") { const B = blueTile(); return B[(((qy + c * 23) % 64 + 64) % 64) * 64 + (((qx + c * 41) % 64 + 64) % 64)]; }
                if (p.method === "random") return rnd(qx, qy, sd + c);
                const k = p.method === "bayer2" ? 2 : (p.method === "bayer4" ? 4 : 8), M = BAYERS[k];
                return M[((qy % k) + k) % k][((qx % k) + k) % k];
            };
            const chans = p.chan === "rgb" ? [0, 1, 2] : [-1];
            for (const c of chans) {
                const src = c < 0 ? lumaOf(P, n) : P[c];
                const res = new Float32Array(n);
                if (p.method === "fs" || p.method === "atk") {
                    const e = Float32Array.from(src);
                    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                        const i = y * w + x, v = e[i], q = Math.round(clamp(v, 0, 1) * lv) / lv, err = (v - q) * p.amt;
                        res[i] = q;
                        const put = (dx, dy, f) => { const xx = x + dx, yy = y + dy; if (xx >= 0 && xx < w && yy < h) e[yy * w + xx] += err * f; };
                        if (p.method === "fs") { put(1, 0, 7 / 16); put(-1, 1, 3 / 16); put(0, 1, 5 / 16); put(1, 1, 1 / 16); }
                        else { put(1, 0, 1 / 8); put(2, 0, 1 / 8); put(-1, 1, 1 / 8); put(0, 1, 1 / 8); put(1, 1, 1 / 8); put(0, 2, 1 / 8); }
                    }
                } else {
                    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                        const i = y * w + x;
                        // dot size: sample the source at the dot's centre so dots read as solid
                        let v = src[i];
                        if (dot > 1) { const cx = clamp(Math.floor((x + x0) / dot) * dot + (dot >> 1) - x0, 0, w - 1), cy = clamp(Math.floor((y + y0) / dot) * dot + (dot >> 1) - y0, 0, h - 1); v = src[cy * w + cx]; }
                        const t = p.method === "none" ? 0.5 : 0.5 + (thr(x + x0, y + y0, Math.max(0, c)) - 0.5) * p.amt;
                        res[i] = Math.floor(clamp(v, 0, 1) * lv + t) / lv;
                    }
                }
                if (c >= 0) out[c] = res;
                else if (p.chan === "luma") { out[0] = res; out[1] = Float32Array.from(res); out[2] = Float32Array.from(res); }
                else { for (let i = 0; i < n; i++) { const d = res[i] - src[i]; out[0][i] += d; out[1][i] += d; out[2][i] += d; } }
            }
            return { P: out };
        }
    });

    // Block DCT (JPEG-style) generation loss: transform, quantise with IJG tables at a quality, back; repeated.
    const ZQ_Y = [16, 11, 10, 16, 24, 40, 51, 61, 12, 12, 14, 19, 26, 58, 60, 55, 14, 13, 16, 24, 40, 57, 69, 56, 14, 17, 22, 29, 51, 87, 80, 62, 18, 22, 37, 56, 68, 109, 103, 77, 24, 35, 55, 64, 81, 104, 113, 92, 49, 64, 78, 87, 103, 121, 120, 101, 72, 92, 95, 98, 112, 100, 103, 99];
    const ZQ_C = [17, 18, 24, 47, 99, 99, 99, 99, 18, 21, 26, 66, 99, 99, 99, 99, 24, 26, 56, 99, 99, 99, 99, 99, 47, 66, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99];
    const COS = new Float32Array(64); for (let x = 0; x < 8; x++) for (let u = 0; u < 8; u++) COS[x * 8 + u] = Math.cos((2 * x + 1) * u * Math.PI / 16) * (u === 0 ? Math.SQRT1_2 : 1) / 2;
    function dct8(blk, outb) { const t = new Float32Array(64); for (let y = 0; y < 8; y++) for (let u = 0; u < 8; u++) { let s = 0; for (let x = 0; x < 8; x++) s += blk[y * 8 + x] * COS[x * 8 + u]; t[y * 8 + u] = s; } for (let u = 0; u < 8; u++) for (let v = 0; v < 8; v++) { let s = 0; for (let y = 0; y < 8; y++) s += t[y * 8 + u] * COS[y * 8 + v]; outb[v * 8 + u] = s; } }
    function idct8(cf, outb) { const t = new Float32Array(64); for (let v = 0; v < 8; v++) for (let x = 0; x < 8; x++) { let s = 0; for (let u = 0; u < 8; u++) s += cf[v * 8 + u] * COS[x * 8 + u]; t[v * 8 + x] = s; } for (let x = 0; x < 8; x++) for (let y = 0; y < 8; y++) { let s = 0; for (let v = 0; v < 8; v++) s += t[v * 8 + x] * COS[y * 8 + v]; outb[y * 8 + x] = s; } }
    G.push({
        id: "jpeg", name: "Compression (JPEG generation loss)", family: "Digital and computational",
        hint: "Block-transform compression, saved again and again: blocking, mosquito noise round edges, colour bleeding from halved colour resolution. A shift between generations makes the damage pile up.",
        params: [
            { id: "quality", name: "Quality", min: 1, max: 95, step: 1, def: 20 },
            { id: "gens", name: "Generations", min: 1, max: 30, step: 1, def: 3 },
            { id: "shift", name: "Shift per generation (px)", min: 0, max: 7, step: 1, def: 1 },
            { id: "block", name: "Block scale", min: 1, max: 8, step: 1, def: 1, hint: "Bigger than 1 makes the 8 × 8 blocks bigger (an enlarged web picture)." }
        ],
        options: [{ id: "sub", name: "Colour resolution", choices: [["420", "Halved (4:2:0)"], ["444", "Full (4:4:4)"]], def: "420" }],
        margin: p => (16 + p.shift * p.gens) * Math.max(1, p.block) + 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, out = copy(P), bs = Math.max(1, p.block | 0);
            const q = p.quality < 50 ? 5000 / p.quality : 200 - p.quality * 2;
            const QY = ZQ_Y.map(v => clamp(Math.floor((v * q + 50) / 100), 1, 255) / 255), QC = ZQ_C.map(v => clamp(Math.floor((v * q + 50) / 100), 1, 255) / 255);
            // work at 1/bs resolution
            const sw = Math.ceil(w / bs), sh = Math.ceil(h / bs), ox = Math.floor(x0 / bs), oy = Math.floor(y0 / bs), fx = x0 - ox * bs, fy = y0 - oy * bs;
            const Y = new Float32Array(sw * sh), Cb = new Float32Array(sw * sh), Cr = new Float32Array(sw * sh);
            for (let y = 0; y < sh; y++) for (let x = 0; x < sw; x++) {
                const sx = clamp(x * bs - fx + (bs >> 1), 0, w - 1), sy = clamp(y * bs - fy + (bs >> 1), 0, h - 1), i = sy * w + sx;
                const r = out[0][i], g = out[1][i], b = out[2][i];
                Y[y * sw + x] = 0.299 * r + 0.587 * g + 0.114 * b; Cb[y * sw + x] = -0.168736 * r - 0.331264 * g + 0.5 * b; Cr[y * sw + x] = 0.5 * r - 0.418688 * g - 0.081312 * b;
            }
            const blk = new Float32Array(64), cf = new Float32Array(64);
            const codePlane = (pl, pw, ph, gx0, gy0, Q, shift) => {
                const bx0 = Math.floor((gx0 - shift) / 8) * 8 + shift - gx0, by0 = Math.floor((gy0 - shift) / 8) * 8 + shift - gy0;
                for (let by = by0; by < ph; by += 8) for (let bx = bx0; bx < pw; bx += 8) {
                    if (bx < 0 || by < 0 || bx + 8 > pw || by + 8 > ph) continue; // partial blocks sit in the margin
                    for (let j = 0; j < 8; j++) for (let i = 0; i < 8; i++) blk[j * 8 + i] = pl[(by + j) * pw + bx + i] - 0.5;
                    dct8(blk, cf);
                    for (let k = 0; k < 64; k++) cf[k] = Math.round(cf[k] / Q[k]) * Q[k];
                    idct8(cf, blk);
                    for (let j = 0; j < 8; j++) for (let i = 0; i < 8; i++) pl[(by + j) * pw + bx + i] = clamp(blk[j * 8 + i] + 0.5, 0, 1);
                }
            };
            for (let g = 0; g < p.gens; g++) {
                const shift = (g * p.shift) % 8;
                codePlane(Y, sw, sh, ox, oy, QY, shift);
                if (p.sub === "420") {
                    const cw = Math.ceil(sw / 2), ch = Math.ceil(sh / 2), cox = Math.floor(ox / 2), coy = Math.floor(oy / 2), dx = ox - cox * 2, dy = oy - coy * 2;
                    for (const C2 of [Cb, Cr]) {
                        const s = new Float32Array(cw * ch);
                        for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) { let t = 0, k = 0; for (let j = 0; j < 2; j++) for (let i = 0; i < 2; i++) { const xx = x * 2 + i - dx, yy = y * 2 + j - dy; if (xx >= 0 && yy >= 0 && xx < sw && yy < sh) { t += C2[yy * sw + xx]; k++; } } s[y * cw + x] = (k ? t / k : 0) + 0.5; }
                        codePlane(s, cw, ch, cox, coy, QC, shift);
                        for (let y = 0; y < sh; y++) for (let x = 0; x < sw; x++) { const xx = clamp(((x + dx) >> 1), 0, cw - 1), yy = clamp(((y + dy) >> 1), 0, ch - 1); C2[y * sw + x] = s[yy * cw + xx] - 0.5; }
                    }
                } else {
                    for (const C2 of [Cb, Cr]) { for (let i = 0; i < C2.length; i++) C2[i] += 0.5; codePlane(C2, sw, sh, ox, oy, QC, shift); for (let i = 0; i < C2.length; i++) C2[i] -= 0.5; }
                }
            }
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const k = clamp(Math.floor((y + fy) / bs), 0, sh - 1) * sw + clamp(Math.floor((x + fx) / bs), 0, sw - 1), i = y * w + x;
                out[0][i] = Y[k] + 1.402 * Cr[k]; out[1][i] = Y[k] - 0.344136 * Cb[k] - 0.714136 * Cr[k]; out[2][i] = Y[k] + 1.772 * Cb[k];
            }
            return { P: out };
        }
    });

    G.push({
        id: "impulse", name: "Salt, pepper and stuck pixels", family: "Digital and computational",
        hint: "Single-pixel faults: white salt, black pepper, stuck pixels in pure red, green or blue, each in clusters of a chosen size.",
        params: [
            { id: "salt", name: "Salt (per 10,000 px)", min: 0, max: 2000, step: 1, def: 20 },
            { id: "pepper", name: "Pepper (per 10,000 px)", min: 0, max: 2000, step: 1, def: 20 },
            { id: "stuck", name: "Stuck colour pixels (per 10,000 px)", min: 0, max: 500, step: 0.5, def: 0 },
            { id: "size", name: "Size (px)", min: 1, max: 12, step: 1, def: 1 },
            { id: "level", name: "Strength", min: 0, max: 1, step: 0.01, def: 1 }
        ],
        options: [],
        margin: p => p.size + 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, sd = ctx.seed, out = copy(P), s = Math.max(1, p.size | 0);
            const ps = p.salt / 1e4, pp = p.pepper / 1e4, pk = p.stuck / 1e4;
            const COL = [[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [0, 1, 1], [1, 0, 1]];
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const qx = Math.floor((x + x0) / s), qy = Math.floor((y + y0) / s), u = rnd(qx, qy, sd), i = y * w + x;
                let tgt = null;
                if (u < ps) tgt = [1, 1, 1]; else if (u < ps + pp) tgt = [0, 0, 0]; else if (u < ps + pp + pk) tgt = COL[Math.floor(rnd(qx, qy, sd + 1) * (rnd(qx, qy, sd + 2) < 0.8 ? 3 : 6))];
                if (tgt) for (let c = 0; c < 3; c++) out[c][i] = P[c][i] + (tgt[c] - P[c][i]) * p.level;
            }
            return { P: out };
        }
    });

    G.push({
        id: "texture", name: "Noise materials (value, Perlin, cellular)", family: "Digital and computational",
        hint: "Raw procedural noise to blend into the picture: smooth value or Perlin fractal noise, ridged noise, cellular cells or cell edges.",
        params: [
            { id: "amount", name: "Amount (%)", min: 0, max: 100, step: 0.5, def: 15 },
            { id: "scale", name: "Scale (px)", min: 1, max: 2000, step: 1, def: 60 },
            { id: "octaves", name: "Octaves", min: 1, max: 8, step: 1, def: 4 },
            { id: "rough", name: "Roughness", min: 0.2, max: 0.9, step: 0.01, def: 0.5 },
            { id: "contrast", name: "Contrast", min: 0.2, max: 4, step: 0.05, def: 1 },
            { id: "stretch", name: "Stretch", min: 1, max: 20, step: 0.1, def: 1 },
            { id: "angle", name: "Direction (°)", min: 0, max: 180, step: 1, def: 0 }
        ],
        options: [
            { id: "kind", name: "Noise", choices: [["value", "Value (soft fractal)"], ["perlin", "Perlin (gradient fractal)"], ["ridged", "Ridged"], ["cells", "Cellular (cells)"], ["edges", "Cellular (cell edges)"]], def: "perlin" },
            { id: "blend", name: "Blend", choices: [["add", "Add"], ["overlay", "Overlay"], ["multiply", "Multiply (darken)"], ["screen", "Screen (lighten)"]], def: "overlay" },
            { id: "colour", name: "Colour", choices: COLOUR3, def: "mono" }
        ],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P);
            const ca = Math.cos(p.angle * Math.PI / 180), sa = Math.sin(p.angle * Math.PI / 180);
            const make = (k) => {
                const f = new Float32Array(n), s0 = sd + k * 977;
                for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                    const gx = x + x0, gy = y + y0, u = (gx * ca + gy * sa) / p.stretch / p.scale, v = (-gx * sa + gy * ca) / p.scale;
                    let val = 0;
                    if (p.kind === "cells" || p.kind === "edges") { const [f1, f2] = cellular(u, v, s0, 1); val = p.kind === "cells" ? (f1 * 2 - 1) : (1 - Math.min(1, (f2 - f1) * 4)) * 2 - 1; }
                    else {
                        let amp = 1, fr = 1, tot = 0;
                        for (let o = 0; o < p.octaves; o++) {
                            let nv = p.kind === "value" ? valueNoise(u * fr, v * fr, s0 + o) : gradNoise(u * fr, v * fr, s0 + o);
                            if (p.kind === "ridged") nv = 1 - Math.abs(nv) * 1.2;
                            val += amp * nv; tot += amp; amp *= p.rough; fr *= 2;
                        }
                        val /= tot; if (p.kind === "ridged") val = val * 1.6 - 0.6;
                    }
                    f[y * w + x] = Math.tanh(val * p.contrast * 0.8);
                }
                return f;
            };
            const F = colourise(p.colour, make, 0.5), a = p.amount / 100;
            for (let c = 0; c < 3; c++) for (let i = 0; i < n; i++) {
                const base = P[c][i], t = 0.5 + 0.5 * F[c][i]; let r;
                if (p.blend === "add") r = base + (t - 0.5);
                else if (p.blend === "multiply") r = base * t;
                else if (p.blend === "screen") r = 1 - (1 - base) * (1 - t);
                else r = base < 0.5 ? 2 * base * t : 1 - 2 * (1 - base) * (1 - t);
                out[c][i] = base + (r - base) * a;
            }
            return { P: out };
        }
    });

    // =========================================================== 6. Pixel-randomising

    G.push({
        id: "scatter", name: "Scatter, diffuse and frost", family: "Pixel-randomising",
        hint: "Moves the pixels that are already there. Diffuse swaps each pixel with a random neighbour; frost pushes them along a smooth random field like frosted glass; shimmer is a wavering displacement; row and column jitter slide whole lines. With Spill, pixels from inside the target can land outside it.",
        params: [
            { id: "radius", name: "Distance (px)", min: 0.5, max: 200, step: 0.5, def: 4 },
            { id: "prob", name: "Share of pixels moved", min: 0, max: 1, step: 0.01, def: 1 },
            { id: "scale", name: "Field scale (px)", min: 1, max: 400, step: 1, def: 6, hint: "Frost and shimmer: the size of the waves in the glass." },
            { id: "angle", name: "Direction (°)", min: 0, max: 359, step: 1, def: 0 },
            { id: "bias", name: "Directional bias", min: 0, max: 1, step: 0.01, def: 0, hint: "0 scatters every way; 1 only along the direction (a dispersal drift)." },
            { id: "stretch", name: "Stretch", min: 1, max: 20, step: 0.1, def: 1, hint: "Elongates the scatter along the direction." }
        ],
        options: [{ id: "kind", name: "Mode", choices: [["diffuse", "Diffuse (random neighbours)"], ["frost", "Frosted glass (smooth field)"], ["shimmer", "Shimmer (waves)"], ["rows", "Row jitter"], ["cols", "Column jitter"]], def: "diffuse" }],
        margin: p => Math.ceil(p.radius * (1 + p.stretch * 0.5) + 3),
        maskAware: true,
        run(ctx, p) {
            const { w, h, x0, y0, P, mask } = ctx, n = w * h, sd = ctx.seed;
            const out = P.map(a => new Float32Array(a.length)), reach = mask ? new Float32Array(n) : null;
            const ca = Math.cos(p.angle * Math.PI / 180), sa = Math.sin(p.angle * Math.PI / 180), R = p.radius;
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const gx = x + x0, gy = y + y0, i = y * w + x;
                let dx = 0, dy = 0;
                if (rnd(gx, gy, sd + 77) < p.prob) {
                    let a, b;
                    if (p.kind === "diffuse") { a = srnd(gx, gy, sd); b = srnd(gx, gy, sd + 1); }
                    else if (p.kind === "frost") { a = valueNoise(gx / p.scale, gy / p.scale, sd) * 0.6 + 0.4 * srnd(gx, gy, sd + 2); b = valueNoise(gx / p.scale + 31, gy / p.scale, sd + 3) * 0.6 + 0.4 * srnd(gx, gy, sd + 4); }
                    else if (p.kind === "shimmer") { const ph = (gx * ca + gy * sa) / p.scale; a = Math.sin(ph * 6.2832 + valueNoise(gx / (p.scale * 4), gy / (p.scale * 4), sd) * 3) * 0.7; b = valueNoise(gx / p.scale, gy / p.scale, sd + 5) * 0.4; }
                    else if (p.kind === "rows") { a = srnd(0, gy, sd) ; b = 0; }
                    else { a = 0; b = srnd(gx, 0, sd); }
                    // along (a) / across (b) the direction, with stretch and bias
                    if (p.kind === "rows" || p.kind === "cols") { dx = a * R; dy = b * R; }
                    else {
                        let al = a * p.stretch, ac = b * (1 - p.bias);
                        if (p.bias > 0) al = (1 - p.bias) * al + p.bias * Math.abs(al) * 1.2;
                        dx = (al * ca - ac * sa) * R; dy = (al * sa + ac * ca) * R;
                        // dispersal drift pulls pixels backwards along the direction so content travels forwards
                        if (p.bias > 0) { dx = -dx; dy = -dy; }
                    }
                }
                const sx = clamp(Math.round(x + dx), 0, w - 1), sy = clamp(Math.round(y + dy), 0, h - 1), k = sy * w + sx;
                for (let c = 0; c < 4; c++) out[c][i] = P[c][k];
                if (reach) reach[i] = mask[k];
            }
            return { P: out, reach };
        }
    });

    G.push({
        id: "crumble", name: "Crumble and erode", family: "Pixel-randomising",
        hint: "A randomised rank filter: edges are eaten away (or swell) in irregular chunks, like worn type, chipped paint or a fuzzy photocopy edge.",
        params: [
            { id: "radius", name: "Bite size (px)", min: 1, max: 12, step: 1, def: 2 },
            { id: "prob", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "grit", name: "Chunk size (px)", min: 0.5, max: 60, step: 0.5, def: 3, hint: "Small makes fine grit, large makes the edge break in big pieces." },
            { id: "passes", name: "Passes", min: 1, max: 4, step: 1, def: 1 }
        ],
        options: [{ id: "kind", name: "Eat", choices: [["dark", "Dark shapes (black type thins and breaks)"], ["light", "Light shapes (white type thins, ink spreads)"], ["both", "Both, at random"]], def: "dark" }],
        margin: p => p.radius * p.passes + 3,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed;
            let cur = copy(P);
            for (let pass = 0; pass < p.passes; pass++) {
                const mx = cur.slice(0, 3).map(a => slideMax(a, w, h, p.radius, false)), mn = cur.slice(0, 3).map(a => slideMax(a, w, h, p.radius, true));
                const nx = copy(cur);
                for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                    const gx = x + x0, gy = y + y0, i = y * w + x;
                    const f = 0.5 + 0.5 * valueNoise(gx / p.grit, gy / p.grit, sd + pass * 11) * 0.8 + 0.2 * srnd(gx, gy, sd + pass);
                    if (f > 1 - p.prob) {
                        const useMax = p.kind === "dark" ? true : (p.kind === "light" ? false : rnd(Math.floor(gx / p.grit), Math.floor(gy / p.grit), sd + 3) < 0.5);
                        const t = clamp((f - (1 - p.prob)) * 4, 0, 1);
                        for (let c = 0; c < 3; c++) nx[c][i] = cur[c][i] + ((useMax ? mx[c][i] : mn[c][i]) - cur[c][i]) * t;
                    }
                }
                cur = nx;
            }
            return { P: cur };
        }
    });

    G.push({
        id: "dissolve", name: "Dissolve", family: "Pixel-randomising",
        hint: "Pixels drop out at random, singly or in clumps, to paper white, black or transparency. Tone can steer it so light or dark areas go first.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.25 },
            { id: "clump", name: "Clump size (px)", min: 1, max: 40, step: 0.5, def: 1 },
            { id: "tone", name: "Tone steering (− dark first, + light first)", min: -1, max: 1, step: 0.01, def: 0 }
        ],
        options: [{ id: "fill", name: "Drop to", choices: [["white", "White"], ["black", "Black"], ["clear", "Transparent"]], def: "white" }],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P);
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const gx = x + x0, gy = y + y0, i = y * w + x;
                const r = p.clump <= 1 ? rnd(gx, gy, sd) : clamp(0.5 + 0.45 * valueNoise(gx / p.clump, gy / p.clump, sd) + 0.08 * srnd(gx, gy, sd + 1), 0, 1);
                const L = luma(P[0][i], P[1][i], P[2][i]);
                const thr = p.amount * (1 + p.tone * (L - 0.5) * 2);
                if (r < thr) {
                    if (p.fill === "clear") out[3][i] = 0;
                    else { const v = p.fill === "white" ? 1 : 0; out[0][i] = out[1][i] = out[2][i] = v; }
                }
            }
            return { P: out };
        }
    });

    G.push({
        id: "tiles", name: "Tile shuffle", family: "Pixel-randomising",
        hint: "The picture cut into blocks and some blocks replaced: by a nearby block, by the block before (a stutter), or flipped in place.",
        params: [
            { id: "size", name: "Block size (px)", min: 2, max: 400, step: 1, def: 24 },
            { id: "prob", name: "Share of blocks", min: 0, max: 1, step: 0.01, def: 0.2 },
            { id: "dist", name: "Reach (blocks)", min: 1, max: 6, step: 1, def: 2 }
        ],
        options: [
            { id: "kind", name: "Replace with", choices: [["near", "A nearby block"], ["prev", "The block to the left (stutter)"], ["flip", "Itself, flipped or rotated"]], def: "near" },
            { id: "shape", name: "Blocks", choices: [["sq", "Squares"], ["wide", "Wide strips (4:1)"], ["tall", "Tall strips (1:4)"]], def: "sq" }
        ],
        margin: p => Math.ceil(p.size * (p.dist + 1) * (p.shape === "sq" ? 1 : 4)) + 2,
        maskAware: true,
        run(ctx, p) {
            const { w, h, x0, y0, P, mask } = ctx, n = w * h, sd = ctx.seed;
            const bw = Math.max(1, Math.round(p.size * (p.shape === "wide" ? 4 : 1))), bh = Math.max(1, Math.round(p.size * (p.shape === "tall" ? 4 : 1)));
            const out = copy(P), reach = mask ? new Float32Array(n) : null;
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const gx = x + x0, gy = y + y0, bx = Math.floor(gx / bw), by = Math.floor(gy / bh), i = y * w + x;
                if (rnd(bx, by, sd) >= p.prob) { if (reach) reach[i] = mask[i]; continue; }
                const lx = gx - bx * bw, ly = gy - by * bh;
                let sx, sy;
                if (p.kind === "near") { const ox = Math.round(srnd(bx, by, sd + 1) * p.dist), oy = Math.round(srnd(bx, by, sd + 2) * p.dist); sx = (bx + ox) * bw + lx; sy = (by + oy) * bh + ly; }
                else if (p.kind === "prev") { sx = (bx - 1) * bw + lx; sy = gy; }
                else { const m = Math.floor(rnd(bx, by, sd + 3) * 3); if (m === 0) { sx = bx * bw + (bw - 1 - lx); sy = gy; } else if (m === 1) { sx = gx; sy = by * bh + (bh - 1 - ly); } else { sx = bx * bw + (bw - 1 - lx); sy = by * bh + (bh - 1 - ly); } }
                const k = clamp(sy - y0, 0, h - 1) * w + clamp(sx - x0, 0, w - 1);
                for (let c = 0; c < 4; c++) out[c][i] = P[c][k];
                if (reach) reach[i] = mask[k];
            }
            return { P: out, reach };
        }
    });

    const byId = {}; for (const g of G) byId[g.id] = g;
    function defaults(g) { const o = {}; for (const q of g.params) o[q.id] = q.def; for (const q of (g.options || [])) o[q.id] = q.def != null ? q.def : q.choices[0][0]; return o; }
    const FAMILIES = []; for (const g of G) if (FAMILIES.indexOf(g.family) < 0) FAMILIES.push(g.family);
    // later files (nf_gens2.js) add their generators here
    function register(g) { if (byId[g.id]) return; G.push(g); byId[g.id] = g; if (FAMILIES.indexOf(g.family) < 0) FAMILIES.push(g.family); }
    return { LIST: G, byId, defaults, FAMILIES, register, copy, lumaOf };
})();
if (typeof module !== "undefined") module.exports = NF_GENS;
