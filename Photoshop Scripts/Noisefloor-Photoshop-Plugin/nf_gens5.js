// Noisefloor: generators, 1.4. Transmission as grit: not pictures of a fax or a radio set, but what sending a
// picture down a wire or through the air does to it. It arrives line by line, so the damage runs along the lines:
// bursts of static, stretches that drop out, echoes of its own edges, lines that slip sideways, a signal that fades
// and fills with noise, and tone that can only be sent as on/off pulses. Lines run across by default; every
// generator can turn them to run down instead. Randomness is keyed to document coordinates, as everywhere else.

(() => {
    const C = (typeof NF_CORE !== "undefined") ? NF_CORE : require("./nf_core.js");
    const GN = (typeof NF_GENS !== "undefined") ? NF_GENS : require("./nf_gens.js");
    if (!GN.helpers || !GN.helpers.clumpAt) { require("./nf_gens2.js"); require("./nf_gens3.js"); }
    const { rnd, srnd, gauss, valueNoise, gaussBlur, luma, clamp } = C;
    const { fbm, ss, lerp, coverT, clumpAt } = GN.helpers;
    const copy = (P) => P.map(a => Float32Array.from(a));
    const R = (g) => GN.register(g);
    const FAM = "Transmission as grit";
    const AXIS = { id: "axis", name: "Lines", choices: [["h", "Run across"], ["v", "Run down"]], def: "h" };
    const fl = Math.floor;

    // line index L and along-line position A for a pixel, in document px
    const LA = (vert, gx, gy) => vert ? [gx, gy] : [gy, gx];
    // the picture at an along-line shift s (px, may be fractional), clamped to the buffer
    function along(P, w, h, x, y, s, vert, c) {
        if (vert) {
            const fy = y - s, y0 = fl(fy), t = fy - y0, a = clamp(y0, 0, h - 1), b = clamp(y0 + 1, 0, h - 1);
            return P[c][a * w + x] * (1 - t) + P[c][b * w + x] * t;
        }
        const fx = x - s, x0 = fl(fx), t = fx - x0, a = clamp(x0, 0, w - 1), b = clamp(x0 + 1, 0, w - 1);
        return P[c][y * w + a] * (1 - t) + P[c][y * w + b] * t;
    }
    // how bursty the trouble is here: the clump field stretched along the lines
    const burstAt = (A, L, sd, clump, size, vert) => vert ? clumpAt(L, A * 0.15, sd, clump, size) : clumpAt(A * 0.15, L, sd, clump, size);

    // ---------------------------------------------------------------- static
    R({
        id: "tx_static", name: "Static grit", family: FAM,
        hint: "Interference arriving in bursts along the lines: short runs where the picture is spattered with specks, each dragged a little along the line, the bursts crowding together in some places and leaving others clean.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.35 },
            { id: "strength", name: "Strength", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "thick", name: "Line thickness (px)", min: 0.5, max: 20, step: 0.1, def: 1 },
            { id: "burst", name: "Burst length (px)", min: 2, max: 2000, step: 1, def: 120 },
            { id: "specks", name: "Specks in a burst", min: 0, max: 1, step: 0.01, def: 0.45 },
            { id: "speckSize", name: "Speck size (px)", min: 0.5, max: 10, step: 0.1, def: 1 },
            { id: "smear", name: "Drag along line (px)", min: 0, max: 60, step: 0.5, def: 4 },
            { id: "hiss", name: "Hiss in a burst", min: 0, max: 1, step: 0.01, def: 0.2 },
            { id: "clump", name: "Clumping", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "clumpSize", name: "Clump size (px)", min: 4, max: 3000, step: 1, def: 200 }
        ],
        options: [AXIS, { id: "tone", name: "Specks", choices: [["both", "Light and dark"], ["light", "Light"], ["dark", "Dark"], ["colour", "Coloured"]], def: "both" }],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, sd = ctx.seed, out = copy(P), vert = p.axis === "v";
            const cellLen = Math.max(2, p.burst * 1.7), sl = Math.max(0.5, p.speckSize), cl = sl + p.smear;
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, [L, A] = LA(vert, x + x0, y + y0), li = fl(L / p.thick);
                // the burst covering this point, if any: one candidate per cell along the line, this cell or the last
                let e = 0;
                const c0 = fl(A / cellLen);
                for (let c = c0 - 1; c <= c0; c++) {
                    const st = c * cellLen + rnd(c, li, sd) * cellLen * 0.5, len = p.burst * (0.4 + 1.2 * rnd(c, li, sd + 1)), t = A - st;
                    if (t < 0 || t > len) continue;
                    if (rnd(c, li, sd + 2) >= p.amount * burstAt(st, L, sd + 7, p.clump, p.clumpSize, vert)) continue;
                    const f = Math.max(1, len * 0.2);
                    e = Math.max(e, ss(0, f, t) * ss(0, f, len - t));
                }
                if (e <= 0) continue;
                const off = rnd(li, 3, sd + 4) * cl * 7, ca = fl((A + off) / cl), cr = fl(L / sl);
                let k = 0, val = [0, 0, 0];
                if (rnd(ca, cr, sd + 5) < p.specks * e) {
                    const pos = (A + off) / cl - ca;
                    k = p.strength * (p.smear > 0 ? 1 - 0.75 * clamp((pos * cl - sl) / Math.max(0.5, p.smear), 0, 1) : 1);
                    const u = rnd(ca, cr, sd + 6);
                    if (p.tone === "light") val = [1, 1, 1];
                    else if (p.tone === "dark") val = [0, 0, 0];
                    else if (p.tone === "both") { const v = u < 0.5 ? 0.05 : 0.97; val = [v, v, v]; }
                    else { const hh = u * 6, j = fl(hh) % 6, f = hh - fl(hh); val = [[1, f, 0], [1 - f, 1, 0], [0, 1, f], [0, 1 - f, 1], [f, 0, 1], [1, 0, 1 - f]][j]; }
                }
                const hs = p.hiss * e * p.strength * 0.25 * gauss(x + x0, y + y0, sd + 8);
                for (let c = 0; c < 3; c++) out[c][i] = clamp(lerp(P[c][i], val[c], k) + hs, 0, 1);
            }
            return { P: out };
        }
    });

    // ---------------------------------------------------------------- dropout
    R({
        id: "tx_dropout", name: "Dropout grit", family: FAM,
        hint: "Stretches of line where the signal was lost: the picture there is replaced by the line before it, by a streak of the last good value, or by blank paper or black. Ragged ends break the stretches up into grit instead of clean bars.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.2 },
            { id: "thick", name: "Line thickness (px)", min: 0.5, max: 40, step: 0.1, def: 2 },
            { id: "length", name: "Dropout length (px)", min: 2, max: 500, step: 1, def: 60 },
            { id: "ragged", name: "Ragged ends", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "clump", name: "Clumping", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "clumpSize", name: "Clump size (px)", min: 4, max: 3000, step: 1, def: 150 }
        ],
        options: [AXIS, { id: "fill", name: "Lost picture becomes", choices: [["hold", "The line before"], ["streak", "A streak of the last value"], ["white", "White"], ["black", "Black"], ["grey", "Grey"]], def: "hold" }],
        margin: p => p.fill === "streak" ? Math.ceil(p.length * 1.7) + 4 : Math.ceil(p.thick) + 3,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, sd = ctx.seed, out = copy(P), vert = p.axis === "v";
            const cellLen = Math.max(2, p.length * 1.7), flat = { white: 0.97, black: 0.03, grey: 0.5 }[p.fill];
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0, [L, A] = LA(vert, gx, gy), li = fl(L / p.thick);
                let hit = 0, st = 0;
                const c0 = fl(A / cellLen);
                for (let c = c0 - 1; c <= c0 && !hit; c++) {
                    const s0 = c * cellLen + rnd(c, li, sd) * cellLen * 0.5, len = p.length * (0.3 + 1.3 * rnd(c, li, sd + 1)), t = A - s0;
                    if (t < 0 || t > len) continue;
                    if (rnd(c, li, sd + 2) >= p.amount * 1.4 * burstAt(s0, L, sd + 7, p.clump, p.clumpSize, vert)) continue;
                    const r = len * 0.3 * p.ragged;
                    const keep = r > 0.5 ? ss(0, r, t) * ss(0, r, len - t) : 1;
                    if (keep >= 1 || rnd(gx, gy, sd + 3) < keep) { hit = 1; st = s0; }
                }
                if (!hit) continue;
                for (let c = 0; c < 3; c++) {
                    let v;
                    if (flat != null) v = flat;
                    else if (p.fill === "hold") { // the last row of the line before
                        const back = L - li * p.thick + 1;
                        const xx = vert ? clamp(Math.round(x - back), 0, w - 1) : x, yy = vert ? y : clamp(Math.round(y - back), 0, h - 1);
                        v = P[c][yy * w + xx];
                    } else { // the value where the dropout began
                        const back = A - fl(st) + 1;
                        const xx = vert ? x : clamp(Math.round(x - back), 0, w - 1), yy = vert ? clamp(Math.round(y - back), 0, h - 1) : y;
                        v = P[c][yy * w + xx];
                    }
                    out[c][i] = v;
                }
            }
            return { P: out };
        }
    });

    // ---------------------------------------------------------------- echo
    R({
        id: "tx_ghost", name: "Echo grit", family: FAM,
        hint: "The signal arriving twice: faint copies of the picture's own edges trail along the lines behind it. Break-up lets the echo through only in grains, so it reads as a gritty doubling instead of a clean ghost.",
        params: [
            { id: "amount", name: "Echo strength", min: 0, max: 1, step: 0.01, def: 0.4 },
            { id: "offset", name: "Delay (px)", min: 1, max: 120, step: 0.5, def: 10 },
            { id: "echoes", name: "Echoes", min: 1, max: 3, step: 1, def: 2 },
            { id: "spacing", name: "Spacing of later echoes", min: 0.5, max: 2.5, step: 0.05, def: 1 },
            { id: "breakup", name: "Break-up", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "grainSize", name: "Grain size (px)", min: 0.5, max: 20, step: 0.1, def: 1.2 },
            { id: "soften", name: "Softening (px)", min: 0, max: 10, step: 0.1, def: 1 }
        ],
        options: [AXIS, { id: "pol", name: "Echo", choices: [["pos", "Same way round"], ["neg", "Reversed"], ["mixed", "Alternating"]], def: "pos" }],
        margin: p => Math.ceil(p.offset * (1 + (p.echoes - 1) * p.spacing)) + Math.ceil(p.soften * 3) + 3,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P), vert = p.axis === "v";
            const Pb = p.soften > 0.3 ? [0, 1, 2].map(c => gaussBlur(P[c], w, h, p.soften)) : P;
            const E = [];
            for (let k = 0; k < p.echoes; k++) {
                const sign = p.pol === "neg" ? -1 : (p.pol === "mixed" ? (k % 2 ? -1 : 1) : 1);
                E.push([p.offset * (1 + k * p.spacing), sign * p.amount * Math.pow(0.6, k)]);
            }
            const gs = Math.max(0.5, p.grainSize), bt = p.breakup * 0.85;
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0;
                let gate = 1;
                if (bt > 0) {
                    const u = gs <= 1 ? rnd(gx, gy, sd) : rnd(fl(gx / gs), fl(gy / gs), sd);
                    const patch = (fbm(gx / 200, gy / 200, sd + 3, 3, 0.5) - 0.485) * 0.6;
                    gate = ss(bt - 0.04, bt + 0.04, u + patch * p.breakup);
                }
                if (gate <= 0) continue;
                for (let c = 0; c < 3; c++) {
                    let d = 0;
                    for (const [off, a] of E) d += a * (along(Pb, w, h, x, y, off, vert, c) - Pb[c][i]);
                    out[c][i] = clamp(P[c][i] + d * gate, 0, 1);
                }
            }
            return { P: out };
        }
    });

    // ---------------------------------------------------------------- jitter
    R({
        id: "tx_jitter", name: "Line slip grit", family: FAM,
        hint: "Each line arriving a little early or late, so it slips sideways along itself: edges turn ragged and fine detail frays. Drift makes neighbouring lines slip together; bursts gather the trouble into patches.",
        params: [
            { id: "amount", name: "Slip (px)", min: 0, max: 80, step: 0.1, def: 2.5 },
            { id: "thick", name: "Line thickness (px)", min: 0.5, max: 40, step: 0.1, def: 1 },
            { id: "drift", name: "Drift", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "driftSize", name: "Drift size (px)", min: 2, max: 2000, step: 1, def: 40 },
            { id: "burst", name: "Bursts", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "burstSize", name: "Burst size (px)", min: 4, max: 3000, step: 1, def: 150 },
            { id: "fine", name: "Fine fray", min: 0, max: 1, step: 0.01, def: 0.2 }
        ],
        options: [AXIS],
        margin: p => Math.ceil(p.amount * 2.6 + p.fine * 2) + 3,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, sd = ctx.seed, out = copy(P), vert = p.axis === "v", cap = p.amount * 2.5;
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = x + x0, gy = y + y0, [L, A] = LA(vert, gx, gy), li = fl(L / p.thick);
                const b = vert ? clumpAt(li * p.thick, A / 8, sd + 7, p.burst, p.burstSize) : clumpAt(A / 8, li * p.thick, sd + 7, p.burst, p.burstSize);
                let s = p.amount * ((1 - p.drift) * 0.6 * gauss(li, 0, sd) + p.drift * 0.6 * valueNoise(li * p.thick / p.driftSize, 0.5, sd + 1)) * b;
                s = clamp(s, -cap, cap) + p.fine * 1.5 * srnd(gx, gy, sd + 2);
                for (let c = 0; c < 3; c++) out[c][i] = along(P, w, h, x, y, s, vert, c);
            }
            return { P: out };
        }
    });

    // ---------------------------------------------------------------- fading signal
    R({
        id: "tx_fade", name: "Fading signal grit", family: FAM,
        hint: "A weak signal that comes and goes: in long drifting bands the picture loses its contrast and fills with noise streaked along the lines, while elsewhere it comes through almost clean.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.45 },
            { id: "depth", name: "Depth of fade", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "noise", name: "Noise", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "bandSize", name: "Band size (px)", min: 2, max: 3000, step: 1, def: 120 },
            { id: "stretch", name: "Band stretch", min: 1, max: 50, step: 0.5, def: 8 },
            { id: "grainSize", name: "Grain size (px)", min: 0.5, max: 20, step: 0.1, def: 1 },
            { id: "streak", name: "Streak length (px)", min: 0, max: 200, step: 0.5, def: 6 },
            { id: "level", name: "Fades towards", min: 0, max: 1, step: 0.01, def: 0.5 }
        ],
        options: [AXIS, { id: "colour", name: "Noise", choices: [["mono", "Mono"], ["colour", "Colour"]], def: "mono" }],
        margin: p => 2,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, sd = ctx.seed, out = copy(P), vert = p.axis === "v";
            const t = coverT(p.amount, 0.2), gs = Math.max(0.5, p.grainSize), sl = gs + p.streak;
            const noiseAt = (A, L, s) => {
                const r = fl(L / gs), a = A / sl, a0 = fl(a), f = a - a0, u = f * f * (3 - 2 * f);
                return gauss(a0, r, s) * (1 - u) + gauss(a0 + 1, r, s) * u;
            };
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, [L, A] = LA(vert, x + x0, y + y0);
                const v = fbm(A / (p.bandSize * p.stretch), L / p.bandSize, sd, 4, 0.55);
                const loss = ss(t - 0.1, t + 0.15, v);
                if (loss <= 0) continue;
                const nm = noiseAt(A, L, sd + 3);
                for (let c = 0; c < 3; c++) {
                    const nz = p.colour === "colour" ? 0.6 * nm + 0.8 * noiseAt(A, L, sd + 11 + c * 5) : nm;
                    out[c][i] = clamp(lerp(P[c][i], p.level, loss * p.depth) + p.noise * loss * 0.22 * nz, 0, 1);
                }
            }
            return { P: out };
        }
    });

    // ---------------------------------------------------------------- keyed pulses
    R({
        id: "tx_keyed", name: "Keyed pulse grit", family: FAM,
        hint: "Tone that can only be sent as on and off, the way telegraph-printed and early facsimile pictures were: each line becomes a broken run of pulses, more of them where the picture is dark, so tone turns into dashes of every length, with a little timing wobble and a gap between lines.",
        params: [
            { id: "amount", name: "Amount", min: 0, max: 1, step: 0.01, def: 0.6 },
            { id: "lineH", name: "Line height (px)", min: 1, max: 60, step: 0.5, def: 5 },
            { id: "gap", name: "Gap between lines", min: 0, max: 0.9, step: 0.01, def: 0.25 },
            { id: "dash", name: "Pulse length (px)", min: 1, max: 200, step: 0.5, def: 4 },
            { id: "threshold", name: "Threshold", min: 0, max: 1, step: 0.01, def: 0.5 },
            { id: "jitter", name: "Timing wobble", min: 0, max: 1, step: 0.01, def: 0.3 },
            { id: "bleed", name: "Edge softness (px)", min: 0, max: 5, step: 0.05, def: 0.6 },
            { id: "paper", name: "Paper brightness", min: 0, max: 1, step: 0.01, def: 0.94 }
        ],
        options: [AXIS, { id: "ink", name: "Pulses", choices: [["picture", "In the picture's colours"], ["black", "Black on paper"]], def: "picture" }],
        margin: p => Math.ceil(p.dash * 2.5 + p.lineH + p.bleed * 2) + 3,
        run(ctx, p) {
            const { w, h, x0, y0, P } = ctx, n = w * h, sd = ctx.seed, out = copy(P), vert = p.axis === "v";
            const Lm = new Float32Array(n); for (let i = 0; i < n; i++) Lm[i] = luma(P[0][i], P[1][i], P[2][i]);
            const band = p.lineH * (1 - p.gap), bl = Math.max(0.3, p.bleed), sh = 0.5 - p.threshold, sl = p.dash;
            const at = (A, L) => { // document coords -> buffer index, clamped
                const gx = vert ? L : A, gy = vert ? A : L;
                return clamp(Math.round(gy - y0), 0, h - 1) * w + clamp(Math.round(gx - x0), 0, w - 1);
            };
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, [L, A] = LA(vert, x + x0, y + y0), li = fl(L / p.lineH), pl = L - li * p.lineH;
                const off = rnd(li, 1, sd) * sl, lc = li * p.lineH + band * 0.5, c0 = fl((A + off) / sl);
                const bnd = (c) => c * sl - off + p.jitter * 0.3 * sl * srnd(c, li, sd + 3);
                // a pulse is sent in a slot with a chance set by how dark the picture is there; neighbouring pulses join up
                let cov = 0;
                for (let c = c0 - 1; c <= c0 + 1; c++) {
                    const b0 = bnd(c), b1 = bnd(c + 1);
                    const box = ss(-bl, bl, A - b0) * ss(-bl, bl, b1 - A);
                    if (box <= 0) continue;
                    const m = (Lm[at(b0 + sl * 0.2, lc)] + Lm[at((b0 + b1) * 0.5, lc)] + Lm[at(b1 - sl * 0.2, lc)]) / 3;
                    const f = clamp(1 - m + sh, 0, 1);
                    if (rnd(c, li, sd + 2) < f) cov += box;
                }
                cov = Math.min(1, cov) * ss(-bl, bl, band - pl);
                const pap = p.paper;
                for (let c = 0; c < 3; c++) {
                    const ink = p.ink === "black" ? 0.06 : P[c][i] * 0.35, bg = p.ink === "black" ? pap : lerp(P[c][i], pap, 0.75);
                    out[c][i] = lerp(P[c][i], lerp(bg, ink, cov), p.amount);
                }
            }
            return { P: out };
        }
    });
})();
