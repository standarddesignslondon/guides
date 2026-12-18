// Noisefloor: generators, 1.3. Wear and copying as grit: not pictures of worn paper or of copying machines,
// but what wear and copying do to the picture: it is abraded, rubbed away, cracked, stained, dirtied and bleached;
// its tones collapse to toner, starve in a stencil, fade into one ink, break on a ribbon or on paper tooth,
// and get dragged by a scanner. Uses NF_GENS.helpers from nf_gens2.js and nf_gens3.js.

(() => {
    const C = (typeof NF_CORE !== "undefined") ? NF_CORE : require("./nf_core.js");
    const GN = (typeof NF_GENS !== "undefined") ? NF_GENS : require("./nf_gens.js");
    if (!GN.helpers || !GN.helpers.flecks) { require("./nf_gens2.js"); require("./nf_gens3.js"); }
    const { rnd, srnd, gauss, valueNoise, gradNoise, cellular, gaussBlur, luma, clamp } = C;
    const { fbm, capsule, over, ss, lerp, coverT, edgeDist, tone3, clumpAt, flecks, dragged } = GN.helpers;
    const copy = (P) => P.map(a => Float32Array.from(a));
    const R = (g) => GN.register(g);
    const WG = "Wear as grit", CG = "Copying as grit";
    const INK = [["ink", "Ink only (dark areas)"], ["all", "Everything"]];
    const inkOf = (L, paper) => clamp((paper - L) / Math.max(0.05, paper), 0, 1);
    // grain noise at a cell size, about N(0,1)
    const grainAt = (gx, gy, size, s) => size <= 1 ? gauss(gx, gy, s) : gauss(Math.floor(gx / size), Math.floor(gy / size), s);

    // =========================================================== Wear as grit

    R({
        id: "wr_abrade", name: "Abrasion grit", family: WG,
        hint: "What rubbing and sliding do to a surface: the picture is picked out in tiny scuffs that lift it back towards the paper, in clumps and mostly in one direction. Long, thin and sparse reads as scratching; short, dense and clumped as scuffing.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.4 },
            { id: "size", name: "Mark width (px)", min: 0.3, max: 8, step: 0.05, def: 0.7 },
            { id: "length", name: "Mark length (px)", min: 0, max: 300, step: 0.5, def: 8 },
            { id: "angle", name: "Direction (°)", min: -90, max: 90, step: 1, def: 25 },
            { id: "spread", name: "Direction spread (°)", min: 0, max: 180, step: 1, def: 40 },
            { id: "clump", name: "Clumping", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "clumpSize", name: "Clump size (px)", min: 4, max: 2000, step: 1, def: 150 },
            { id: "paper", name: "Paper brightness", min: 0, max: 1, step: 0.01, def: 0.93 }
        ],
        options: [{ id: "inkOnly", name: "Wears", choices: INK, def: "ink" }],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P), acc = new Float32Array(n), put = over(acc);
            const cell = Math.max(16, Math.ceil(p.length * 1.5 + p.size * 6)), reach = p.length + p.size * 2 + 2;
            const mean = p.amount * 0.03 * cell * cell / Math.max(0.5, p.size * Math.max(p.size, p.length * 0.3));
            flecks(ctx, sd, cell, mean, reach, p.clump, p.clumpSize, (ax, ay, s, cx, cy) => {
                const a = (p.angle + p.spread * 0.5 * srnd(cx, cy, s + 3)) * Math.PI / 180, L = p.length * (0.3 + 1.4 * rnd(cx, cy, s + 4));
                const r = p.size * 0.5 * (0.6 + 0.8 * rnd(cx, cy, s + 5)), op = 0.5 + 0.5 * rnd(cx, cy, s + 6);
                capsule(ctx, ax - Math.cos(a) * L / 2, ay - Math.sin(a) * L / 2, ax + Math.cos(a) * L / 2, ay + Math.sin(a) * L / 2, r, 0.5, 0.6, (i, c) => put(i, c * op));
            });
            for (let i = 0; i < n; i++) {
                if (acc[i] <= 0) continue;
                const k = acc[i] * (p.inkOnly === "ink" ? Math.sqrt(inkOf(luma(P[0][i], P[1][i], P[2][i]), p.paper)) : 1);
                for (let c = 0; c < 3; c++) out[c][i] = lerp(P[c][i], p.paper, k);
            }
            return { P: out };
        }
    });

    R({
        id: "wr_rub", name: "Rubbed-away grit", family: WG,
        hint: "The picture worn back to the paper, but grain by grain: patches thin out into speckle at their edges instead of ending in a clean line. Edge bias wears the borders of the sheet first.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "patch", name: "Patch size (px)", min: 2, max: 3000, step: 1, def: 80 },
            { id: "grain", name: "Grain size (px)", min: 0.5, max: 20, step: 0.1, def: 1 },
            { id: "granular", name: "Graininess", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "edge", name: "Edge bias", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "paper", name: "Paper brightness", min: 0, max: 1, step: 0.01, def: 0.93 },
            { id: "warmth", name: "Paper warmth", min: -1, max: 1, step: 0.01, def: 0.3 }
        ],
        options: [{ id: "inkOnly", name: "Wears", choices: INK, def: "ink" }],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, x0, y0, P, docW, docH } = ctx, sd = ctx.seed, out = copy(P), paper = tone3(p.paper, p.warmth);
            const t = coverT(p.amount * 0.7, 0.19), er = Math.min(docW, docH) * 0.25, wd = 0.015 + 0.02 * (1 - p.granular);
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                const v = fbm(gx / p.patch, gy / p.patch, sd, 5, 0.6) + p.edge * 0.14 * Math.pow(1 - edgeDist(ctx, gx, gy, er), 2) + p.granular * 0.09 * grainAt(gx, gy, p.grain, sd + 3);
                const m = ss(t - wd, t + wd, v);
                if (m <= 0) continue;
                const k = m * (p.inkOnly === "ink" ? Math.sqrt(inkOf(luma(P[0][i], P[1][i], P[2][i]), p.paper)) : 1);
                for (let c = 0; c < 3; c++) out[c][i] = lerp(P[c][i], paper[c], k);
            }
            return { P: out };
        }
    });

    R({
        id: "wr_crack", name: "Crack grit", family: WG,
        hint: "What folding, crumpling and age do to the picture's surface: it breaks along lines into broken, grainy white cracks, and the picture slips a little across folds. Craze is the fine network of old varnish or emulsion; Crumple a coarser one.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.55 },
            { id: "size", name: "Network size (px)", min: 3, max: 2000, step: 1, def: 40 },
            { id: "width", name: "Crack width (px)", min: 0.3, max: 12, step: 0.05, def: 1 },
            { id: "rows", name: "Fold rows", min: 1, max: 8, step: 1, def: 2 },
            { id: "cols", name: "Fold columns", min: 1, max: 8, step: 1, def: 2 },
            { id: "shift", name: "Slip across folds (px)", min: 0, max: 10, step: 0.1, def: 1 },
            { id: "strength", name: "Strength", min: 0, max: 1, step: 0.01, def: 0.8 },
            { id: "paper", name: "Crack brightness", min: 0, max: 1, step: 0.01, def: 0.93 }
        ],
        options: [{ id: "kind", name: "Cracks", choices: [["craze", "Craze (fine network)"], ["crumple", "Crumple (coarse network)"], ["creases", "Random creases"], ["folds", "Folds (grid)"]], def: "craze" }],
        margin: p => Math.ceil(p.shift) + 2,
        run(ctx, p) {
            const { w, h, x0, y0, P, docW, docH } = ctx, sd = ctx.seed, out = copy(P);
            const lines = [];
            if (p.kind === "folds") {
                for (let k = 1; k < p.cols; k++) lines.push({ nx: 1, ny: 0, c: docW * k / p.cols, a0: -1e9, a1: 1e9 });
                for (let k = 1; k < p.rows; k++) lines.push({ nx: 0, ny: 1, c: docH * k / p.rows, a0: -1e9, a1: 1e9 });
            } else if (p.kind === "creases") {
                const cnt = Math.round(4 + p.amount * 20);
                for (let k = 0; k < cnt; k++) {
                    const a = rnd(k, 3, sd) * Math.PI, nx = Math.cos(a), ny = Math.sin(a), px = rnd(k, 4, sd) * docW, py = rnd(k, 5, sd) * docH, half = (0.15 + 0.5 * rnd(k, 6, sd)) * Math.hypot(docW, docH), al = -px * ny + py * nx;
                    lines.push({ nx, ny, c: px * nx + py * ny, a0: al - half, a1: al + half });
                }
            }
            const net = p.kind === "craze" || p.kind === "crumple", sc = p.size * (p.kind === "crumple" ? 4 : 1);
            const brk = coverT(clamp(p.amount, 0.02, 0.98), 0.2);
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0 + 0.5, gy = y + y0 + 0.5;
                let cr = 0, sx = x, sy = y;
                if (net) {
                    const [f1, f2] = cellular(gx / sc, gy / sc, sd + 1, 1);
                    cr = Math.exp(-Math.pow((f2 - f1) * sc / p.width, 2));
                    if (p.kind === "crumple") { const [g1, g2] = cellular(gx / (sc * 0.4), gy / (sc * 0.4), sd + 2, 1); cr = Math.max(cr, 0.7 * Math.exp(-Math.pow((g2 - g1) * sc * 0.4 / p.width, 2))); }
                } else {
                    for (const Ln of lines) {
                        const wob = valueNoise(gx / 60, gy / 60, sd + 31) * p.width;
                        const d = gx * Ln.nx + gy * Ln.ny - Ln.c + wob;
                        if (Math.abs(d) > p.width * 4 + p.shift + 2) continue;
                        const al = -gx * Ln.ny + gy * Ln.nx; if (al < Ln.a0 || al > Ln.a1) continue;
                        cr = Math.max(cr, Math.exp(-Math.pow(d / p.width, 2)));
                        if (p.shift > 0) { const sg = d > 0 ? 1 : -1; sx = x - Ln.nx * sg * p.shift * 0.5; sy = y - Ln.ny * sg * p.shift * 0.5; }
                    }
                }
                // broken and grainy: the crack only shows where it has given way
                const give = ss(brk - 0.04, brk + 0.04, fbm(gx / 8, gy / 8, sd + 41, 2, 0.6)) * (0.55 + 0.45 * rnd(gx, gy, sd + 43));
                const k = clamp(cr * give * p.strength * 1.3, 0, 1);
                const si = clamp(Math.round(sy), 0, h - 1) * w + clamp(Math.round(sx), 0, w - 1);
                for (let c = 0; c < 3; c++) out[c][i] = lerp(P[c][si], p.paper, k);
            }
            return { P: out };
        }
    });

    R({
        id: "wr_stain", name: "Stain bloom grit", family: WG,
        hint: "Damp and age blooming into the picture: tones pushed towards brown in mottled patches, freckled with fine rust specks, with darker rims where water dried.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "size", name: "Bloom size (px)", min: 4, max: 3000, step: 1, def: 90 },
            { id: "speck", name: "Speckle", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "tide", name: "Dried rims", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "edge", name: "Edge bias", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "strength", name: "Strength", min: 0, max: 1, step: 0.01, def: 0.55 },
            { id: "warmth", name: "Colour (grey to rust)", min: 0, max: 1, step: 0.01, def: 0.7 }
        ],
        options: [],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, x0, y0, P, docW, docH } = ctx, sd = ctx.seed, out = copy(P);
            const st = [lerp(0.55, 0.62, p.warmth), lerp(0.55, 0.42, p.warmth), lerp(0.55, 0.2, p.warmth)];
            const t = coverT(p.amount * 0.8, 0.19), er = Math.min(docW, docH) * 0.3;
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                const v = fbm(gx / p.size, gy / p.size, sd, 5, 0.55) + p.edge * 0.12 * Math.pow(1 - edgeDist(ctx, gx, gy, er), 2);
                const b = ss(t - 0.03, t + 0.03, v), rim = p.tide * Math.exp(-Math.pow((v - t) / 0.012, 2));
                const mot = fbm(gx / 6, gy / 6, sd + 3, 3, 0.6);
                const near = ss(t - 0.12, t, v);
                const dot = rnd(gx, gy, sd + 5) < p.speck * 0.08 * near * (0.3 + mot) ? 0.6 + 0.4 * rnd(gx, gy, sd + 6) : 0;
                const k = clamp(p.strength * (b * 0.45 * (0.5 + mot) + rim * 0.9 + dot), 0, 1);
                if (k <= 0) continue;
                for (let c = 0; c < 3; c++) out[c][i] = P[c][i] * lerp(1, st[c], k);
            }
            return { P: out };
        }
    });

    R({
        id: "wr_grime", name: "Grime grit", family: WG,
        hint: "Dirt settling into the picture: fine dark specks gathered in clumps, thickest towards the edges and in the darker, lower-lying parts, sometimes dragged a little.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "size", name: "Speck size (px)", min: 0.3, max: 12, step: 0.05, def: 0.9 },
            { id: "clump", name: "Clumping", min: 0, max: 1, step: 0.01, def: 0.7 },
            { id: "clumpSize", name: "Clump size (px)", min: 4, max: 2000, step: 1, def: 100 },
            { id: "edge", name: "Edge bias", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "drag", name: "Drag (px)", min: 0, max: 60, step: 0.5, def: 1.5 },
            { id: "angle", name: "Drag direction (°)", min: -180, max: 180, step: 1, def: 70 },
            { id: "strength", name: "Darkness", min: 0, max: 1, step: 0.01, def: 0.6 }
        ],
        options: [],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, P, docW, docH } = ctx, n = w * h, sd = ctx.seed, out = copy(P), acc = new Float32Array(n), put = over(acc);
            const a = p.angle * Math.PI / 180, ux = Math.cos(a), uy = Math.sin(a), er = Math.min(docW, docH) * 0.3;
            const cell = Math.max(16, Math.ceil(p.drag * 2 + p.size * 8)), reach = p.drag + p.size * 2 + 2;
            const mean = p.amount * 0.05 * cell * cell / Math.max(0.3, p.size * p.size);
            flecks(ctx, sd, cell, mean, reach, p.clump, p.clumpSize, (ax, ay, s, cx, cy) => {
                const ew = 1 - p.edge + p.edge * 2 * Math.pow(1 - edgeDist(ctx, clamp(ax, 0, docW - 1), clamp(ay, 0, docH - 1), er), 2);
                if (rnd(cx, cy, s + 7) * 2 > ew) return;
                const r = p.size * 0.5 * (0.5 + rnd(cx, cy, s + 3)), L = p.drag * rnd(cx, cy, s + 4), op = p.strength * (0.4 + 0.6 * rnd(cx, cy, s + 5));
                capsule(ctx, ax, ay, ax + ux * L, ay + uy * L, r, 0.5, L > 0 ? 0.5 : 0, (i, c) => put(i, c * op));
            });
            const dirt = [0.22, 0.2, 0.17];
            for (let i = 0; i < n; i++) {
                if (acc[i] <= 0) continue;
                const L = luma(P[0][i], P[1][i], P[2][i]), k = acc[i] * (0.6 + 0.4 * (1 - L));
                for (let c = 0; c < 3; c++) out[c][i] = lerp(P[c][i], Math.min(P[c][i], dirt[c]), k);
            }
            return { P: out };
        }
    });

    R({
        id: "wr_bleach", name: "Bleach grit", family: WG,
        hint: "What light and time do: the lightest parts blow out to bare paper grain by grain, colours drain unevenly and the shadows lift into a grainy grey.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.4 },
            { id: "patch", name: "Patch size (px)", min: 4, max: 3000, step: 1, def: 300 },
            { id: "uneven", name: "Unevenness", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "grain", name: "Grain size (px)", min: 0.5, max: 20, step: 0.1, def: 1 },
            { id: "drain", name: "Colour drain", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "lift", name: "Shadow lift", min: 0, max: 1, step: 0.01, def: 0.4 },
            { id: "paper", name: "Paper brightness", min: 0, max: 1, step: 0.01, def: 0.95 },
            { id: "warmth", name: "Paper warmth", min: -1, max: 1, step: 0.01, def: 0.3 }
        ],
        options: [],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, sd = ctx.seed, out = copy(P), paper = tone3(p.paper, p.warmth);
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0, L = luma(P[0][i], P[1][i], P[2][i]);
                const z = (fbm(gx / p.patch, gy / p.patch, sd, 4, 0.55) - 0.485) / 0.2, g = grainAt(gx, gy, p.grain, sd + 3);
                const a = clamp(p.amount * (1 + p.uneven * 0.6 * z), 0, 1.5);
                const blow = ss(-0.04, 0.04, L + 0.08 * g - (1 - a * 0.6));
                for (let c = 0; c < 3; c++) {
                    let v = lerp(P[c][i], L, clamp(p.drain * a, 0, 1));
                    v = lerp(v, 0.3 + 0.62 * v, clamp(p.lift * a * (0.8 + 0.25 * g), 0, 1));
                    out[c][i] = lerp(v, paper[c], blow);
                }
            }
            return { P: out };
        }
    });

    R({
        id: "wr_smear", name: "Smear grit", family: WG,
        hint: "Handling and wet ink dragging the picture: many short strokes, each carrying the colour from where it started, laid in clumps in roughly one direction. Darker only reads as wet ink; Lighter only as a dry rub.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "size", name: "Stroke width (px)", min: 0.3, max: 30, step: 0.1, def: 2 },
            { id: "length", name: "Stroke length (px)", min: 1, max: 300, step: 0.5, def: 14 },
            { id: "angle", name: "Direction (°)", min: -180, max: 180, step: 1, def: 15 },
            { id: "spread", name: "Direction spread (°)", min: 0, max: 180, step: 1, def: 25 },
            { id: "clump", name: "Clumping", min: 0, max: 1, step: 0.01, def: 0.65 },
            { id: "clumpSize", name: "Clump size (px)", min: 4, max: 2000, step: 1, def: 120 },
            { id: "opacity", name: "Strength", min: 0, max: 1, step: 0.01, def: 0.6 }
        ],
        options: [{ id: "mode", name: "Smear", choices: [["carry", "Carries the colour"], ["dark", "Darker only (wet ink)"], ["light", "Lighter only (dry rub)"]], def: "carry" }],
        margin: p => Math.ceil(p.length * 1.6 + p.size * 2) + 3,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P), Q = copy(P);
            const cell = Math.max(16, Math.ceil(p.length * 1.5 + p.size * 6)), reach = p.length * 1.6 + p.size * 2 + 2;
            const mean = p.amount * 0.2 * cell * cell / Math.max(0.5, p.size * Math.max(p.size, p.length * 0.25));
            flecks(ctx, sd, cell, mean, reach, p.clump, p.clumpSize, (ax, ay, s, cx, cy) => {
                const si = clamp(Math.round(ay - y0), 0, h - 1) * w + clamp(Math.round(ax - x0), 0, w - 1);
                const col = [P[0][si], P[1][si], P[2][si]];
                const a = (p.angle + p.spread * 0.5 * srnd(cx, cy, s + 3)) * Math.PI / 180, L = p.length * (0.4 + 1.2 * rnd(cx, cy, s + 4));
                const r = p.size * 0.5 * (0.6 + 0.8 * rnd(cx, cy, s + 5)), op = p.opacity * (0.4 + 0.6 * rnd(cx, cy, s + 6));
                capsule(ctx, ax, ay, ax + Math.cos(a) * L, ay + Math.sin(a) * L, r, 0.7, 0.5, (i, c) => { const k = c * op; for (let q = 0; q < 3; q++) Q[q][i] = lerp(Q[q][i], col[q], k); });
            });
            for (let c = 0; c < 3; c++) for (let i = 0; i < n; i++) out[c][i] = p.mode === "dark" ? Math.min(P[c][i], Q[c][i]) : p.mode === "light" ? Math.max(P[c][i], Q[c][i]) : Q[c][i];
            return { P: out };
        }
    });

    // =========================================================== Copying as grit

    R({
        id: "cp_toner", name: "Toner grit", family: CG,
        hint: "What copying does to tone: it collapses towards toner or no toner, and the mid-tones break into clumpy grain at the edge between them. More generations make it harder and coarser, with pinholes in the blacks and stray toner in the whites.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.8 },
            { id: "gens", name: "Generations", min: 1, max: 12, step: 1, def: 3 },
            { id: "threshold", name: "Darkness (threshold)", min: 0.15, max: 0.85, step: 0.01, def: 0.5 },
            { id: "grain", name: "Grain size (px)", min: 0.5, max: 12, step: 0.1, def: 1 },
            { id: "clump", name: "Clumping", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "clumpSize", name: "Clump size (px)", min: 2, max: 500, step: 1, def: 6 },
            { id: "pinholes", name: "Pinholes in blacks", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "strays", name: "Stray toner in whites", min: 0, max: 1, step: 0.01, def: 0.3 }
        ],
        options: [{ id: "colour", name: "Copier", choices: [["mono", "Black toner"], ["colour", "Colour toner"]], def: "mono" }],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, sd = ctx.seed, out = copy(P);
            const gain = 5 + p.gens * 3, sig = 0.075 * (1 + p.gens * 0.12), gs = p.grain * (1 + p.gens * 0.06);
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                const cl = p.clump > 0 ? (fbm(gx / p.clumpSize, gy / p.clumpSize, sd + 2, 2, 0.5) - 0.485) / 0.2 * p.clump : 0;
                const nz = grainAt(gx, gy, gs, sd) * (1 - 0.5 * p.clump) + cl;
                const hole = rnd(gx >> 1, gy >> 1, sd + 4) < p.pinholes * 0.04 * p.gens / 3, stray = rnd(gx >> 1, gy >> 1, sd + 5) < p.strays * 0.003 * p.gens / 3;
                const chans = p.colour === "mono" ? [luma(P[0][i], P[1][i], P[2][i])] : [P[0][i], P[1][i], P[2][i]];
                const res = chans.map(v => {
                    let t = 1 / (1 + Math.exp(-(v - p.threshold + nz * sig) * gain));
                    if (hole && t < 0.35) t = 0.75; if (stray && t > 0.6) t = 0.08;
                    return t;
                });
                for (let c = 0; c < 3; c++) out[c][i] = lerp(P[c][i], res[p.colour === "mono" ? 0 : c], p.amount);
            }
            return { P: out };
        }
    });

    R({
        id: "cp_stencil", name: "Stencil starvation grit", family: CG,
        hint: "What a stencil duplicator does to the picture: the ink thins out in fibrous grain where it ran short, so dark areas break into streaky speckle, and spreads a little into the paper where it was heavy. The picture keeps its own colours.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.7 },
            { id: "starve", name: "Starvation", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "fibre", name: "Fibre size (px)", min: 0.5, max: 20, step: 0.1, def: 1.2 },
            { id: "stretch", name: "Fibre stretch", min: 1, max: 20, step: 0.1, def: 4 },
            { id: "angle", name: "Fibre direction (°)", min: -90, max: 90, step: 1, def: 30 },
            { id: "patch", name: "Starved patch size (px)", min: 4, max: 2000, step: 1, def: 70 },
            { id: "bleed", name: "Bleed", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "paper", name: "Paper brightness", min: 0, max: 1, step: 0.01, def: 0.94 }
        ],
        options: [],
        margin: p => Math.ceil(p.fibre * 6) + 3,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P);
            const D = new Float32Array(n); for (let i = 0; i < n; i++) D[i] = inkOf(luma(P[0][i], P[1][i], P[2][i]), p.paper);
            const Db = p.bleed > 0 ? gaussBlur(D, w, h, Math.max(0.8, p.fibre * 1.5)) : D;
            const a = p.angle * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a);
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                const u = (gx * ca + gy * sa) / (p.fibre * p.stretch), v = (-gx * sa + gy * ca) / p.fibre;
                const f = valueNoise(u, v, sd) * 0.45 + gauss(gx, gy, sd + 1) * 0.25;
                const st = ss(0.35, 0.7, fbm(gx / p.patch, gy / p.patch, sd + 2, 4, 0.55)) * p.starve;
                const keep = ss(-0.1, 0.1, D[i] * (1 - st * 0.85) - 0.3 + f * 0.35);
                const lose = D[i] * (1 - keep) * p.amount;
                const spread = p.bleed * Math.max(0, Db[i] - D[i]) * (f > 0.1 ? 1.6 : 0.4) * p.amount;
                for (let c = 0; c < 3; c++) out[c][i] = lerp(P[c][i], p.paper, lose) * (1 - spread);
            }
            return { P: out };
        }
    });

    R({
        id: "cp_ink", name: "Single-ink fade grit", family: CG,
        hint: "What spirit duplicators and carbon paper do: the whole picture is pulled into one ink, which fades across the sheet and goes grainy and soft as it thins. Purple for spirit (ditto), blue-black for carbon.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.85 },
            { id: "hue", name: "Ink hue (°)", min: 0, max: 360, step: 1, def: 275 },
            { id: "sat", name: "Ink saturation", min: 0, max: 1, step: 0.01, def: 0.55 },
            { id: "fade", name: "Fade across the sheet", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "angle", name: "Fade direction (°)", min: -180, max: 180, step: 1, def: 0 },
            { id: "grain", name: "Grain", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "grainSize", name: "Grain size (px)", min: 0.5, max: 12, step: 0.1, def: 1 },
            { id: "bleed", name: "Softness (px)", min: 0, max: 10, step: 0.05, def: 0.8 }
        ],
        options: [],
        margin: p => Math.ceil(p.bleed * 3) + 2,
        run(ctx, p) {
            const { w, h, x0, y0, P, docW, docH } = ctx, n = w * h, sd = ctx.seed, out = copy(P);
            let D = new Float32Array(n); for (let i = 0; i < n; i++) D[i] = clamp(1 - luma(P[0][i], P[1][i], P[2][i]) * 1.05, 0, 1);
            if (p.bleed > 0.3) D = gaussBlur(D, w, h, p.bleed);
            const hh = p.hue / 60, cc = p.sat, xx = cc * (1 - Math.abs(hh % 2 - 1));
            let rgb = hh < 1 ? [cc, xx, 0] : hh < 2 ? [xx, cc, 0] : hh < 3 ? [0, cc, xx] : hh < 4 ? [0, xx, cc] : hh < 5 ? [xx, 0, cc] : [cc, 0, xx];
            const m0 = 0.32 - cc / 2; const ink = rgb.map(v => clamp(v + m0, 0, 1)), paper = [0.95, 0.94, 0.91];
            const a = p.angle * Math.PI / 180, ux = Math.cos(a), uy = Math.sin(a), span = Math.abs(ux) * docW + Math.abs(uy) * docH;
            const o0 = Math.min(0, ux * docW) + Math.min(0, uy * docH);
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                const pos = clamp((gx * ux + gy * uy - o0) / Math.max(1, span), 0, 1);
                const thin = p.fade * pos;
                const g = grainAt(gx, gy, p.grainSize, sd);
                const d = clamp(D[i] * (1 - thin * 0.85) + g * p.grain * 0.12 * (0.3 + thin) - p.grain * thin * 0.06, 0, 1);
                for (let c = 0; c < 3; c++) out[c][i] = lerp(P[c][i], lerp(paper[c], ink[c], d), p.amount);
            }
            return { P: out };
        }
    });

    R({
        id: "cp_ribbon", name: "Ribbon and stamp grit", family: CG,
        hint: "What a typewriter ribbon or a rubber stamp does to the dark parts: they break up on a fine woven grain, drop out in specks where the ink missed, and their edges fuzz into the paper.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "weave", name: "Weave size (px)", min: 0.5, max: 20, step: 0.1, def: 1.4 },
            { id: "weaveStr", name: "Weave strength", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "dropout", name: "Dropouts", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "fuzz", name: "Edge fuzz (px)", min: 0, max: 8, step: 0.05, def: 1 },
            { id: "pressure", name: "Uneven pressure", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "angle", name: "Weave angle (°)", min: -90, max: 90, step: 1, def: 45 },
            { id: "paper", name: "Paper brightness", min: 0, max: 1, step: 0.01, def: 0.94 }
        ],
        options: [],
        margin: p => Math.ceil(p.fuzz * 2) + 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P);
            const D = new Float32Array(n); for (let i = 0; i < n; i++) D[i] = inkOf(luma(P[0][i], P[1][i], P[2][i]), p.paper);
            const a = p.angle * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a);
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                // edge fuzz: borrow ink (and its colour) from a random nearby pixel
                let si = i;
                if (p.fuzz > 0) { const fx = clamp(x + Math.round(srnd(gx, gy, sd + 1) * p.fuzz), 0, w - 1), fy = clamp(y + Math.round(srnd(gx, gy, sd + 2) * p.fuzz), 0, h - 1), j = fy * w + fx; if (D[j] > D[i] && rnd(gx, gy, sd + 3) < 0.5) si = j; }
                const d = D[si];
                if (d < 0.01) continue;
                const u = (gx * ca + gy * sa) / p.weave, v = (-gx * sa + gy * ca) / p.weave;
                const wv = 0.5 + 0.5 * Math.cos(u * Math.PI) * Math.cos(v * Math.PI);
                const pr = p.pressure * ss(0.4, 0.75, fbm(gx / 50, gy / 50, sd + 4, 3, 0.55));
                const drop = rnd(gx, gy, sd + 5) < p.dropout * 0.25 * (0.5 + pr) ? 0.8 : 0;
                const lose = clamp(p.weaveStr * 0.6 * wv + drop + pr * 0.5, 0, 1) * p.amount;
                for (let c = 0; c < 3; c++) out[c][i] = lerp(P[c][si], p.paper, lose * d);
            }
            return { P: out };
        }
    });

    R({
        id: "cp_paper", name: "Paper bite", family: CG,
        hint: "What rough paper does to the picture printed on it: ink only lands on the peaks of the tooth, so dark areas break into a dry, grainy texture, and loose fibres fleck the lighter parts.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "tooth", name: "Tooth size (px)", min: 0.5, max: 40, step: 0.1, def: 2 },
            { id: "relief", name: "Bite", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "fibres", name: "Fibre flecks", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "paper", name: "Paper brightness", min: 0, max: 1, step: 0.01, def: 0.95 },
            { id: "warmth", name: "Paper warmth", min: -1, max: 1, step: 0.01, def: 0.2 }
        ],
        options: [],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, sd = ctx.seed, out = copy(P), paper = tone3(p.paper, p.warmth);
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                const H = fbm(gx / p.tooth, gy / p.tooth, sd, 3, 0.55) * 0.8 + rnd(gx, gy, sd + 1) * 0.2;
                const d = inkOf(luma(P[0][i], P[1][i], P[2][i]), p.paper);
                const kept = ss(-0.07, 0.07, H - (1 - d) * 0.9 - p.relief * 0.6);
                const fl = p.fibres > 0 && rnd(gx >> 1, gy, sd + 2) < p.fibres * 0.02 ? (rnd(gx, gy, sd + 3) < 0.5 ? 0.25 : -0.25) : 0;
                for (let c = 0; c < 3; c++) {
                    let v = lerp(P[c][i], paper[c], (1 - kept) * d * p.amount);
                    v = fl > 0 ? v + (1 - v) * fl * (1 - d) : v * (1 + fl * (1 - d));
                    out[c][i] = v;
                }
            }
            return { P: out };
        }
    });

    R({
        id: "cp_scan", name: "Scan drag grit", family: CG,
        hint: "What a struggling scanner does: bands of the picture dragged along the scan, colour fringes that wander from line to line, and a grain of line noise across the scan.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "drag", name: "Drag (px)", min: 0, max: 300, step: 0.5, def: 20 },
            { id: "clump", name: "Dragged bands", min: 0, max: 1, step: 0.01, def: 0.4 },
            { id: "bandSize", name: "Band size (px)", min: 2, max: 2000, step: 1, def: 30 },
            { id: "lines", name: "Line noise", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "fringe", name: "Colour fringe (px)", min: 0, max: 20, step: 0.1, def: 1.5 },
            { id: "noise", name: "Grain", min: 0, max: 1, step: 0.01, def: 0.25 }
        ],
        options: [{ id: "dir", name: "Scan moves", choices: [["down", "Down the page"], ["across", "Across the page"]], def: "down" }],
        margin: p => Math.ceil(p.drag + p.fringe) + 3,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, sd = ctx.seed, out = copy(P), down = p.dir === "down";
            const ux = down ? 0 : 1, uy = down ? 1 : 0;
            const at = (c, x, y) => P[c][clamp(y, 0, h - 1) * w + clamp(x, 0, w - 1)];
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0, along = down ? gy : gx;
                const band = ss(0.5, 0.62, valueNoise(0.37, along / p.bandSize, sd) * 0.2 + 0.5 + (p.clump - 0.5) * 0.25) * p.amount;
                const rowN = gauss(along, 3, sd + 1), fr = Math.round(p.fringe * (0.5 + 0.5 * valueNoise(0.71, along / 40, sd + 2)) * p.amount * 2) ;
                const ln = p.lines * 0.06 * rowN * p.amount, gn = p.noise * 0.05 * gauss(gx, gy, sd + 3) * p.amount;
                for (let c = 0; c < 3; c++) {
                    const sh = c === 0 ? fr : c === 2 ? -fr : 0;
                    let v = down ? at(c, x + sh, y) : at(c, x, y + sh);
                    if (band > 0.01 && p.drag > 0) v = lerp(v, dragged(P, w, h, x, y, ux, uy, p.drag, c), band);
                    out[c][i] = v + ln + gn;
                }
            }
            return { P: out };
        }
    });
})();
