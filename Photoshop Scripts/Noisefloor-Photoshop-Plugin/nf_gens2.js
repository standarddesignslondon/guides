// Noisefloor — generators, phase 2: weather and atmosphere, wear and tear, mechanical reproduction.
// Same shape as nf_gens.js. Objects (raindrops, flakes, scratches, spots) are placed per cell of a global grid,
// hashed from the cell's coordinates, so every strip and every preview crop sees the same objects.
// ctx also carries docW, docH (document size) and depth (a 0..1 plane from a layer named "depth", or null).

(() => {
    const C = (typeof NF_CORE !== "undefined") ? NF_CORE : require("./nf_core.js");
    const GN = (typeof NF_GENS !== "undefined") ? NF_GENS : require("./nf_gens.js");
    const { rnd, srnd, gauss, poisson, valueNoise, gradNoise, cellular, colouredField, boxBlur, gaussBlur, axisBlur, slideMax, luma, clamp } = C;
    const copy = (P) => P.map(a => Float32Array.from(a));
    const ss = (a, b, v) => { const t = clamp((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
    const lerp = (a, b, t) => a + (b - a) * t;
    // fractal value noise, roughly 0..1 with mean 0.5
    function fbm(x, y, s, oct, rough) { let a = 1, f = 1, t = 0, v = 0; for (let o = 0; o < oct; o++) { v += a * valueNoise(x * f, y * f, s + o * 31); t += a; a *= rough; f *= 2; } return clamp(0.5 + 0.2 * v / t * Math.sqrt(oct > 1 ? 1.6 : 1), 0, 1); }
    // threshold fbm so that about frac of the area is covered (fbm is close to normal, mean 0.485, sd about 0.2)
    function probit(p) { p = clamp(p, 1e-4, 1 - 1e-4); const x = 2 * p - 1, a = 0.147, l = Math.log(1 - x * x), t = 2 / (Math.PI * a) + l / 2; return Math.SQRT2 * Math.sign(x) * Math.sqrt(Math.sqrt(t * t - l / a) - t); }
    const coverT = (frac, sd) => 0.485 + (sd || 0.2) * probit(1 - frac);
    function fbmField(ctx, scale, s, oct, rough) { const { w, h, x0, y0 } = ctx, f = new Float32Array(w * h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) f[y * w + x] = fbm((x + x0) / scale, (y + y0) / scale, s, oct, rough); return f; }
    // distance from the nearest document edge, 0 at the edge, 1 at reach px or more
    const edgeDist = (ctx, gx, gy, reach) => clamp(Math.min(gx, gy, ctx.docW - 1 - gx, ctx.docH - 1 - gy) / Math.max(1, reach), 0, 1);
    // loop over grid cells whose objects can reach the buffer
    function forCells(ctx, cell, reach, fn) {
        const cx0 = Math.floor((ctx.x0 - reach) / cell), cx1 = Math.floor((ctx.x0 + ctx.w + reach) / cell);
        const cy0 = Math.floor((ctx.y0 - reach) / cell), cy1 = Math.floor((ctx.y0 + ctx.h + reach) / cell);
        for (let cy = cy0; cy <= cy1; cy++) for (let cx = cx0; cx <= cx1; cx++) fn(cx, cy);
    }
    // A soft capsule (a disc when a = b) of radius r, from (ax,ay) to (bx,by) in global px. soft 0..1 is the share of
    // the radius given to the fade. taper narrows the ends. Calls put(i, coverage) for each touched pixel.
    function capsule(ctx, ax, ay, bx, by, r, soft, taper, put) {
        const { w, h, x0, y0 } = ctx, pad = r + 1.5;
        const lx = Math.max(0, Math.floor(Math.min(ax, bx) - pad - x0)), hx = Math.min(w - 1, Math.ceil(Math.max(ax, bx) + pad - x0));
        const ly = Math.max(0, Math.floor(Math.min(ay, by) - pad - y0)), hy = Math.min(h - 1, Math.ceil(Math.max(ay, by) + pad - y0));
        if (lx > hx || ly > hy) return;
        const dx = bx - ax, dy = by - ay, L2 = dx * dx + dy * dy, inner = r * (1 - clamp(soft, 0, 1)), fade = Math.max(0.6, r - inner);
        for (let y = ly; y <= hy; y++) for (let x = lx; x <= hx; x++) {
            const px = x + x0 + 0.5 - ax, py = y + y0 + 0.5 - ay;
            let t = L2 > 0 ? clamp((px * dx + py * dy) / L2, 0, 1) : 0;
            const ex = px - t * dx, ey = py - t * dy, d = Math.sqrt(ex * ex + ey * ey);
            let rr = r, ii = inner;
            if (taper > 0 && L2 > 0) { const k = 1 - taper * Math.pow(Math.abs(t * 2 - 1), 2); rr *= k; ii *= k; }
            const cov = d <= ii ? 1 : 1 - ss(0, 1, (d - ii) / Math.max(0.6, rr - ii));
            if (cov > 0.002) put(y * w + x, cov);
        }
    }
    // a bent line: three capsules through two jittered midpoints
    function bentLine(ctx, ax, ay, ang, len, bend, r, soft, taper, s, put) {
        let px = ax, py = ay, a = ang;
        const seg = len / 3;
        for (let k = 0; k < 3; k++) {
            const qx = px + Math.cos(a) * seg, qy = py + Math.sin(a) * seg;
            capsule(ctx, px, py, qx, qy, r * (taper > 0 ? (k === 1 ? 1 : 0.75) : 1), soft, 0, put);
            px = qx; py = qy; a += bend * srnd(s, k, 911);
        }
    }
    const over = (acc) => (i, c) => { acc[i] = 1 - (1 - acc[i]) * (1 - c); };
    const tone3 = (v, warmth) => [clamp(v * (1 + 0.06 * warmth), 0, 1), clamp(v, 0, 1), clamp(v * (1 - 0.12 * warmth), 0, 1)];
    const R = (g) => GN.register(g);
    GN.helpers = { fbm, forCells, capsule, bentLine, over, ss, lerp, coverT, edgeDist, tone3 };

    // =========================================================== Weather and atmosphere
    const WX = "Weather and atmosphere";

    // Fog and haze: Koschmieder's law. Light from the scene falls off as t = exp(-beta * depth) and is replaced by
    // the airlight (the fog's own brightness): I = J t + A (1 - t). Depth comes from the picture's layout.
    R({
        id: "fog", name: "Fog, mist and haze", family: WX,
        hint: "Atmosphere between you and the scene: the further away, the more the picture fades into the fog's own colour. Depth is guessed from the layout (higher up = further), from brightness, from the centre outwards, or read from a greyscale layer named depth (white = far).",
        params: [
            { id: "amount", name: "Density", min: 0, max: 100, step: 0.5, def: 45 },
            { id: "horizon", name: "Horizon / mist top (% down)", min: 0, max: 100, step: 0.5, def: 40 },
            { id: "curve", name: "Depth curve", min: 0.2, max: 4, step: 0.05, def: 1 },
            { id: "patchy", name: "Patchiness", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "patchSize", name: "Patch size (px)", min: 10, max: 3000, step: 1, def: 300 },
            { id: "bright", name: "Fog brightness", min: 0, max: 1, step: 0.01, def: 0.82 },
            { id: "warmth", name: "Warm / cool", min: -1, max: 1, step: 0.01, def: -0.1 },
            { id: "soften", name: "Softening (px)", min: 0, max: 40, step: 0.1, def: 2 }
        ],
        options: [
            { id: "depth", name: "Depth from", choices: [["vertical", "Height (higher = further)"], ["ground", "Low-lying mist (thicker lower down)"], ["light", "Brightness (lighter = further)"], ["radial", "Centre outwards"], ["even", "Even all over"], ["layer", "A layer named depth"]], def: "vertical" },
            { id: "invert", name: "Flip depth", choices: [["no", "No"], ["yes", "Yes"]], def: "no" }
        ],
        margin: p => Math.ceil(p.soften * 3) + 2,
        run(ctx, p) {
            const { w, h, x0, y0, P, docW, docH } = ctx, n = w * h, sd = ctx.seed, out = copy(P);
            const beta = p.amount / 100 * 3.2, hY = p.horizon / 100 * docH, A = tone3(p.bright, p.warmth);
            const cxd = docW / 2, cyd = docH / 2, rmax = Math.hypot(cxd, cyd);
            const T = new Float32Array(n);
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                let d;
                switch (p.depth) {
                    case "ground": d = gy <= hY ? 0 : Math.pow(clamp((gy - hY) / Math.max(1, docH - hY), 0, 1), 1 / p.curve); d = ss(0, 1, d); break;
                    case "light": d = Math.pow(clamp(luma(P[0][i], P[1][i], P[2][i]), 0, 1), p.curve); break;
                    case "radial": d = Math.pow(Math.hypot(gx - cxd, gy - cyd) / rmax, p.curve); break;
                    case "even": d = 1; break;
                    case "layer": d = ctx.depth ? Math.pow(ctx.depth[i], p.curve) : 1; break;
                    default: d = gy < hY ? 1 : Math.pow(clamp((docH - gy) / Math.max(1, docH - hY), 0, 1), p.curve);
                }
                if (p.invert === "yes") d = 1 - d;
                const patch = p.patchy > 0 ? Math.max(0, 1 + p.patchy * 2.2 * (fbm(gx / p.patchSize, gy / p.patchSize, sd, 4, 0.55) - 0.5)) : 1;
                T[i] = Math.exp(-beta * d * patch);
            }
            const Jb = p.soften > 0.3 ? [0, 1, 2].map(c => gaussBlur(P[c], w, h, p.soften)) : null;
            for (let c = 0; c < 3; c++) for (let i = 0; i < n; i++) {
                const t = T[i], J = Jb ? lerp(P[c][i], Jb[c][i], 1 - t) : P[c][i];
                out[c][i] = J * t + A[c] * (1 - t);
            }
            return { P: out };
        }
    });

    // Rain: falling streaks in depth layers. Near drops are longer, wider and softer; far ones short and faint.
    R({
        id: "rain", name: "Rain", family: WX,
        hint: "Falling rain caught by the shutter: thin streaks at an angle, in layers from near to far. Streak tone sets lighter rain against dark backgrounds or darker rain against a bright sky.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 100, step: 0.5, def: 30 },
            { id: "length", name: "Streak length (px)", min: 2, max: 400, step: 1, def: 40 },
            { id: "width", name: "Streak width (px)", min: 0.3, max: 8, step: 0.05, def: 1 },
            { id: "angle", name: "Angle (° from vertical)", min: -60, max: 60, step: 0.5, def: 10 },
            { id: "spread", name: "Angle wander (°)", min: 0, max: 30, step: 0.5, def: 3 },
            { id: "depthMix", name: "Depth range", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "opacity", name: "Strength", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "tone", name: "Streak tone", min: 0, max: 1, step: 0.01, def: 0.85 }
        ],
        options: [],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P), acc = new Float32Array(n);
            const cell = Math.max(24, Math.ceil(p.length * 1.2)), reach = p.length * 2.2 + p.width * 4 + 4;
            const mean = p.amount / 100 * 2.2 * cell * cell / Math.max(60, p.length * 3);
            const put = (i, c) => { acc[i] = 1 - (1 - acc[i]) * (1 - c); };
            forCells(ctx, cell, reach, (cx, cy) => {
                const k = Math.min(400, poisson(mean, rnd(cx, cy, sd)));
                for (let j = 0; j < k; j++) {
                    const s = sd + 13 + j * 7;
                    const z = Math.pow(rnd(cx, cy, s), 1.6) * p.depthMix; // 0 far .. depthMix near
                    const len = p.length * (0.45 + 1.8 * z) * (0.7 + 0.6 * rnd(cx, cy, s + 1));
                    const a = (90 - p.angle + p.spread * srnd(cx, cy, s + 2)) * Math.PI / 180;
                    const ax = (cx + rnd(cx, cy, s + 3)) * cell, ay = (cy + rnd(cx, cy, s + 4)) * cell;
                    const r = p.width * 0.5 * (0.7 + 2.2 * z), op = p.opacity * (0.35 + 0.65 * rnd(cx, cy, s + 5)) * (1 - 0.45 * z);
                    capsule(ctx, ax, ay, ax + Math.cos(a) * len, ay + Math.sin(a) * len, r, 0.6 + 0.4 * z, 0.8, (i, c) => put(i, c * op));
                }
            });
            for (let c = 0; c < 3; c++) for (let i = 0; i < n; i++) out[c][i] = P[c][i] + (p.tone - P[c][i]) * acc[i];
            return { P: out };
        }
    });

    // Drops on glass: each drop is a small lens. It shows the scene behind it upside down and shrunk,
    // with a darker rim where the glass curves away; the scene between drops can be thrown out of focus.
    R({
        id: "drops", name: "Drops on glass", family: WX,
        hint: "Water drops on a window or lens. Each drop flips and shrinks the scene behind it, with a soft dark rim. Running drops stretch downwards. Blur between drops makes the glass the point of focus.",
        params: [
            { id: "amount", name: "Coverage", min: 0, max: 100, step: 0.5, def: 25 },
            { id: "size", name: "Drop size (px)", min: 2, max: 300, step: 0.5, def: 18 },
            { id: "sizeVar", name: "Size variation", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "run", name: "Running (stretch down)", min: 0, max: 4, step: 0.05, def: 0.3 },
            { id: "refract", name: "Refraction", min: 0, max: 1.5, step: 0.01, def: 0.7 },
            { id: "rim", name: "Rim darkness", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "shine", name: "Highlight", min: 0, max: 1, step: 0.01, def: 0.08 },
            { id: "blur", name: "Blur between drops (px)", min: 0, max: 40, step: 0.1, def: 0 }
        ],
        options: [],
        margin: p => Math.ceil(p.size * (2.4 + p.run) + p.blur * 3) + 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed;
            const base = p.blur > 0.3 ? [0, 1, 2].map(c => gaussBlur(P[c], w, h, p.blur)).concat([Float32Array.from(P[3])]) : P;
            const out = copy(base);
            const cell = Math.max(8, Math.ceil(p.size * 2.5)), reach = p.size * (1 + p.run) * 1.2 + 2;
            const mean = p.amount / 100 * cell * cell / (Math.PI * p.size * p.size * 0.55) * 0.9;
            const samp = (c, gx, gy) => P[c][clamp(Math.round(gy - y0), 0, h - 1) * w + clamp(Math.round(gx - x0), 0, w - 1)];
            forCells(ctx, cell, reach, (cx, cy) => {
                const k = Math.min(60, poisson(mean, rnd(cx, cy, sd)));
                for (let j = 0; j < k; j++) {
                    const s = sd + 41 + j * 5;
                    const r = p.size * (1 - p.sizeVar * Math.pow(rnd(cx, cy, s), 0.7)) * 0.9 + 0.5;
                    const st = 1 + p.run * Math.pow(rnd(cx, cy, s + 1), 2) * (r / p.size);
                    const ccx = (cx + rnd(cx, cy, s + 2)) * cell, ccy = (cy + rnd(cx, cy, s + 3)) * cell;
                    const rx = r * (1 + 0.12 * srnd(cx, cy, s + 4)), ry = r * st;
                    const lx = Math.max(0, Math.floor(ccx - rx - 1 - x0)), hx = Math.min(w - 1, Math.ceil(ccx + rx + 1 - x0));
                    const ly = Math.max(0, Math.floor(ccy - r - 1 - y0)), hy = Math.min(h - 1, Math.ceil(ccy + ry + 1 - y0));
                    for (let y = ly; y <= hy; y++) for (let x = lx; x <= hx; x++) {
                        const dx = x + x0 + 0.5 - ccx, dy0 = y + y0 + 0.5 - ccy;
                        const dy = dy0 < 0 ? dy0 / r : dy0 / ry; // round top, stretched tail
                        const q = Math.hypot(dx / rx, dy);
                        if (q >= 1.05) continue;
                        const edge = clamp((1 - q) * r * 1.2 + 0.5, 0, 1), i = y * w + x;
                        const sx = ccx - dx * p.refract * 0.9, sy = ccy - dy * r * p.refract * 0.9;
                        const dark = 1 - p.rim * ss(0.55, 1, q), hl = p.shine * Math.exp(-(Math.pow(dx / rx + 0.35, 2) + Math.pow(dy + 0.4, 2)) / 0.02);
                        for (let c = 0; c < 3; c++) { const v = clamp(samp(c, sx, sy) * dark + hl, 0, 1); out[c][i] = lerp(out[c][i], v, edge); }
                    }
                }
            });
            return { P: out };
        }
    });

    // Snow, ash, dust in the air: soft flakes in depth. Near flakes are big and out of focus.
    R({
        id: "particles", name: "Snow, sleet, ash and airborne dust", family: WX,
        hint: "Things falling or drifting through the air in front of the scene. Depth range spreads them from small sharp far flakes to big soft near ones. Wind turns them into short streaks.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 100, step: 0.5, def: 30 },
            { id: "size", name: "Flake size (px)", min: 0.5, max: 60, step: 0.1, def: 3 },
            { id: "depthMix", name: "Depth range", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "soft", name: "Softness", min: 0, max: 1, step: 0.01, def: 0.7 },
            { id: "wind", name: "Wind streak", min: 0, max: 20, step: 0.1, def: 0 },
            { id: "angle", name: "Wind angle (°)", min: -90, max: 90, step: 1, def: 20 },
            { id: "opacity", name: "Strength", min: 0, max: 1, step: 0.01, def: 0.75 },
            { id: "toneShift", name: "Brightness", min: -0.5, max: 0.5, step: 0.01, def: 0 }
        ],
        options: [{ id: "kind", name: "What", choices: [["snow", "Snow (white)"], ["sleet", "Sleet (grey, streaky)"], ["ash", "Ash (grey)"], ["dark", "Dark specks (soot, insects)"], ["pollen", "Pollen (warm)"]], def: "snow" }],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P), acc = new Float32Array(n);
            const base = { snow: [0.96, 0.97, 0.99], sleet: [0.78, 0.8, 0.83], ash: [0.5, 0.49, 0.48], dark: [0.08, 0.08, 0.08], pollen: [0.93, 0.82, 0.45] }[p.kind];
            const col = base.map(v => clamp(v + p.toneShift, 0, 1));
            const wind = p.kind === "sleet" ? Math.max(p.wind, 3) : p.wind;
            const maxR = p.size * (1 + 4 * p.depthMix), cell = Math.max(12, Math.ceil(maxR * 3 + wind * maxR));
            const reach = maxR * (1 + wind) + 3;
            const mean = p.amount / 100 * cell * cell / 220;
            const a = (90 - p.angle) * Math.PI / 180, put = over(acc);
            forCells(ctx, cell, reach, (cx, cy) => {
                const k = Math.min(500, poisson(mean, rnd(cx, cy, sd)));
                for (let j = 0; j < k; j++) {
                    const s = sd + 71 + j * 6, z = Math.pow(rnd(cx, cy, s), 3) * p.depthMix;
                    const r = p.size * (0.5 + 0.5 * rnd(cx, cy, s + 1)) * (1 + 4 * z);
                    const ax = (cx + rnd(cx, cy, s + 2)) * cell, ay = (cy + rnd(cx, cy, s + 3)) * cell;
                    const L = wind * r * (0.6 + 0.4 * rnd(cx, cy, s + 4)), soft = clamp(p.soft + z * 0.8, 0, 1);
                    const op = p.opacity * (0.55 + 0.45 * rnd(cx, cy, s + 5)) * (1 - 0.5 * z * p.soft);
                    capsule(ctx, ax, ay, ax + Math.cos(a) * L, ay + Math.sin(a) * L, r, soft, L > 0 ? 0.5 : 0, (i, c) => put(i, c * op));
                }
            });
            for (let c = 0; c < 3; c++) for (let i = 0; i < n; i++) out[c][i] = P[c][i] + (col[c] - P[c][i]) * acc[i];
            return { P: out };
        }
    });

    // Condensation and frost on glass: a milky veil of tiny droplets, or feathery ice creeping in from the edges.
    R({
        id: "glass", name: "Condensation and frost", family: WX,
        hint: "A cold window: a fine mist of droplets that turns the scene milky and soft, or frost crystals growing in from the edges. Reach from edges 0 covers the whole picture evenly.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.55 },
            { id: "reach", name: "Reach from edges (% of short side)", min: 0, max: 100, step: 0.5, def: 35 },
            { id: "grain", name: "Droplet / crystal size (px)", min: 1, max: 80, step: 0.1, def: 5 },
            { id: "milk", name: "Milkiness", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "blur", name: "Blur behind (px)", min: 0, max: 40, step: 0.1, def: 4 },
            { id: "patch", name: "Unevenness", min: 0, max: 1, step: 0.01, def: 0.5 }
        ],
        options: [{ id: "kind", name: "What", choices: [["mist", "Condensation (breath, steam)"], ["frost", "Frost crystals"]], def: "mist" }],
        margin: p => Math.ceil(p.blur * 3) + 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P);
            const Pb = p.blur > 0.3 ? [0, 1, 2].map(c => gaussBlur(P[c], w, h, p.blur)) : P;
            const reach = p.reach / 100 * Math.min(ctx.docW, ctx.docH), frost = p.kind === "frost";
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                const nz = fbm(gx / (p.grain * 30), gy / (p.grain * 30), sd, 4, 0.55);
                let cov = p.reach > 0 ? 1 - edgeDist(ctx, gx, gy, reach) : 1;
                cov = clamp(cov * (1 + p.patch * 1.6 * (nz - 0.5)) + (p.amount - 0.5) * 1.2, 0, 1);
                let veil, clearK;
                if (frost) {
                    let fr = 0, amp = 1, f = 1, tt = 0;
                    for (let o = 0; o < 4; o++) { fr += amp * (1 - Math.abs(gradNoise(gx * f / (p.grain * 4), gy * f / (p.grain * 4), sd + 7 + o))); tt += amp; amp *= 0.55; f *= 2.1; }
                    fr = clamp(fr / tt, 0, 1);
                    const grow = ss(0.42, 0.58, cov * 0.85 + (fr - 0.6) * 0.7);
                    veil = grow * (0.45 + 0.55 * Math.pow(fr, 2.5)); clearK = grow;
                } else {
                    const [f1] = cellular(gx / p.grain, gy / p.grain, sd + 3, 0.9);
                    const drop = ss(0.25, 0.55, f1); // 0 inside droplet, 1 between
                    veil = cov * (0.78 + 0.22 * drop); clearK = cov * (0.75 + 0.25 * drop);
                }
                const m = clamp(veil * p.milk, 0, 1);
                for (let c = 0; c < 3; c++) { const b = lerp(P[c][i], Pb[c][i], clamp(clearK, 0, 1)); out[c][i] = lerp(b, 0.9 + 0.04 * (c === 2 ? 1 : 0), m); }
            }
            return { P: out };
        }
    });

    // =========================================================== Wear and tear
    const WR = "Wear and tear";

    // Smudges and smears: the picture dragged along a direction under a thumb or a wet cloth.
    R({
        id: "smudge", name: "Smudges and smears", family: WR,
        hint: "Patches where the surface was dragged: a thumb smudge blurs along the pull, a wet smear drags dark ink out, a dry rub drags the light paper in. Coverage decides how many patches; Size how big.",
        params: [
            { id: "amount", name: "Coverage", min: 0, max: 1, step: 0.01, def: 0.25 },
            { id: "size", name: "Patch size (px)", min: 5, max: 2000, step: 1, def: 120 },
            { id: "length", name: "Pull length (px)", min: 1, max: 300, step: 0.5, def: 25 },
            { id: "angle", name: "Direction (°)", min: -180, max: 180, step: 1, def: 15 },
            { id: "wander", name: "Direction wander", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "strength", name: "Strength", min: 0, max: 1, step: 0.01, def: 0.7 },
            { id: "edge", name: "Edge softness", min: 0.02, max: 0.5, step: 0.01, def: 0.15 }
        ],
        options: [{ id: "kind", name: "Kind", choices: [["thumb", "Thumb smudge (blur along the pull)"], ["wet", "Wet smear (drags dark ink)"], ["dry", "Dry rub (drags light in)"]], def: "thumb" }],
        margin: p => Math.ceil(p.length) + 3,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, sd = ctx.seed, out = copy(P);
            const th = coverT(p.amount, 0.17), steps = Math.max(3, Math.min(24, Math.ceil(p.length / 2)));
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const gx = x + x0, gy = y + y0;
                const v = fbm(gx / p.size, gy / p.size, sd, 3, 0.5) * 0.8 + 0.2 * fbm(gx / p.size * 3, gy / p.size * 3, sd + 5, 2, 0.5);
                const m = ss(th - p.edge * 0.5, th + p.edge * 0.5, v) * p.strength;
                if (m < 0.01) continue;
                const a = (p.angle + p.wander * 180 * (fbm(gx / (p.size * 2), gy / (p.size * 2), sd + 9, 2, 0.5) - 0.5)) * Math.PI / 180;
                const ux = Math.cos(a), uy = Math.sin(a), L = p.length * (0.4 + 0.6 * m / Math.max(0.01, p.strength));
                const i = y * w + x;
                for (let c = 0; c < 3; c++) {
                    let acc = 0, wsum = 0, ext = P[c][i];
                    for (let k = 0; k <= steps; k++) {
                        const t = k / steps, sx = clamp(Math.round(x - ux * L * t), 0, w - 1), sy = clamp(Math.round(y - uy * L * t), 0, h - 1);
                        const val = P[c][sy * w + sx], wt = 1 - 0.7 * t;
                        acc += val * wt; wsum += wt;
                        if (p.kind === "wet") ext = Math.min(ext, lerp(P[c][i], val, 1 - t * 0.8));
                        else if (p.kind === "dry") ext = Math.max(ext, lerp(P[c][i], val, 1 - t * 0.8));
                    }
                    const res = p.kind === "thumb" ? acc / wsum : lerp(acc / wsum, ext, 0.7);
                    out[c][i] = lerp(P[c][i], res, m);
                }
            }
            return { P: out };
        }
    });

    // Scratches and scuffs: soft, faint lines, alone or in clusters, lighter or darker than the surface.
    R({
        id: "scratch", name: "Scratches and scuffs", family: WR,
        hint: "Fine marks in the surface: long faint scratches or clusters of short scuffs. Kept soft by default so they read as wear, not as drawn lines.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 100, step: 0.5, def: 20 },
            { id: "length", name: "Length (px)", min: 3, max: 2000, step: 1, def: 120 },
            { id: "width", name: "Width (px)", min: 0.3, max: 6, step: 0.05, def: 0.9 },
            { id: "soft", name: "Softness", min: 0, max: 1, step: 0.01, def: 0.85 },
            { id: "strength", name: "Strength", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "angle", name: "Main direction (°)", min: -90, max: 90, step: 1, def: 30 },
            { id: "spread", name: "Direction spread (°)", min: 0, max: 180, step: 1, def: 50 },
            { id: "bend", name: "Bend", min: 0, max: 1, step: 0.01, def: 0.15 }
        ],
        options: [
            { id: "kind", name: "Kind", choices: [["long", "Long scratches"], ["scuff", "Scuffed patches (short, clustered)"]], def: "long" },
            { id: "tone", name: "Tone", choices: [["light", "Lighter (paper or base showing)"], ["dark", "Darker (dirt in the groove)"], ["both", "Both"]], def: "light" }
        ],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P), L = new Float32Array(n), D = new Float32Array(n);
            const scuff = p.kind === "scuff", len = scuff ? p.length * 0.25 : p.length;
            const cell = scuff ? Math.max(30, Math.ceil(p.length * 2)) : Math.max(20, Math.ceil(p.length * 0.8));
            const reach = len * 1.3 + p.width * 3 + cell * (scuff ? 0.6 : 0);
            const mean = scuff ? p.amount / 100 * cell * cell / 6000 : p.amount / 100 * cell * cell / (p.length * 20);
            const pl = over(L), pd = over(D);
            forCells(ctx, cell, reach, (cx, cy) => {
                const groups = Math.min(30, poisson(mean, rnd(cx, cy, sd)));
                for (let g = 0; g < groups; g++) {
                    const sg = sd + 91 + g * 17;
                    const gxc = (cx + rnd(cx, cy, sg)) * cell, gyc = (cy + rnd(cx, cy, sg + 1)) * cell;
                    const ga = (p.angle + p.spread * 0.5 * srnd(cx, cy, sg + 2)) * Math.PI / 180;
                    const cnt = scuff ? 6 + Math.floor(rnd(cx, cy, sg + 3) * 24) : 1;
                    for (let j = 0; j < cnt; j++) {
                        const s = sg + 5 + j * 4;
                        const ax = gxc + (scuff ? srnd(cx, cy, s) * cell * 0.25 : 0), ay = gyc + (scuff ? srnd(cx, cy, s + 1) * cell * 0.25 : 0);
                        const a = ga + (scuff ? 0.25 * srnd(cx, cy, s + 2) : 0), l = len * (0.3 + 0.9 * rnd(cx, cy, s + 3));
                        const op = p.strength * (0.4 + 0.6 * rnd(cx, cy, s + 2 + 900));
                        const dark = p.tone === "dark" || (p.tone === "both" && rnd(cx, cy, s + 77) < 0.5);
                        const put = dark ? pd : pl;
                        bentLine(ctx, ax - Math.cos(a) * l / 2, ay - Math.sin(a) * l / 2, a, l, p.bend, p.width * 0.5 * (0.6 + 0.8 * rnd(cx, cy, s + 5)), p.soft, 1, s, (i, c) => put(i, c * op));
                    }
                }
            });
            for (let c = 0; c < 3; c++) for (let i = 0; i < n; i++) { const v = P[c][i]; out[c][i] = v + (0.97 - v) * L[i] - v * 0.85 * D[i]; }
            return { P: out };
        }
    });

    // Creases and folds: lit from one side, a fold is light on one flank and dark on the other; ink cracks along it.
    R({
        id: "fold", name: "Creases, folds and crumples", family: WR,
        hint: "Paper that has been folded, creased or screwed up and flattened again. Folds sit on a grid (rows x columns), creases fall at random, crumples cover the sheet. Wear cracks the ink along the folds.",
        params: [
            { id: "rows", name: "Fold rows", min: 1, max: 8, step: 1, def: 2 },
            { id: "cols", name: "Fold columns", min: 1, max: 8, step: 1, def: 2 },
            { id: "count", name: "Creases", min: 0, max: 40, step: 1, def: 8 },
            { id: "width", name: "Fold width (px)", min: 0.5, max: 60, step: 0.1, def: 6 },
            { id: "strength", name: "Shading", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "wear", name: "Wear along folds", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "scale", name: "Crumple size (px)", min: 10, max: 2000, step: 1, def: 160 },
            { id: "light", name: "Light from (°)", min: -180, max: 180, step: 1, def: -45 }
        ],
        options: [{ id: "kind", name: "Kind", choices: [["folds", "Folded (grid)"], ["creases", "Random creases"], ["crumple", "Crumpled"], ["all", "Folds and creases"]], def: "folds" }],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, x0, y0, P, docW, docH } = ctx, sd = ctx.seed, out = copy(P);
            const la = p.light * Math.PI / 180, lx = Math.cos(la), ly = Math.sin(la), W2 = p.width;
            const lines = []; // { nx, ny, c (offset), t0, t1 along, sign }
            const useFolds = p.kind === "folds" || p.kind === "all", useCreases = p.kind === "creases" || p.kind === "all";
            if (useFolds) {
                for (let k = 1; k < p.cols; k++) lines.push({ nx: 1, ny: 0, c: docW * k / p.cols, a0: -1e9, a1: 1e9, sgn: rnd(k, 1, sd) < 0.5 ? 1 : -1, wd: W2, op: 1 });
                for (let k = 1; k < p.rows; k++) lines.push({ nx: 0, ny: 1, c: docH * k / p.rows, a0: -1e9, a1: 1e9, sgn: rnd(k, 2, sd) < 0.5 ? 1 : -1, wd: W2, op: 1 });
            }
            if (useCreases) for (let k = 0; k < p.count; k++) {
                const a = rnd(k, 3, sd) * Math.PI, nx = Math.cos(a), ny = Math.sin(a), px = rnd(k, 4, sd) * docW, py = rnd(k, 5, sd) * docH;
                const half = (0.15 + 0.5 * rnd(k, 6, sd)) * Math.hypot(docW, docH), along = -px * ny + py * nx;
                lines.push({ nx, ny, c: px * nx + py * ny, a0: along - half, a1: along + half, sgn: rnd(k, 7, sd) < 0.5 ? 1 : -1, wd: W2 * (0.25 + 0.5 * rnd(k, 8, sd)), op: 0.5 + 0.5 * rnd(k, 9, sd) });
            }
            const crumple = p.kind === "crumple";
            const hgt = (x, y) => { const s = p.scale; let v = 0, k = 1, f = 1; for (let o = 0; o < 3; o++) { const u = x * f / s, w2 = y * f / s, c = Math.cos(o * 1.1), sn = Math.sin(o * 1.1); const [a1, a2] = cellular(u * c - w2 * sn, u * sn + w2 * c, sd + 21 + o, 1); v += (a2 - a1) * k * (rnd(o, 5, sd) < 0.5 ? 1 : -1); k *= 0.4; f *= 2.3; } return v * s * 0.12; };
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0 + 0.5, gy = y + y0 + 0.5;
                let shade = 0, crack = 0;
                for (const Ln of lines) {
                    const wob = (valueNoise(gx / 90, gy / 90, sd + 31) * 0.6) * Ln.wd * 0.4;
                    const d = gx * Ln.nx + gy * Ln.ny - Ln.c + wob;
                    if (Math.abs(d) > Ln.wd * 4) continue;
                    const al = -gx * Ln.ny + gy * Ln.nx, fade = ss(Ln.a0, Ln.a0 + 60, al) * (1 - ss(Ln.a1 - 60, Ln.a1, al));
                    if (fade <= 0) continue;
                    const u = d / Ln.wd, prof = -u * Math.exp(-u * u / 2) * 1.65; // derivative of a Gaussian, peak 1
                    shade += prof * (Ln.nx * lx + Ln.ny * ly) * Ln.sgn * fade * Ln.op;
                    if (p.wear > 0) { const cr = Math.exp(-u * u * 10) * ss(0.45, 0.75, fbm(gx / 6, gy / 6, sd + 41, 2, 0.6)); crack = Math.max(crack, cr * fade * Ln.op); }
                }
                if (crumple) {
                    const e = 1.5, gxh = (hgt(gx + e, gy) - hgt(gx - e, gy)) / (2 * e), gyh = (hgt(gx, gy + e) - hgt(gx, gy - e)) / (2 * e);
                    shade += clamp(-(gxh * lx + gyh * ly) * 1.2, -1.5, 1.5);
                    if (p.wear > 0) { const [f1, f2] = cellular(gx / p.scale, gy / p.scale, sd + 21, 1); crack = Math.max(crack, Math.exp(-Math.pow((f2 - f1) * p.scale / Math.max(0.8, W2 * 0.3), 2)) * ss(0.4, 0.7, fbm(gx / 6, gy / 6, sd + 41, 2, 0.6))); }
                }
                const k = shade * p.strength, cw = crack * p.wear;
                for (let c = 0; c < 3; c++) {
                    let v = P[c][i];
                    v = k > 0 ? v + (1 - v) * k * 0.6 : v * (1 + k * 0.8);
                    out[c][i] = lerp(v, 0.95, cw * clamp(1.2 - v, 0, 1));
                }
            }
            return { P: out };
        }
    });

    // Stains and ageing
    R({
        id: "stain", name: "Stains and ageing", family: WR,
        hint: "Time on paper: foxing (rusty spots), tide marks from spilt water, grime gathered towards the edges, yellowing, and fading from sunlight. Edge bias puts more of it near the borders of the sheet.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.4 },
            { id: "size", name: "Size (px)", min: 1, max: 2000, step: 0.5, def: 12 },
            { id: "edge", name: "Edge bias", min: 0, max: 1, step: 0.01, def: 0.4 },
            { id: "strength", name: "Strength", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "warmth", name: "Colour (grey to rust)", min: 0, max: 1, step: 0.01, def: 0.7 },
            { id: "vary", name: "Unevenness", min: 0, max: 1, step: 0.01, def: 0.5 }
        ],
        options: [{ id: "kind", name: "Kind", choices: [["foxing", "Foxing (rust spots)"], ["tide", "Tide marks (water rings)"], ["grime", "Grime and handling"], ["yellow", "Yellowing"], ["fade", "Sun fading"]], def: "foxing" }],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, x0, y0, P, docW, docH } = ctx, n = w * h, sd = ctx.seed, out = copy(P);
            const sc = [lerp(0.55, 0.62, p.warmth), lerp(0.55, 0.42, p.warmth), lerp(0.55, 0.22, p.warmth)]; // stain colour (multiply)
            const er = Math.min(docW, docH) * 0.3;
            const edgeW = (gx, gy) => 1 - p.edge + p.edge * (1 - edgeDist(ctx, gx, gy, er)) * 2;
            if (p.kind === "foxing" || p.kind === "tide") {
                const acc = new Float32Array(n), put = over(acc), tide = p.kind === "tide";
                const cell = Math.ceil(p.size * (tide ? 5 : 10)), reach = p.size * (tide ? 4 : 3) + 4;
                const mean = p.amount * (tide ? 0.9 : 6);
                forCells(ctx, cell, reach, (cx, cy) => {
                    const ccx0 = (cx + 0.5) * cell, ccy0 = (cy + 0.5) * cell;
                    const k = Math.min(60, poisson(mean * clamp(edgeW(clamp(ccx0, 0, docW), clamp(ccy0, 0, docH)), 0, 2), rnd(cx, cy, sd)));
                    for (let j = 0; j < k; j++) {
                        const s = sd + 131 + j * 9, ccx = (cx + rnd(cx, cy, s)) * cell, ccy = (cy + rnd(cx, cy, s + 1)) * cell;
                        const r = p.size * (tide ? 1.5 + 2.5 * rnd(cx, cy, s + 2) : 0.25 + 1.2 * Math.pow(rnd(cx, cy, s + 2), 2));
                        const op = p.strength * (0.4 + 0.6 * rnd(cx, cy, s + 3));
                        const lxb = Math.max(0, Math.floor(ccx - r * 1.6 - x0)), hxb = Math.min(w - 1, Math.ceil(ccx + r * 1.6 - x0));
                        const lyb = Math.max(0, Math.floor(ccy - r * 1.6 - y0)), hyb = Math.min(h - 1, Math.ceil(ccy + r * 1.6 - y0));
                        for (let y = lyb; y <= hyb; y++) for (let x = lxb; x <= hxb; x++) {
                            const gx = x + x0 + 0.5, gy = y + y0 + 0.5;
                            const wob = 1 + p.vary * 0.35 * valueNoise(gx / (r * 0.5), gy / (r * 0.5), s + 5);
                            const q = Math.hypot(gx - ccx, gy - ccy) / (r * wob);
                            let v;
                            if (tide) { const bw = 0.06; v = q < 1 ? 0.12 + Math.exp(-(1 - q) / bw) * 0.88 : Math.exp(-Math.pow((q - 1) / 0.015, 2)); }
                            else { v = Math.exp(-q * q * 3) * 0.85 + 0.35 * Math.exp(-q * q * 0.6) * (0.6 + 0.4 * fbm(gx / 3, gy / 3, s + 6, 2, 0.5)); }
                            if (v > 0.003) put(y * w + x, clamp(v * op, 0, 1));
                        }
                    }
                });
                for (let c = 0; c < 3; c++) for (let i = 0; i < n; i++) out[c][i] = P[c][i] * lerp(1, sc[c], acc[i]);
                return { P: out };
            }
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                const nz = fbm(gx / p.size, gy / p.size, sd, 5, 0.55), k = clamp(p.amount * edgeW(gx, gy) * (1 + p.vary * 2 * (nz - 0.5)), 0, 1.5);
                if (p.kind === "grime") {
                    const g = k * p.strength * (0.4 + 0.6 * fbm(gx / (p.size * 0.15), gy / (p.size * 0.15), sd + 3, 3, 0.6));
                    for (let c = 0; c < 3; c++) out[c][i] = P[c][i] * lerp(1, sc[c] * 0.8, clamp(g, 0, 1));
                } else if (p.kind === "yellow") {
                    const t = clamp(k * p.strength, 0, 1), L = luma(P[0][i], P[1][i], P[2][i]), hiW = 0.4 + 0.6 * L;
                    const yc = [1, lerp(0.97, 0.9, p.warmth), lerp(0.9, 0.68, p.warmth)];
                    for (let c = 0; c < 3; c++) out[c][i] = P[c][i] * lerp(1, yc[c], t * hiW);
                } else { // fade
                    const t = clamp(k * p.strength, 0, 1), L = luma(P[0][i], P[1][i], P[2][i]);
                    for (let c = 0; c < 3; c++) {
                        let v = lerp(P[c][i], L, t * 0.6);           // colour fades
                        v = lerp(v, 0.3 + 0.62 * v, t);             // blacks lift, contrast drops
                        if (c === 2) v = lerp(v, v * 0.92, t * p.warmth); // blues go first
                        out[c][i] = v;
                    }
                }
            }
            return { P: out };
        }
    });

    // Dust and lint, soft by default. Hairs start at 0.
    R({
        id: "dust", name: "Dust and lint", family: WR,
        hint: "Specks of dust on the glass, film or scanner bed. Kept soft and sparse by default; amounts above 0.2 get busy quickly. Hairs and fibres are off unless you add them.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.18 },
            { id: "size", name: "Speck size (px)", min: 0.5, max: 40, step: 0.1, def: 3 },
            { id: "sizeVar", name: "Size variation", min: 0, max: 1, step: 0.01, def: 0.7 },
            { id: "soft", name: "Softness", min: 0, max: 1, step: 0.01, def: 0.8 },
            { id: "bright", name: "Brightness", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "hairs", name: "Hairs and fibres", min: 0, max: 1, step: 0.01, def: 0 },
            { id: "clump", name: "Clumping", min: 0, max: 1, step: 0.01, def: 0.3 }
        ],
        options: [{ id: "tone", name: "Tone", choices: [["dark", "Dark (on a print or slide)"], ["light", "Light (on a negative or scan)"], ["mixed", "Mixed"]], def: "dark" }],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P), D = new Float32Array(n), Lt = new Float32Array(n);
            const maxR = p.size * 2.5, cell = Math.max(64, Math.ceil(maxR * 8)), reach = Math.max(maxR * 2, p.hairs > 0 ? p.size * 40 : 0) + 3;
            const mean = p.amount * cell * cell / 2200;
            const pd = over(D), pl = over(Lt);
            forCells(ctx, cell, reach, (cx, cy) => {
                const dens = 1 + p.clump * 3 * (fbm(cx * 0.7, cy * 0.7, sd + 3, 2, 0.5) - 0.5) * 2;
                const k = Math.min(200, poisson(mean * Math.max(0, dens), rnd(cx, cy, sd)));
                for (let j = 0; j < k; j++) {
                    const s = sd + 171 + j * 8, ax = (cx + rnd(cx, cy, s)) * cell, ay = (cy + rnd(cx, cy, s + 1)) * cell;
                    const r = p.size * 0.5 * (1 - p.sizeVar + p.sizeVar * 2.5 * Math.pow(rnd(cx, cy, s + 2), 3)) + 0.25;
                    const light = p.tone === "light" || (p.tone === "mixed" && rnd(cx, cy, s + 3) < 0.5), put = light ? pl : pd;
                    const op = p.bright * (0.35 + 0.65 * rnd(cx, cy, s + 4));
                    if (p.hairs > 0 && rnd(cx, cy, s + 5) < p.hairs * 0.08) {
                        const a = rnd(cx, cy, s + 6) * Math.PI * 2, len = p.size * (8 + 30 * rnd(cx, cy, s + 7));
                        bentLine(ctx, ax, ay, a, len, 0.9, Math.max(0.35, r * 0.25), Math.min(1, p.soft + 0.1), 1, s, (i, c) => put(i, c * op * 0.7));
                    } else {
                        // a speck is two or three overlapping blobs, so it isn't a perfect disc
                        const parts = 1 + Math.floor(rnd(cx, cy, s + 6) * 3);
                        for (let q = 0; q < parts; q++) {
                            const ox = q ? srnd(cx, cy, s + 10 + q) * r * 0.9 : 0, oy = q ? srnd(cx, cy, s + 20 + q) * r * 0.9 : 0;
                            capsule(ctx, ax + ox, ay + oy, ax + ox, ay + oy, r * (q ? 0.6 : 1), p.soft, 0, (i, c) => put(i, c * op));
                        }
                    }
                }
            });
            for (let c = 0; c < 3; c++) for (let i = 0; i < n; i++) { const v = P[c][i]; out[c][i] = v * (1 - 0.9 * D[i]) + (0.97 - v) * Lt[i] * 0.9 * (1 - D[i]); }
            return { P: out };
        }
    });

    // Rubbed and worn: ink lifted back to the paper in patches, more on the edges and on dark (inked) areas.
    R({
        id: "worn", name: "Rubbed and worn", family: WR,
        hint: "Ink and paint rubbed away in patches, showing the paper underneath. Edge bias wears the borders most; Ink only leaves light areas alone, like a worn print or a rubbed sign.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.25 },
            { id: "scale", name: "Patch size (px)", min: 2, max: 2000, step: 0.5, def: 60 },
            { id: "sharp", name: "Patch edge sharpness", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "edge", name: "Edge bias", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "scuff", name: "Abrasion speckle", min: 0, max: 1, step: 0.01, def: 0.4 },
            { id: "paper", name: "Paper brightness", min: 0, max: 1, step: 0.01, def: 0.93 },
            { id: "warmth", name: "Paper warmth", min: -1, max: 1, step: 0.01, def: 0.3 }
        ],
        options: [{ id: "inkOnly", name: "Wear", choices: [["ink", "Ink only (dark areas)"], ["all", "Everything"]], def: "ink" }],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, x0, y0, P, docW, docH } = ctx, sd = ctx.seed, out = copy(P), paper = tone3(p.paper, p.warmth);
            const er = Math.min(docW, docH) * 0.25, soft = lerp(0.2, 0.01, p.sharp), th = coverT(p.amount * 0.6, 0.19);
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                const v = fbm(gx / p.scale, gy / p.scale, sd, 5, 0.6) + p.edge * 0.14 * Math.pow(1 - edgeDist(ctx, gx, gy, er), 2);
                let m = ss(th - soft / 2, th + soft / 2, v);
                if (p.scuff > 0) { const fine = rnd(gx, gy, sd + 3); m = clamp(m + p.scuff * ss(th - 0.18, th, v) * (fine < 0.35 ? 0.8 : 0), 0, 1); }
                if (m <= 0) continue;
                const L = luma(P[0][i], P[1][i], P[2][i]), ink = p.inkOnly === "ink" ? clamp((p.paper - L) / Math.max(0.05, p.paper), 0, 1) : 1;
                const k = m * Math.sqrt(ink);
                for (let c = 0; c < 3; c++) out[c][i] = lerp(P[c][i], paper[c], k);
            }
            return { P: out };
        }
    });

    // =========================================================== Mechanical reproduction
    const MR = "Mechanical reproduction";

    // Photocopier generations: each pass blurs, hardens contrast, drops toner specks and drum streaks.
    R({
        id: "copier", name: "Photocopier", family: MR,
        hint: "A copy of a copy of a copy. Each generation softens, then hardens the contrast, fills in fine detail, adds toner specks in the white and streaks from a dirty drum. Solid blacks break up when the toner runs low.",
        params: [
            { id: "gens", name: "Generations", min: 1, max: 12, step: 1, def: 3 },
            { id: "contrast", name: "Contrast", min: 0, max: 1, step: 0.01, def: 0.55 },
            { id: "threshold", name: "Darkness (threshold)", min: 0.2, max: 0.8, step: 0.01, def: 0.5 },
            { id: "blur", name: "Softening per pass (px)", min: 0, max: 4, step: 0.05, def: 0.6 },
            { id: "specks", name: "Toner specks", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "streaks", name: "Drum streaks", min: 0, max: 1, step: 0.01, def: 0.25 },
            { id: "fill", name: "Patchy blacks", min: 0, max: 1, step: 0.01, def: 0.2 },
            { id: "border", name: "Edge shadow", min: 0, max: 1, step: 0.01, def: 0.2 }
        ],
        options: [{ id: "colour", name: "Copier", choices: [["mono", "Black toner"], ["colour", "Colour copier"]], def: "mono" }],
        margin: p => Math.ceil(p.blur * 3.5 * Math.sqrt(p.gens)) + 4,
        run(ctx, p) {
            const { w, h, x0, y0, P, docW, docH } = ctx, n = w * h, sd = ctx.seed, out = copy(P);
            const mono = p.colour === "mono";
            let ch = mono ? [GN.lumaOf(P, n)] : [0, 1, 2].map(c => Float32Array.from(P[c]));
            const gain = 1 + p.contrast * 5, th = p.threshold, er = Math.min(docW, docH) * 0.04;
            for (let g = 0; g < p.gens; g++) {
                const sg = sd + g * 101;
                ch = ch.map(a => p.blur > 0.3 ? gaussBlur(a, w, h, p.blur) : a);
                for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                    const i = y * w + x, gx = x + x0, gy = y + y0;
                    const streak = rnd(gx, 0, sg + 1) < p.streaks * 0.01 ? 0.12 + 0.3 * rnd(gx, 0, sg + 2) * fbm(gx, gy / 300, sg + 3, 2, 0.5) : 0;
                    const speck = rnd(gx >> 1, gy >> 1, sg + 4) < p.specks * 0.004 ? 0.6 : 0;
                    const fillN = fbm(gx / 2.5, gy / 2.5, sg + 5, 2, 0.6) * ss(0.4, 0.65, fbm(gx / 70, gy / 70, sd + 6, 3, 0.5));
                    const bd = p.border > 0 ? (1 - edgeDist(ctx, gx, gy, er)) * p.border : 0;
                    for (const a of ch) {
                        let v = 1 / (1 + Math.exp(-(a[i] - th) * gain * 2));
                        v = (v - 1 / (1 + Math.exp(th * gain * 2))) / (1 / (1 + Math.exp(-(1 - th) * gain * 2)) - 1 / (1 + Math.exp(th * gain * 2)));
                        if (v < 0.3) v += (0.3 - v) * p.fill * 1.6 * ss(0.5, 0.8, fillN);
                        v = v * (1 - streak) * (1 - speck) * (1 - bd);
                        a[i] = clamp(v, 0, 1);
                    }
                }
            }
            for (let c = 0; c < 3; c++) out[c].set(mono ? ch[0] : ch[c]);
            return { P: out };
        }
    });

    // Duplicators: stencil (mimeograph), spirit (ditto) and carbon copies. The picture becomes ink on paper.
    R({
        id: "duplicator", name: "Stencil, spirit and carbon duplicators", family: MR,
        hint: "Office copying before photocopiers. Mimeograph: black ink pushed through a stencil, fuzzy and patchy. Spirit duplicator (ditto): soft purple that fades across the sheet. Carbon copy: blue-black, fuzzy and faint. The picture is turned into ink on paper; use Stage mix to keep some of the original.",
        params: [
            { id: "threshold", name: "Ink threshold", min: 0.1, max: 0.9, step: 0.01, def: 0.55 },
            { id: "contrast", name: "Ink contrast", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "starve", name: "Ink starvation", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "bleed", name: "Bleed (px)", min: 0, max: 6, step: 0.05, def: 0.8 },
            { id: "fade", name: "Fade across the sheet", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "ghost", name: "Ghost impression", min: 0, max: 1, step: 0.01, def: 0.15 },
            { id: "ghostShift", name: "Ghost offset (px)", min: 0, max: 40, step: 0.5, def: 3 },
            { id: "grainSize", name: "Paper fibre size (px)", min: 0.5, max: 10, step: 0.1, def: 1.5 }
        ],
        options: [
            { id: "kind", name: "Machine", choices: [["mimeo", "Mimeograph (stencil)"], ["ditto", "Spirit duplicator (ditto)"], ["carbon", "Carbon copy"]], def: "mimeo" },
            { id: "inkColour", name: "Ink", choices: [["kind", "The machine's own"], ["black", "Black"], ["keep", "The picture's colours"]], def: "kind" }
        ],
        margin: p => Math.ceil(p.bleed * 3 + p.ghostShift) + 3,
        run(ctx, p) {
            const { w, h, x0, y0, P, docW } = ctx, n = w * h, sd = ctx.seed, out = copy(P);
            const L = GN.lumaOf(P, n), g = 1 + p.contrast * 8;
            let D = new Float32Array(n);
            for (let i = 0; i < n; i++) D[i] = 1 / (1 + Math.exp(-((1 - L[i]) - (1 - p.threshold)) * g * 2));
            if (p.bleed > 0.3) D = gaussBlur(D, w, h, p.bleed);
            const fib = colouredField(w, h, x0, y0, { size: p.grainSize, beta: 0.5, seed: sd + 3, angle: 30, stretch: 2, maxScale: 8 });
            const ink = { mimeo: [0.1, 0.1, 0.12], ditto: [0.42, 0.22, 0.62], carbon: [0.14, 0.18, 0.42] }[p.kind];
            const paper = { mimeo: [0.94, 0.93, 0.88], ditto: [0.95, 0.94, 0.9], carbon: [0.93, 0.93, 0.92] }[p.kind];
            const gs = Math.round(p.ghostShift);
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                let d = D[i];
                const st = fbm(gx / 80, gy / 80, sd + 5, 4, 0.55);
                d *= 1 - p.starve * ss(0.35, 0.75, st) * (p.kind === "mimeo" ? 1 : 0.6);
                d *= 1 + 0.12 * fib[i] * (p.kind === "ditto" ? 0.5 : 1);
                if (p.kind === "ditto" || p.kind === "carbon") d *= 1 - p.fade * (gx / Math.max(1, docW)) * 0.85;
                else d *= 1 - p.fade * 0.3 * ss(0.3, 0.7, st);
                if (p.ghost > 0 && gs > 0) { const xs = clamp(x - gs, 0, w - 1), ys = clamp(y - Math.round(gs * 0.4), 0, h - 1); d = Math.max(d, D[ys * w + xs] * p.ghost * 0.6); }
                d = clamp(d, 0, 1);
                for (let c = 0; c < 3; c++) {
                    const ic = p.inkColour === "black" ? 0.08 : (p.inkColour === "keep" ? P[c][i] : ink[c]);
                    out[c][i] = paper[c] * (1 - d) + ic * d;
                }
            }
            return { P: out };
        }
    });

    // Ribbon, stamp and roller: ink laid down unevenly by a fabric ribbon, a rubber stamp or a starved roller.
    R({
        id: "inkpress", name: "Typewriter ribbon, rubber stamp and roller", family: MR,
        hint: "Ink that didn't go down evenly. Ribbon: the fabric weave shows in the letters. Stamp: pressure falls off to one side, with voids and dark squashed edges. Roller: streaky, salty starved ink like letterpress or lino. Works on the dark (inked) parts of the picture.",
        params: [
            { id: "amount", name: "Strength", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "texture", name: "Texture size (px)", min: 0.5, max: 40, step: 0.1, def: 2.5 },
            { id: "starve", name: "Starved areas", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "voids", name: "Voids and salt", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "squash", name: "Squashed edges", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "angle", name: "Direction (°)", min: -90, max: 90, step: 1, def: 0 },
            { id: "paper", name: "Paper brightness", min: 0, max: 1, step: 0.01, def: 0.94 }
        ],
        options: [{ id: "kind", name: "Kind", choices: [["ribbon", "Typewriter ribbon"], ["stamp", "Rubber stamp"], ["roller", "Roller (letterpress, lino)"]], def: "ribbon" }],
        margin: p => Math.ceil(p.texture * 4) + 4,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P);
            const L = GN.lumaOf(P, n), I = new Float32Array(n);
            for (let i = 0; i < n; i++) I[i] = clamp((p.paper - L[i]) / Math.max(0.1, p.paper - 0.05), 0, 1);
            const Ib = gaussBlur(I, w, h, Math.max(1, p.texture));
            const a = p.angle * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a);
            const streak = p.kind === "roller" ? colouredField(w, h, x0, y0, { size: p.texture, beta: 1.2, seed: sd + 2, angle: p.angle, stretch: 30, maxScale: 256 }) : null;
            const sdx = Math.cos(rnd(1, 1, sd) * 6.283), sdy = Math.sin(rnd(1, 1, sd) * 6.283);
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x; if (I[i] < 0.01) continue;
                const gx = x + x0, gy = y + y0, u = (gx * ca + gy * sa) / p.texture, v = (-gx * sa + gy * ca) / p.texture;
                let cov = 1;
                const st = fbm(gx / (p.texture * 25), gy / (p.texture * 25), sd + 4, 4, 0.55);
                if (p.kind === "ribbon") {
                    const wv = 0.5 + 0.5 * Math.cos((u + v) * Math.PI) * Math.cos((u - v) * Math.PI);
                    cov = 1 - 0.55 * wv - 0.25 * rnd(gx, gy, sd + 5) * p.voids;
                    cov -= p.starve * 0.6 * ss(0.4, 0.8, st);
                } else if (p.kind === "stamp") {
                    const grad = ((gx * sdx + gy * sdy) / (p.texture * 200)) % 1, press = 0.5 + 0.5 * Math.sin(grad * 6.283);
                    cov = 1 - p.starve * 0.7 * press - p.voids * ss(0.55, 0.7, fbm(gx / (p.texture * 3), gy / (p.texture * 3), sd + 6, 3, 0.6));
                } else {
                    cov = 1 - p.starve * 0.6 * ss(0.3, 0.9, st) - 0.35 * p.starve * clamp(streak[i] * 0.5, -1, 1) - p.voids * (rnd(gx, gy, sd + 7) < 0.25 * p.voids ? 0.9 : 0);
                }
                cov = clamp(cov, 0, 1);
                const rim = p.squash * clamp((I[i] - Ib[i]) * 3, 0, 1);
                const lift = I[i] * (1 - cov) * p.amount;
                for (let c = 0; c < 3; c++) { let val = lerp(P[c][i], p.paper, lift); out[c][i] = val * (1 - rim * 0.7); }
            }
            return { P: out };
        }
    });

    // Paper tooth and fibres: the surface the picture sits on.
    R({
        id: "paper", name: "Paper tooth and fibres", family: MR,
        hint: "The paper itself: the bumpy tooth lit from one side, loose fibres, the ribbed lines of laid paper, and ink that only catches the tops of the tooth (dry brush). Paper tint warms the whites.",
        params: [
            { id: "tooth", name: "Tooth size (px)", min: 0.5, max: 40, step: 0.1, def: 2 },
            { id: "depth", name: "Tooth relief", min: 0, max: 1, step: 0.01, def: 0.15 },
            { id: "fibres", name: "Fibres", min: 0, max: 1, step: 0.01, def: 0.25 },
            { id: "laid", name: "Laid lines", min: 0, max: 1, step: 0.01, def: 0 },
            { id: "spacing", name: "Laid line spacing (px)", min: 2, max: 60, step: 0.5, def: 8 },
            { id: "inkBreak", name: "Dry-brush ink break", min: 0, max: 1, step: 0.01, def: 0.2 },
            { id: "tint", name: "Paper tint", min: 0, max: 1, step: 0.01, def: 0.2 },
            { id: "light", name: "Light from (°)", min: -180, max: 180, step: 1, def: -45 }
        ],
        options: [],
        margin: p => 3,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P);
            const la = p.light * Math.PI / 180, lx = Math.cos(la), ly = Math.sin(la);
            const H = (gx, gy) => {
                let v = fbm(gx / p.tooth, gy / p.tooth, sd, 3, 0.5);
                if (p.laid > 0) { v += p.laid * 0.25 * Math.pow(0.5 + 0.5 * Math.cos(gy / p.spacing * 6.283), 3); v += p.laid * 0.2 * Math.exp(-Math.pow(((gx % (p.spacing * 25)) + p.spacing * 25) % (p.spacing * 25) - p.spacing * 12.5, 2) / (p.spacing * p.spacing * 0.3)); }
                return v;
            };
            const F = new Float32Array(n);
            if (p.fibres > 0) {
                const put = over(F), cell = Math.max(16, Math.ceil(p.tooth * 30)), reach = p.tooth * 30;
                forCells(ctx, cell, reach, (cx, cy) => {
                    const k = Math.min(80, poisson(p.fibres * 6, rnd(cx, cy, sd + 11)));
                    for (let j = 0; j < k; j++) {
                        const s = sd + 211 + j * 6, ax = (cx + rnd(cx, cy, s)) * cell, ay = (cy + rnd(cx, cy, s + 1)) * cell;
                        bentLine(ctx, ax, ay, rnd(cx, cy, s + 2) * 6.283, p.tooth * (4 + 10 * rnd(cx, cy, s + 3)), 0.7, Math.max(0.35, p.tooth * 0.15), 0.9, 1, s, (i, c) => put(i, c * (0.3 + 0.5 * rnd(cx, cy, s + 4))));
                    }
                });
            }
            const tint = [1, 1 - 0.03 * p.tint, 1 - 0.1 * p.tint];
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                const hc = H(gx, gy), dx = H(gx + 1, gy) - H(gx - 1, gy), dy = H(gx, gy + 1) - H(gx, gy - 1);
                const sh = clamp(-(dx * lx + dy * ly) * 2.5, -1, 1) * p.depth * 0.5;
                const L = luma(P[0][i], P[1][i], P[2][i]);
                const brk = p.inkBreak * clamp(1 - L * 1.2, 0, 1) * ss(0.35, 0.65, 1 - hc);
                const fb = F[i] * (rnd(gx >> 3, gy >> 3, sd + 9) < 0.5 ? 0.25 : -0.25);
                for (let c = 0; c < 3; c++) {
                    let v = P[c][i] * tint[c];
                    v = lerp(v, 0.95 * tint[c], brk);
                    v = v + sh * (sh > 0 ? (1 - v) : v) + fb * (fb > 0 ? (1 - v) : v);
                    out[c][i] = v;
                }
            }
            return { P: out };
        }
    });

    // Scanner faults: what a flatbed or a film scanner does when it isn't clean or steady.
    R({
        id: "scanner", name: "Scanner faults", family: MR,
        hint: "A dirty or tired scanner: lines from dust on the sensor running the full length of the scan, the lamp falling off to one side, red, green and blue not quite lining up, banding from the stepper motor, and stretched bands where the original moved.",
        params: [
            { id: "lines", name: "Sensor lines", min: 0, max: 1, step: 0.01, def: 0.25 },
            { id: "lineStr", name: "Line strength", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "falloff", name: "Lamp falloff", min: 0, max: 1, step: 0.01, def: 0.15 },
            { id: "misreg", name: "Colour misregistration (px)", min: 0, max: 20, step: 0.1, def: 1 },
            { id: "banding", name: "Stepper banding", min: 0, max: 1, step: 0.01, def: 0.15 },
            { id: "period", name: "Band spacing (px)", min: 2, max: 400, step: 0.5, def: 24 },
            { id: "stretch", name: "Moved original (stretched bands)", min: 0, max: 1, step: 0.01, def: 0 }
        ],
        options: [{ id: "dir", name: "Scan moves", choices: [["down", "Down the page (lines vertical)"], ["across", "Across the page (lines horizontal)"]], def: "down" }],
        margin: p => Math.ceil(p.misreg) + 2 + (p.stretch > 0 ? 42 : 0),
        run(ctx, p) {
            const { w, h, x0, y0, P, docW, docH } = ctx, sd = ctx.seed, out = copy(P);
            const down = p.dir === "down", crossLen = down ? docW : docH;
            const sampl = (c, x, y) => P[c][clamp(y, 0, h - 1) * w + clamp(x, 0, w - 1)];
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                const across = down ? gx : gy, along = down ? gy : gx;
                // stretched band: rows inside a band repeat its first row
                let sx = x, sy = y;
                if (p.stretch > 0) {
                    const bandLen = 40, b = Math.floor(along / bandLen);
                    if (rnd(b, 3, sd) < p.stretch * 0.25) { const st = b * bandLen; if (down) sy = st - y0; else sx = st - x0; }
                }
                const mis = p.misreg * (0.6 + 0.4 * valueNoise(along / 200, 0.5, sd + 4));
                const mr = Math.round(mis), mb = -Math.round(mis * 0.7);
                const rv = down ? sampl(0, sx, sy + mr) : sampl(0, sx + mr, sy);
                const gv = sampl(1, sx, sy);
                const bv = down ? sampl(2, sx, sy + mb) : sampl(2, sx + mb, sy);
                let col = [rv, gv, bv];
                const fall = 1 - p.falloff * Math.pow(across / Math.max(1, crossLen), 2) * 0.6;
                const band = 1 + p.banding * 0.06 * Math.sin(along / p.period * 6.283) * (0.5 + 0.5 * valueNoise(along / (p.period * 7), 1.5, sd + 5));
                let line = 0, lc = 0;
                if (rnd(across, 7, sd) < p.lines * 0.02) { line = p.lineStr * (0.3 + 0.7 * rnd(across, 8, sd)); lc = Math.floor(rnd(across, 9, sd) * 4); }
                for (let c = 0; c < 3; c++) {
                    let v = col[c] * fall * band;
                    if (line > 0) { const tint = lc === 3 || lc === c ? 1 : 0.35; v = rnd(across, 10, sd) < 0.6 ? v + (1 - v) * line * tint : v * (1 - line * tint); }
                    out[c][i] = v;
                }
                if (p.stretch > 0) out[3][i] = sampl(3, sx, sy);
            }
            return { P: out };
        }
    });
})();
