// Noisefloor: generators, 1.2. Weather as grit: not pictures of weather, but what weather does to the picture
// you are looking at through it. Mist lifts and softens unevenly, rain flecks it with small dragged lights,
// snow eats it away to white, wind and sand abrade it, heat makes it shimmer, frost bites into it.
// Uses the helpers nf_gens2.js shares on NF_GENS.helpers. Same rules: randomness keyed to document coordinates.

(() => {
    const C = (typeof NF_CORE !== "undefined") ? NF_CORE : require("./nf_core.js");
    const GN = (typeof NF_GENS !== "undefined") ? NF_GENS : require("./nf_gens.js");
    if (!GN.helpers) require("./nf_gens2.js");
    const { rnd, srnd, gauss, poisson, valueNoise, gradNoise, gaussBlur, luma, clamp } = C;
    const { fbm, forCells, capsule, over, ss, lerp, edgeDist, tone3 } = GN.helpers;
    const copy = (P) => P.map(a => Float32Array.from(a));
    const FAM = "Weather as grit";
    const R = (g) => GN.register(g);

    // How crowded the weather is here: a lognormal clump field with mean 1, so Clumping moves flecks around
    // without changing how many there are overall.
    function clumpAt(gx, gy, sd, clump, size) {
        if (clump <= 0) return 1;
        const z = (fbm(gx / size, gy / size, sd, 3, 0.5) - 0.485) / 0.2, k = clump * 1.1;
        return Math.min(6, Math.exp(k * z - k * k / 2));
    }
    // Scatter flecks per grid cell, thinned by the clump field. fn(ax, ay, s) draws one.
    function flecks(ctx, sd, cell, meanPerCell, reach, clump, clumpSize, fn) {
        forCells(ctx, cell, reach, (cx, cy) => {
            const k = Math.min(6000, poisson(meanPerCell * 6, rnd(cx, cy, sd)));
            for (let j = 0; j < k; j++) {
                const s = sd + 1000 + j * 5, ax = (cx + rnd(cx, cy, s)) * cell, ay = (cy + rnd(cx, cy, s + 1)) * cell;
                if (rnd(cx, cy, s + 2) * 6 >= clumpAt(ax, ay, sd + 7, clump, clumpSize)) continue;
                fn(ax, ay, s, cx, cy);
            }
        });
    }
    // The picture dragged back along (ux, uy) over len px, averaged with a falling weight
    function dragged(P, w, h, x, y, ux, uy, len, c) {
        const steps = Math.max(2, Math.min(24, Math.ceil(len / 1.5)));
        let a = 0, ws = 0;
        for (let k = 0; k <= steps; k++) {
            const t = k / steps, sx = clamp(Math.round(x - ux * len * t), 0, w - 1), sy = clamp(Math.round(y - uy * len * t), 0, h - 1), wt = 1 - 0.75 * t;
            a += P[c][sy * w + sx] * wt; ws += wt;
        }
        return a / ws;
    }

    GN.helpers.clumpAt = clumpAt; GN.helpers.flecks = flecks; GN.helpers.dragged = dragged;

    // ---------------------------------------------------------------- mist
    R({
        id: "wx_mist", name: "Mist and fog grit", family: FAM,
        hint: "Looking through damp air: the picture lifts towards the mist's tone and softens, but unevenly, in drifting patches and with a fine grain of droplets, never as a smooth wash.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.45 },
            { id: "tone", name: "Mist brightness", min: 0, max: 1, step: 0.01, def: 0.86 },
            { id: "blur", name: "Softening (px)", min: 0, max: 40, step: 0.1, def: 3 },
            { id: "patchSize", name: "Patch size (px)", min: 5, max: 3000, step: 1, def: 250 },
            { id: "uneven", name: "Unevenness", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "grain", name: "Droplet grain", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "grainSize", name: "Grain size (px)", min: 0.5, max: 20, step: 0.1, def: 1.5 },
            { id: "warmth", name: "Warm / cool", min: -1, max: 1, step: 0.01, def: -0.1 }
        ],
        options: [],
        margin: p => Math.ceil(p.blur * 3) + 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P), A = tone3(p.tone, p.warmth);
            const Pb = p.blur > 0.3 ? [0, 1, 2].map(c => gaussBlur(P[c], w, h, p.blur)) : P;
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                const z = (fbm(gx / p.patchSize, gy / p.patchSize, sd, 5, 0.55) - 0.485) / 0.2;
                const g = p.grainSize <= 1 ? gauss(gx, gy, sd + 3) * 0.6 : valueNoise(gx / p.grainSize, gy / p.grainSize, sd + 3) * 0.6;
                const v = clamp(p.amount * clamp(1 + p.uneven * 0.55 * z, 0, 2.2) * (1 + p.grain * 0.7 * g), 0, 1);
                const soft = clamp(v * 1.6, 0, 1);
                for (let c = 0; c < 3; c++) out[c][i] = lerp(lerp(P[c][i], Pb[c][i], soft), A[c], v * 0.85);
            }
            return { P: out };
        }
    });

    // ---------------------------------------------------------------- rain
    R({
        id: "wx_rain", name: "Rain grit", family: FAM,
        hint: "Seeing through rain: lots of small lights, slightly clumped and slightly dragged in the direction it falls, with the picture smeared a little where the rain is thickest.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 100, step: 0.5, def: 45 },
            { id: "size", name: "Fleck size (px)", min: 0.3, max: 12, step: 0.05, def: 1.1 },
            { id: "drag", name: "Drag (px)", min: 0, max: 120, step: 0.5, def: 6 },
            { id: "angle", name: "Angle (° from vertical)", min: -80, max: 80, step: 1, def: 8 },
            { id: "clump", name: "Clumping", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "clumpSize", name: "Clump size (px)", min: 4, max: 2000, step: 1, def: 70 },
            { id: "light", name: "Brightness", min: 0, max: 1, step: 0.01, def: 0.55 },
            { id: "smear", name: "Smear the picture", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "lift", name: "Wet haze", min: 0, max: 1, step: 0.01, def: 0.1 }
        ],
        options: [],
        margin: p => Math.ceil(p.drag * 2 + p.size * 6) + 4,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P), acc = new Float32Array(n), put = over(acc);
            const a = (90 - p.angle) * Math.PI / 180, ux = Math.cos(a), uy = Math.sin(a);
            const cell = Math.max(16, Math.ceil(p.drag * 2 + p.size * 6)), reach = p.drag * 1.7 + p.size * 2 + 2;
            const mean = p.amount / 100 * 0.025 * cell * cell / Math.max(1, p.size * p.size);
            flecks(ctx, sd, cell, mean, reach, p.clump, p.clumpSize, (ax, ay, s, cx, cy) => {
                const r = p.size * (0.45 + 0.8 * rnd(cx, cy, s + 3)), L = p.drag * (0.4 + 1.2 * rnd(cx, cy, s + 4)), op = p.light * (0.35 + 0.65 * rnd(cx, cy, s + 5));
                capsule(ctx, ax, ay, ax + ux * L, ay + uy * L, r, 0.7, L > 0 ? 0.5 : 0, (i, c) => put(i, c * op));
            });
            let thick = null;
            if (p.smear > 0 || p.lift > 0) thick = gaussBlur(acc, w, h, Math.max(1, p.drag * 0.6 + p.size * 2));
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, th = thick ? clamp(thick[i] * 4, 0, 1) : 0, sm = p.smear * th;
                for (let c = 0; c < 3; c++) {
                    let v = sm > 0.01 && p.drag > 0 ? lerp(P[c][i], dragged(P, w, h, x, y, ux, uy, p.drag * 2, c), sm) : P[c][i];
                    v = lerp(v, 0.9, p.lift * th * 0.6);
                    out[c][i] = v + (0.97 - v) * acc[i];
                }
            }
            return { P: out };
        }
    });

    // ---------------------------------------------------------------- snow
    R({
        id: "wx_snow", name: "Snow grit", family: FAM,
        hint: "Seeing through snow: flakes eat the picture away to white. Amount is roughly how much of the picture is lost; at heavy settings almost everything goes, and what is left is softened and lightened.",
        params: [
            { id: "amount", name: "Amount (share eaten)", min: 0, max: 1, step: 0.01, def: 0.4 },
            { id: "size", name: "Flake size (px)", min: 0.4, max: 40, step: 0.1, def: 2.5 },
            { id: "sizeVar", name: "Size variation", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "soft", name: "Flake softness", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "clump", name: "Clumping", min: 0, max: 1, step: 0.01, def: 0.45 },
            { id: "clumpSize", name: "Clump size (px)", min: 4, max: 2000, step: 1, def: 120 },
            { id: "drift", name: "Drift (streak)", min: 0, max: 8, step: 0.05, def: 0.3 },
            { id: "angle", name: "Drift angle (°)", min: -90, max: 90, step: 1, def: 20 },
            { id: "blurRest", name: "Soften the rest (px)", min: 0, max: 30, step: 0.1, def: 1.5 },
            { id: "liftRest", name: "Lighten the rest", min: 0, max: 1, step: 0.01, def: 0.25 },
            { id: "tone", name: "Snow brightness", min: 0, max: 1, step: 0.01, def: 0.96 }
        ],
        options: [],
        margin: p => Math.ceil(p.blurRest * 3) + 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P), acc = new Float32Array(n), put = over(acc);
            const v = p.sizeVar, Ef2 = (1 - v) * (1 - v) + 2 * (1 - v) * v * 2 / 3 + v * v * 4 / 5;
            const lam = -Math.log(1 - Math.min(0.985, p.amount)) / (Math.PI * p.size * p.size * Ef2) * (1 + 0.6 * p.soft) * (1 + 0.3 * p.drift);
            const maxR = p.size * (1 + v), cell = Math.max(12, Math.ceil(maxR * 6)), reach = maxR * (1 + p.drift) + 3;
            const a = (90 - p.angle) * Math.PI / 180, ux = Math.cos(a), uy = Math.sin(a);
            flecks(ctx, sd, cell, lam * cell * cell, reach, p.clump, p.clumpSize, (ax, ay, s, cx, cy) => {
                const u = rnd(cx, cy, s + 3), r = p.size * ((1 - v) + v * 2 * u * u), L = p.drift * r * (0.5 + rnd(cx, cy, s + 4));
                capsule(ctx, ax, ay, ax + ux * L, ay + uy * L, r, p.soft, L > 0 ? 0.4 : 0, put);
            });
            const Pb = p.blurRest > 0.3 ? [0, 1, 2].map(c => gaussBlur(P[c], w, h, p.blurRest)) : P;
            const lr = p.liftRest * p.amount;
            for (let c = 0; c < 3; c++) for (let i = 0; i < n; i++) { const rest = lerp(Pb[c][i], p.tone, lr); out[c][i] = rest + (p.tone - rest) * acc[i]; }
            return { P: out };
        }
    });

    // ---------------------------------------------------------------- wind and sand
    R({
        id: "wx_sand", name: "Wind, dust and sandblast", family: FAM,
        hint: "Seeing through a dust storm, or a surface left out in one: the picture is dragged downwind in streaky patches, pitted with fine light grit, and veiled in the dust's warm colour where it blows thickest.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "size", name: "Grit size (px)", min: 0.5, max: 10, step: 0.1, def: 1 },
            { id: "drag", name: "Wind drag (px)", min: 0, max: 200, step: 0.5, def: 14 },
            { id: "angle", name: "Wind direction (°)", min: -180, max: 180, step: 1, def: 0 },
            { id: "clump", name: "Gustiness", min: 0, max: 1, step: 0.01, def: 0.55 },
            { id: "clumpSize", name: "Gust size (px)", min: 4, max: 3000, step: 1, def: 220 },
            { id: "pits", name: "Pitting", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "veil", name: "Dust veil", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "warmth", name: "Dust colour (grey to ochre)", min: 0, max: 1, step: 0.01, def: 0.6 }
        ],
        options: [],
        margin: p => Math.ceil(p.drag * 1.2) + 4,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, sd = ctx.seed, out = copy(P);
            const a = p.angle * Math.PI / 180, ux = Math.cos(a), uy = Math.sin(a);
            const dust = [lerp(0.8, 0.86, p.warmth), lerp(0.79, 0.72, p.warmth), lerp(0.77, 0.52, p.warmth)];
            const gs = Math.max(1, p.size), pitP = p.pits * p.amount * 0.12, steps = Math.max(1, Math.min(10, Math.ceil(p.drag / 3)));
            const pitAt = (gx, gy) => { const cx = Math.floor(gx / gs), cy = Math.floor(gy / gs); return rnd(cx, cy, sd + 5) < pitP * clumpAt(gx, gy, sd + 9, p.clump, p.clumpSize) ? 0.5 + 0.5 * rnd(cx, cy, sd + 6) : 0; };
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                const gust = clamp(clumpAt(gx, gy, sd + 9, p.clump, p.clumpSize) * p.amount, 0, 2);
                // grit, streaked downwind
                let pit = 0;
                if (pitP > 0) for (let k = 0; k <= steps; k++) { const t = k / steps; pit = Math.max(pit, pitAt(Math.round(gx - ux * p.drag * 0.3 * t), Math.round(gy - uy * p.drag * 0.3 * t)) * (1 - 0.8 * t)); }
                const sm = clamp(gust * 0.6, 0, 1), vl = clamp(p.veil * gust * 0.5, 0, 0.9);
                for (let c = 0; c < 3; c++) {
                    let v = sm > 0.01 && p.drag > 0 ? lerp(P[c][i], dragged(P, w, h, x, y, ux, uy, p.drag, c), sm) : P[c][i];
                    v = lerp(v, dust[c], vl);
                    out[c][i] = lerp(v, dust[c] * 1.08, pit);
                }
            }
            return { P: out };
        }
    });

    // ---------------------------------------------------------------- heat
    R({
        id: "wx_heat", name: "Heat shimmer", family: FAM,
        hint: "Seeing through hot air rising off a road or a roof: the picture wobbles in horizontal bands and goes slightly soft where it moves most.",
        params: [
            { id: "strength", name: "Wobble (px)", min: 0, max: 40, step: 0.1, def: 3 },
            { id: "scale", name: "Ripple size (px)", min: 2, max: 1000, step: 1, def: 30 },
            { id: "stretch", name: "Band stretch", min: 1, max: 12, step: 0.1, def: 4 },
            { id: "rise", name: "Up-and-down only", min: 0, max: 1, step: 0.01, def: 0.7 },
            { id: "soften", name: "Softening", min: 0, max: 1, step: 0.01, def: 0.4 },
            { id: "lower", name: "Stronger lower down", min: 0, max: 1, step: 0.01, def: 0.3 }
        ],
        options: [],
        margin: p => Math.ceil(p.strength * 2) + 3,
        run(ctx, p) {
            const { w, h, x0, y0, P, docH } = ctx, sd = ctx.seed, out = copy(P);
            const Pb = p.soften > 0 ? [0, 1, 2, 3].map(c => gaussBlur(P[c], w, h, Math.max(0.6, p.strength * 0.35))) : null;
            const bil = (A, fx, fy) => { fx = clamp(fx, 0, w - 1); fy = clamp(fy, 0, h - 1); const xi = Math.min(w - 2, Math.floor(fx)), yi = Math.min(h - 2, Math.floor(fy)), tx = fx - xi, ty = fy - yi, o = yi * w + xi; return (A[o] * (1 - tx) + A[o + 1] * tx) * (1 - ty) + (A[o + w] * (1 - tx) + A[o + w + 1] * tx) * ty; };
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                const k = p.strength * (1 - p.lower + p.lower * 2 * clamp(gy / Math.max(1, docH), 0, 1));
                const u = gx / (p.scale * p.stretch), v = gy / p.scale;
                const dy = k * 0.55 * (gradNoise(u, v, sd) + 0.5 * gradNoise(u * 2.1, v * 2.1, sd + 1));
                const dx = k * 0.55 * (1 - p.rise) * gradNoise(u, v, sd + 2);
                const sx = x + dx, sy = y + dy, mv = clamp(Math.hypot(dx, dy) / Math.max(0.5, p.strength), 0, 1) * p.soften;
                for (let c = 0; c < 4; c++) { const a = bil(P[c], sx, sy); out[c][i] = Pb ? lerp(a, bil(Pb[c], sx, sy), mv) : a; }
            }
            return { P: out };
        }
    });

    // ---------------------------------------------------------------- frost
    R({
        id: "wx_frost", name: "Frost bite", family: FAM,
        hint: "Frost eating into the picture: jagged white crystals take over from the edges, from the shadows or from the lights, and what they touch goes soft and pale.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "reach", name: "Reach from edges (% of short side)", min: 1, max: 100, step: 0.5, def: 30 },
            { id: "size", name: "Crystal size (px)", min: 0.5, max: 60, step: 0.1, def: 3 },
            { id: "sharp", name: "Sharpness", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "tone", name: "Frost brightness", min: 0, max: 1, step: 0.01, def: 0.94 },
            { id: "blur", name: "Soften under frost (px)", min: 0, max: 20, step: 0.1, def: 1.5 }
        ],
        options: [{ id: "from", name: "Grows from", choices: [["edges", "The edges"], ["dark", "The shadows"], ["light", "The lights"], ["even", "Everywhere"]], def: "edges" }],
        margin: p => Math.ceil(p.blur * 3) + 2,
        run(ctx, p) {
            const { w, h, x0, y0, P, docW, docH } = ctx, sd = ctx.seed, out = copy(P);
            const Pb = p.blur > 0.3 ? [0, 1, 2].map(c => gaussBlur(P[c], w, h, p.blur)) : P;
            const reach = p.reach / 100 * Math.min(docW, docH), wd = lerp(0.12, 0.01, p.sharp), cool = tone3(p.tone, -0.25);
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0, L = luma(P[0][i], P[1][i], P[2][i]);
                const base = p.from === "edges" ? 1 - edgeDist(ctx, gx, gy, reach) : p.from === "dark" ? 1 - L : p.from === "light" ? L : 0.5;
                let fr = 0, amp = 1, f = 1, tt = 0;
                for (let o = 0; o < 4; o++) { fr += amp * (1 - Math.abs(gradNoise(gx * f / (p.size * 4), gy * f / (p.size * 4), sd + 7 + o))); tt += amp; amp *= 0.55; f *= 2.1; }
                fr = clamp(fr / tt, 0, 1);
                const t = 1.25 - p.amount * 1.5;
                const m = ss(t - wd, t + wd, base * 0.8 + fr * 0.6);
                if (m <= 0) continue;
                for (let c = 0; c < 3; c++) out[c][i] = lerp(lerp(P[c][i], Pb[c][i], m), cool[c], m * (0.78 + 0.22 * fr));
            }
            return { P: out };
        }
    });
})();
