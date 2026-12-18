// Noisefloor — engine: targeting (where the grit goes), the rack (generators in series) and the final mix.
// Works on one buffer at a time: a strip of the document with a margin round it, or a preview crop.

const NF_ENGINE = (() => {
    const C = (typeof NF_CORE !== "undefined") ? NF_CORE : require("./nf_core.js");
    const GN = (typeof NF_GENS !== "undefined") ? NF_GENS : require("./nf_gens.js");
    const { clamp, luma, rgb2hsl, gaussBlur, slideMax, toneWeight } = C;

    const MAX_MARGIN = 900;

    function stageParams(sg) { const g = GN.byId[sg.gen]; return Object.assign(GN.defaults(g), sg.params || {}); }
    function margin(chain, target) {
        let m = 0;
        for (const sg of chain) if (sg.enabled !== false && GN.byId[sg.gen]) m += GN.byId[sg.gen].margin(stageParams(sg));
        if (target) {
            m += Math.ceil((target.feather || 0) * 2.5);
            if (target.contain === "spill") m += Math.ceil((target.spill || 0) * 1.7);
            if (target.edges > 0) m += Math.ceil((target.edgeRadius || 2) * 3);
        }
        return Math.min(MAX_MARGIN, m + 4);
    }

    // soft step: 0 below lo-soft, 1 between lo and hi, 0 above hi+soft
    function band(v, lo, hi, soft) { if (v < lo) return soft > 0 ? clamp(1 - (lo - v) / soft, 0, 1) : 0; if (v > hi) return soft > 0 ? clamp(1 - (v - hi) / soft, 0, 1) : 0; return 1; }

    // Where the grit starts: area x colour band x edges, inverted if asked. Returns null for "everywhere".
    function baseMask(buf, target) {
        const { w, h, P } = buf, n = w * h;
        const bandOn = target.band && target.band.on, edgesOn = target.edges > 0;
        if (!buf.area && !bandOn && !edgesOn && !target.invert) return null;
        const m = new Float32Array(n);
        if (buf.area) m.set(buf.area); else m.fill(1);
        if (bandOn) {
            const b = target.band, soft = b.soft;
            for (let i = 0; i < n; i++) {
                if (m[i] <= 0) continue;
                const [hh, s, l] = rgb2hsl(P[0][i], P[1][i], P[2][i]);
                let k = band(s, b.satLo, b.satHi, soft) * band(l, b.litLo, b.litHi, soft);
                if (b.hueWidth < 360) {
                    let d = Math.abs(hh - b.hue) % 360; if (d > 180) d = 360 - d;
                    const hw = b.hueWidth / 2, hs = soft * 180;
                    k *= d <= hw ? 1 : (hs > 0 ? clamp(1 - (d - hw) / hs, 0, 1) : 0);
                    k *= clamp(s * 8, 0, 1); // greys have no hue
                }
                m[i] *= k;
            }
        }
        if (edgesOn) {
            const L = new Float32Array(n); for (let i = 0; i < n; i++) L[i] = luma(P[0][i], P[1][i], P[2][i]);
            const r = target.edgeRadius || 2, b = gaussBlur(L, w, h, r * 0.7);
            const e = new Float32Array(n);
            for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
                const i = y * w + x, gx = b[y * w + Math.min(w - 1, x + 1)] - b[y * w + Math.max(0, x - 1)], gy = b[Math.min(h - 1, y + 1) * w + x] - b[Math.max(0, y - 1) * w + x];
                e[i] = clamp(Math.sqrt(gx * gx + gy * gy) * 6 * r, 0, 1);
            }
            const eb = gaussBlur(e, w, h, r);
            for (let i = 0; i < n; i++) m[i] *= 1 - target.edges + target.edges * clamp(eb[i] * 1.5, 0, 1);
        }
        if (target.invert) for (let i = 0; i < n; i++) m[i] = 1 - m[i];
        return m;
    }

    // Final weight: feathered (bounded) or grown and softened (spill)
    function finalWeight(base, buf, target) {
        if (!base) return null;
        const { w, h } = buf;
        let m = base;
        if (target.contain === "spill" && target.spill > 0) {
            m = slideMax(m, w, h, Math.round(target.spill * 0.6), false);
            m = gaussBlur(m, w, h, target.spill * 0.4);
        }
        if (target.feather > 0.3) m = gaussBlur(m, w, h, target.feather);
        return m;
    }

    // One stage: run the generator, then the shared controls (mix, tone, colour mode)
    function runStage(buf, sg, mask) {
        const g = GN.byId[sg.gen], p = stageParams(sg), n = buf.w * buf.h;
        const r = g.run({ w: buf.w, h: buf.h, x0: buf.x0, y0: buf.y0, P: buf.P, mask, seed: (sg.seed | 0) * 7919 + 17, docW: buf.docW || (buf.x0 + buf.w), docH: buf.docH || (buf.y0 + buf.h), depth: buf.depth || null }, p);
        const Q = r.P, P = buf.P, mix = sg.mix == null ? 1 : sg.mix;
        const sh = sg.shadows == null ? 1 : sg.shadows, md = sg.mids == null ? 1 : sg.mids, hl = sg.highs == null ? 1 : sg.highs;
        const toneOn = !(sh === 1 && md === 1 && hl === 1), cm = sg.colourMode || "keep";
        if (mix !== 1 || toneOn || cm !== "keep") {
            for (let i = 0; i < n; i++) {
                let k = mix;
                if (toneOn) k *= toneWeight(luma(P[0][i], P[1][i], P[2][i]), sh, md, hl);
                let d0 = Q[0][i] - P[0][i], d1 = Q[1][i] - P[1][i], d2 = Q[2][i] - P[2][i];
                if (cm === "mono") { const dl = luma(d0, d1, d2); d0 = d1 = d2 = dl; }
                else if (cm === "chroma") { const dl = luma(d0, d1, d2); d0 -= dl; d1 -= dl; d2 -= dl; }
                Q[0][i] = P[0][i] + d0 * k; Q[1][i] = P[1][i] + d1 * k; Q[2][i] = P[2][i] + d2 * k;
                Q[3][i] = P[3][i] + (Q[3][i] - P[3][i]) * Math.min(1, k);
            }
        }
        return { P: Q, reach: r.reach };
    }

    // Run the whole rack on a buffer { w, h, x0, y0, P:[r,g,b,a], area }. Returns { P (processed), w (weight or null), stages }
    function run(buf, chain, target) {
        const base = baseMask(buf, target);
        let reach = null;
        const extra = { docW: buf.docW, docH: buf.docH, depth: buf.depth };
        let cur = Object.assign({ w: buf.w, h: buf.h, x0: buf.x0, y0: buf.y0, P: buf.P }, extra);
        const stages = [];
        for (const sg of chain) {
            if (sg.enabled === false || !GN.byId[sg.gen]) continue;
            const t0 = Date.now();
            const r = runStage(cur, sg, target.contain === "spill" ? (reach || base) : null);
            if (r.reach && target.contain === "spill") reach = r.reach;
            cur = Object.assign({ w: buf.w, h: buf.h, x0: buf.x0, y0: buf.y0, P: r.P }, extra);
            stages.push({ name: GN.byId[sg.gen].name, ms: Date.now() - t0 });
        }
        let wgt = finalWeight(base, buf, target);
        if (wgt && reach) for (let i = 0; i < wgt.length; i++) wgt[i] = Math.max(wgt[i], reach[i]);
        return { P: cur.P, w: wgt, stages };
    }

    // Mix the processed picture back over the original. Output kinds:
    //  "full": the processed picture, weighted (alpha = original alpha mixed)
    //  "grit": a neutral-grey Linear Light layer holding only the change: 0.5 + delta/2
    function compose(orig, proc, wgt, n, kind) {
        const out = [new Float32Array(n), new Float32Array(n), new Float32Array(n), new Float32Array(n)];
        for (let i = 0; i < n; i++) {
            const k = wgt ? wgt[i] : 1;
            if (kind === "grit") {
                for (let c = 0; c < 3; c++) out[c][i] = clamp(0.5 + (clamp(proc[c][i], 0, 1) - orig[c][i]) * k / 2, 0, 1);
                out[3][i] = 1;
            } else {
                for (let c = 0; c < 4; c++) out[c][i] = clamp(orig[c][i] + (proc[c][i] - orig[c][i]) * k, 0, 1);
            }
        }
        return out;
    }

    return { run, compose, margin, stageParams, baseMask, finalWeight };
})();
if (typeof module !== "undefined") module.exports = NF_ENGINE;
