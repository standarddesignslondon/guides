// Noisefloor — panel logic (UXP). A rack of grit, grain and noise generators run in series, aimed by a target
// (whole image, selection, layer contents, colour band, edges; bounded or spill), written to a new layer.
// Rendering follows the FilmLook / VideoLook / Pixachron convention: read pixels with the imaging API, process in
// JS, write a new layer, one undo step. Full renders go in strips with a margin, so big documents fit in memory;
// every random value is keyed to document coordinates, so strips join without seams.

const { app, core, action, imaging, constants } = require("photoshop");
const batchPlay = action.batchPlay;

function $(id) { return document.getElementById(id); }
function clamp(v, lo, hi) { return v < lo ? lo : (v > hi ? hi : v); }
function deep(o) { return JSON.parse(JSON.stringify(o)); }
function setStatus(msg, isErr) { const el = $("status"); el.textContent = msg; el.className = isErr ? "err" : ""; }

// ------------------------------------------------------------------ state

const MAX_STAGES = 8;
const BASE_STAGE = { gen: "silver", params: {}, seed: 1, enabled: true, mix: 1, shadows: 1, mids: 1, highs: 1, colourMode: "keep" };
const BASE = {
    preset: "", modified: false, wild: 0.5,
    stages: [deep(BASE_STAGE)], stage: 0,
    target: { area: "whole", band: { on: false, hue: 30, hueWidth: 60, satLo: 0.1, satHi: 1, litLo: 0, litHi: 1, soft: 0.1 }, edges: 0, edgeRadius: 2, contain: "bounded", spill: 20, feather: 1, invert: false },
    output: { source: "merged", kind: "full", clip: true, strength: 100, proxy: 1024 },
    open: { secRack: true, secGen: true, secStage: false, secTarget: true, secOutput: false }
};
let st = deep(BASE);
let lastResult = null; // { docID, layerID, mode }
let userPresets = {};

function cur() { if (!st.stages.length) st.stages.push(deep(BASE_STAGE)); st.stage = clamp(st.stage | 0, 0, st.stages.length - 1); return st.stages[st.stage]; }
function genOf(sg) { return NF_GENS.byId[sg.gen] || NF_GENS.LIST[0]; }
function paramsOf(sg) { const g = genOf(sg); if (!sg.params[g.id]) sg.params[g.id] = NF_GENS.defaults(g); return Object.assign(NF_GENS.defaults(g), sg.params[g.id]); }
// a preset stage (params flat for its generator) -> a panel stage (params keyed by generator)
function toStage(src) {
    const sg = deep(BASE_STAGE);
    if (!src) return sg;
    for (const k of ["gen", "seed", "enabled", "mix", "shadows", "mids", "highs", "colourMode"]) if (src[k] != null) sg[k] = deep(src[k]);
    if (!NF_GENS.byId[sg.gen]) sg.gen = BASE_STAGE.gen;
    if (src.params) {
        const keyed = Object.keys(src.params).some(k => NF_GENS.byId[k]);
        if (keyed) sg.params = deep(src.params);
        else sg.params[sg.gen] = Object.assign(NF_GENS.defaults(genOf(sg)), src.params);
    }
    return sg;
}
function mergeInto(base, src) { if (!src || typeof src !== "object") return base; for (const k of Object.keys(base)) { if (src[k] === undefined) continue; if (base[k] && typeof base[k] === "object" && !Array.isArray(base[k])) mergeInto(base[k], src[k]); else base[k] = src[k]; } return base; }

function saveState() { try { localStorage.setItem("noisefloor.state", JSON.stringify(st)); localStorage.setItem("noisefloor.user", JSON.stringify(userPresets)); } catch (e) {} }
function loadState() {
    try {
        const s = JSON.parse(localStorage.getItem("noisefloor.state") || "null");
        if (s) {
            st = deep(BASE);
            st.preset = s.preset || ""; st.modified = !!s.modified; st.stage = s.stage | 0; if (typeof s.wild === "number") st.wild = clamp(s.wild, 0, 1);
            mergeInto(st.target, s.target); mergeInto(st.output, s.output); mergeInto(st.open, s.open);
            if (Array.isArray(s.stages) && s.stages.length) st.stages = s.stages.map(toStage);
        }
        userPresets = JSON.parse(localStorage.getItem("noisefloor.user") || "{}") || {};
    } catch (e) { st = deep(BASE); userPresets = {}; }
    cur();
}

// ------------------------------------------------------------------ UI: sliders

// UXP range sliders only behave with integer min/max/step, so every slider runs on an integer track
// and is converted to and from the real value. Text boxes beside them take typed values.
const SLN = 1000;
function sliderDef(q) {
    const wide = q.min > 0 && q.max / q.min > 50;
    const curve = q.curve || (wide ? 2.5 : 1);
    const steps = curve === 1 ? Math.round((q.max - q.min) / q.step) : SLN;
    return { min: q.min, max: q.max, step: q.step, curve, steps: Math.max(1, Math.min(steps, 4000)), tmax: q.tmax == null ? q.max : q.tmax };
}
function posToVal(d, p) { const f = d.curve === 1 ? p / d.steps : Math.pow(p / d.steps, d.curve); const v = d.min + (d.max - d.min) * f; return +(Math.round(v / d.step) * d.step).toFixed(4); }
function valToPos(d, v) { const f = (clamp(v, d.min, d.max) - d.min) / (d.max - d.min); return Math.round((d.curve === 1 ? f : Math.pow(f, 1 / d.curve)) * d.steps); }
function fmt(v, d) { const dec = d.step >= 1 ? 0 : (d.step >= 0.1 ? 1 : (d.step >= 0.01 ? 2 : 3)); return (+v).toFixed(dec); }
function bindPair(r, n, get, set, scale, q, onChange) {
    const d = sliderDef(q);
    r.min = "0"; r.max = "" + d.steps; r.step = "1";
    const show = () => { const v = get() * scale; r.value = "" + valToPos(d, v); n.value = fmt(v, d); };
    const fromSlider = () => { const v = posToVal(d, parseInt(r.value, 10)); set(v / scale); n.value = fmt(v, d); onChange(); };
    r.addEventListener("input", fromSlider); r.addEventListener("change", fromSlider);
    n.addEventListener("change", () => { const v = parseFloat(n.value); if (!isNaN(v)) { const c = clamp(v, d.min, d.tmax); set(c / scale); r.value = "" + valToPos(d, c); n.value = fmt(c, d); onChange(); } else show(); });
    return show;
}

const T = () => st.target, B = () => st.target.band, O = () => st.output;
const PAIRS = [
    ["mix", () => cur().mix, v => cur().mix = v, 100, { min: 0, max: 200, step: 1 }],
    ["shadows", () => cur().shadows, v => cur().shadows = v, 1, { min: 0, max: 1, step: 0.01 }],
    ["mids", () => cur().mids, v => cur().mids = v, 1, { min: 0, max: 1, step: 0.01 }],
    ["highs", () => cur().highs, v => cur().highs = v, 1, { min: 0, max: 1, step: 0.01 }],
    ["hue", () => B().hue, v => B().hue = v, 1, { min: 0, max: 359, step: 1 }],
    ["hueWidth", () => B().hueWidth, v => B().hueWidth = v, 1, { min: 5, max: 360, step: 1 }],
    ["satLo", () => B().satLo, v => B().satLo = v, 100, { min: 0, max: 100, step: 1 }],
    ["satHi", () => B().satHi, v => B().satHi = v, 100, { min: 0, max: 100, step: 1 }],
    ["litLo", () => B().litLo, v => B().litLo = v, 100, { min: 0, max: 100, step: 1 }],
    ["litHi", () => B().litHi, v => B().litHi = v, 100, { min: 0, max: 100, step: 1 }],
    ["bandSoft", () => B().soft, v => B().soft = v, 1, { min: 0, max: 0.5, step: 0.01 }],
    ["edges", () => T().edges, v => T().edges = v, 1, { min: 0, max: 1, step: 0.01 }],
    ["edgeRadius", () => T().edgeRadius, v => T().edgeRadius = v, 1, { min: 0.5, max: 30, step: 0.5 }],
    ["spill", () => T().spill, v => T().spill = v, 1, { min: 0, max: 300, step: 1 }],
    ["feather", () => T().feather, v => T().feather = v, 1, { min: 0, max: 100, step: 0.5 }],
    ["strength", () => O().strength, v => O().strength = v, 1, { min: 0, max: 100, step: 1 }],
    ["wild", () => st.wild, v => st.wild = v, 100, { min: 0, max: 100, step: 1 }],
    ["proxy", () => O().proxy, v => O().proxy = v, 1, { min: 256, max: 3000, step: 64, tmax: 8192 }]
];
const CHECKS = [
    ["stageOn", () => cur().enabled !== false, v => cur().enabled = v],
    ["bandOn", () => B().on, v => B().on = v], ["invert", () => T().invert, v => T().invert = v], ["clip", () => O().clip, v => O().clip = v]
];
const SELECTS = [
    ["gen", () => cur().gen, v => cur().gen = v], ["colourMode", () => cur().colourMode, v => cur().colourMode = v],
    ["area", () => T().area, v => T().area = v], ["contain", () => T().contain, v => T().contain = v],
    ["source", () => O().source, v => O().source = v], ["kind", () => O().kind, v => O().kind = v]
];

const showers = [];
function touched() { st.modified = true; $("presetMod").textContent = st.preset ? "modified" : ""; drawTabs(); saveState(); }

function buildStaticUI() {
    for (const [id, get, set, scale, q] of PAIRS) showers.push(bindPair($(id), $(id + "N"), get, set, scale, q, () => { if (id === "wild") { saveState(); return; } touched(); if (id === "strength") liveOpacity(); }));
    for (const [id, get, set] of CHECKS) { const el = $(id); el.addEventListener("change", () => { set(el.checked); refreshVisibility(); touched(); }); showers.push(() => { el.checked = !!get(); }); }
    for (const [id, get, set] of SELECTS) { const el = $(id); el.addEventListener("change", () => { if (el.value.indexOf("__sep") === 0) { el.value = get(); return; } set(el.value); if (id === "gen") buildGenUI(); refreshVisibility(); touched(); }); showers.push(() => { el.value = get(); }); }
    const seed = $("seed"); seed.addEventListener("change", () => { cur().seed = Math.max(1, parseInt(seed.value, 10) || 1); seed.value = "" + cur().seed; touched(); }); showers.push(() => { seed.value = "" + cur().seed; });
    $("reseed").addEventListener("click", () => { cur().seed = 1 + Math.floor(Math.random() * 999998); seed.value = "" + cur().seed; touched(); });

    const gs = $("gen");
    for (const fam of NF_GENS.FAMILIES) {
        const sep = document.createElement("option"); sep.value = "__sep" + fam; sep.textContent = "— " + fam + " —"; gs.appendChild(sep);
        for (const g of NF_GENS.LIST.filter(x => x.family === fam)) { const o = document.createElement("option"); o.value = g.id; o.textContent = g.name; gs.appendChild(o); }
    }
    for (const sec of document.querySelectorAll(".sec")) {
        const h = sec.querySelector("h2");
        h.addEventListener("click", () => { st.open[sec.id] = !st.open[sec.id]; applyOpen(); saveState(); });
    }
    $("stageAdd").addEventListener("click", () => { if (st.stages.length >= MAX_STAGES) { setStatus("Up to " + MAX_STAGES + " generators.", true); return; } st.stages.splice(st.stage + 1, 0, deep(BASE_STAGE)); st.stage++; showAll(); touched(); });
    $("stageDup").addEventListener("click", () => { if (st.stages.length >= MAX_STAGES) { setStatus("Up to " + MAX_STAGES + " generators.", true); return; } st.stages.splice(st.stage + 1, 0, deep(cur())); st.stage++; showAll(); touched(); });
    $("stageDel").addEventListener("click", () => { if (st.stages.length <= 1) st.stages = [deep(BASE_STAGE)]; else st.stages.splice(st.stage, 1); st.stage = clamp(st.stage, 0, st.stages.length - 1); showAll(); touched(); });
    $("stageLeft").addEventListener("click", () => { const i = st.stage; if (i > 0) { const t = st.stages[i - 1]; st.stages[i - 1] = st.stages[i]; st.stages[i] = t; st.stage--; showAll(); touched(); } });
    $("stageRight").addEventListener("click", () => { const i = st.stage; if (i < st.stages.length - 1) { const t = st.stages[i + 1]; st.stages[i + 1] = st.stages[i]; st.stages[i] = t; st.stage++; showAll(); touched(); } });
}
function stageLabel(sg) { return genOf(sg).name.replace(/ \(.*\)$/, ""); }
function drawTabs() {
    const box = $("stageTabs"); box.innerHTML = "";
    st.stages.forEach((sg, i) => {
        const b = document.createElement("button"); b.className = "tab" + (i === st.stage ? " on" : "") + (sg.enabled === false ? " off" : "");
        b.textContent = (i + 1) + "  " + stageLabel(sg);
        b.addEventListener("click", () => { st.stage = i; showAll(); saveState(); });
        box.appendChild(b);
    });
    const tag = st.stages.length > 1 ? "(" + (st.stage + 1) + " of " + st.stages.length + ")" : "";
    $("stgGen").textContent = tag; $("stgStage").textContent = tag;
}
function applyOpen() { for (const sec of document.querySelectorAll(".sec")) { const open = st.open[sec.id] !== false; sec.classList.toggle("closed", !open); sec.querySelector(".tw").textContent = open ? "▾" : "▸"; } }
function rowOf(id) { const el = $(id); return el ? el.closest(".row") : null; }
function refreshVisibility() {
    $("bandRows").style.display = B().on ? "" : "none";
    rowOf("edgeRadius").style.display = T().edges > 0 ? "" : "none";
    rowOf("spill").style.display = T().contain === "spill" ? "" : "none";
    rowOf("clip").style.display = O().kind === "grit" ? "" : "none";
    $("genNote").textContent = genOf(cur()).hint;
}

// Generator parameter rows come from the generator's definition
function buildGenUI() {
    const box = $("genParams"); box.innerHTML = "";
    const sg = cur(), g = genOf(sg), prm = paramsOf(sg); sg.params[g.id] = prm;
    for (const o of (g.options || [])) {
        const row = document.createElement("div"); row.className = "row";
        const lab = document.createElement("label"); lab.textContent = o.name;
        const sel = document.createElement("select");
        for (const [v, t] of o.choices) { const op = document.createElement("option"); op.value = v; op.textContent = t; sel.appendChild(op); }
        sel.value = prm[o.id] == null ? o.choices[0][0] : prm[o.id];
        sel.addEventListener("change", () => { prm[o.id] = sel.value; touched(); });
        row.appendChild(lab); row.appendChild(sel); box.appendChild(row);
    }
    for (const q of g.params) {
        const row = document.createElement("div"); row.className = "row";
        const lab = document.createElement("label"); lab.textContent = q.name; if (q.hint) lab.title = q.hint;
        const r = document.createElement("input"); r.type = "range";
        const n = document.createElement("input"); n.type = "text";
        row.appendChild(lab); row.appendChild(r); row.appendChild(n); box.appendChild(row);
        bindPair(r, n, () => prm[q.id], v => { prm[q.id] = v; }, 1, q, touched)();
        if (q.hint) { const h = document.createElement("div"); h.className = "hint"; h.textContent = q.hint; box.appendChild(h); }
    }
}
function showAll() { cur(); for (const f of showers) f(); buildGenUI(); refreshVisibility(); applyOpen(); drawTabs(); $("presetMod").textContent = st.modified && st.preset ? "modified" : ""; }

// ------------------------------------------------------------------ presets

function rebuildPresetMenu() {
    const sel = $("preset"); sel.innerHTML = "";
    const add = (v, t) => { const o = document.createElement("option"); o.value = v; o.textContent = t; sel.appendChild(o); };
    add("", "— choose a starting point —");
    let group = "";
    for (const p of NF_PRESETS) { if (p.group !== group) { group = p.group; add("__sep" + group, "— " + group + " —"); } add(p.id, p.title); }
    const names = Object.keys(userPresets).sort((a, b) => a.localeCompare(b));
    if (names.length) { add("__sepuser", "— your presets —"); for (const nm of names) add("user:" + nm, nm); }
    sel.value = st.preset || "";
}
function applyPreset(id) {
    let stages = null, note = "", target = null;
    if (id.indexOf("user:") === 0) { const u = userPresets[id.slice(5)]; if (u) { stages = u.stages; target = u.target; note = "Your preset."; } }
    else { const p = NF_PRESETS.find(x => x.id === id); if (p) { stages = p.stages.map((s, i) => Object.assign({ seed: 1 + i }, s)); note = p.note; } }
    if (!stages) return;
    st.stages = stages.map(toStage); st.stage = 0;
    if (target) { st.target = deep(BASE.target); mergeInto(st.target, target); }
    st.preset = id; st.modified = false;
    $("note").textContent = note;
    showAll(); saveState();
}
$("preset").addEventListener("change", () => { const v = $("preset").value; if (v.indexOf("__sep") === 0 || v === "") { $("preset").value = st.preset || ""; return; } pushHist(); applyPreset(v); });
$("saveUser").addEventListener("click", () => {
    const nm = ($("userName").value || "").trim(); if (!nm) { setStatus("Type a name for the preset first.", true); return; }
    userPresets[nm] = { stages: deep(st.stages), target: deep(st.target) }; st.preset = "user:" + nm; st.modified = false;
    rebuildPresetMenu(); saveState(); setStatus("Saved preset “" + nm + "” (the rack and the target).");
});
$("deleteUser").addEventListener("click", () => {
    if (!st.preset || st.preset.indexOf("user:") !== 0) { setStatus("Choose one of your presets to delete it.", true); return; }
    const nm = st.preset.slice(5); delete userPresets[nm]; st.preset = ""; rebuildPresetMenu(); saveState(); setStatus("Deleted preset “" + nm + "”.");
});
// An update or reinstall can clear a plugin's saved data, so presets can be copied to and from a file of your own.
$("exportUser").addEventListener("click", async () => {
    const n = Object.keys(userPresets).length; if (!n) { setStatus("No saved presets to export yet.", true); return; }
    try {
        const f = await require("uxp").storage.localFileSystem.getFileForSaving("Noisefloor presets.json");
        if (!f) return;
        await f.write(JSON.stringify({ noisefloor: 1, presets: userPresets }, null, 1));
        setStatus("Exported " + n + " preset" + (n === 1 ? "" : "s") + " to " + (f.nativePath || f.name) + ".");
    } catch (e) { setStatus("Could not export presets: " + (e.message || e), true); }
});
$("importUser").addEventListener("click", async () => {
    try {
        let f = await require("uxp").storage.localFileSystem.getFileForOpening();
        if (Array.isArray(f)) f = f[0];
        if (!f) return;
        const data = JSON.parse(await f.read()), src = data && data.presets ? data.presets : data;
        let added = 0, renamed = 0;
        for (const name in src) {
            const p = src[name]; if (!p || !Array.isArray(p.stages)) continue;
            let nm = name;
            if (userPresets[nm] && JSON.stringify(userPresets[nm]) !== JSON.stringify(p)) { let k = 2; while (userPresets[name + " (" + k + ")"]) k++; nm = name + " (" + k + ")"; renamed++; }
            if (!userPresets[nm]) added++;
            userPresets[nm] = p;
        }
        if (!added && !renamed) { setStatus("No new presets found in " + (f.name || "that file") + ".", true); return; }
        rebuildPresetMenu(); saveState();
        setStatus("Imported " + added + " preset" + (added === 1 ? "" : "s") + (renamed ? " (" + renamed + " renamed because the name was already used)" : "") + ".");
    } catch (e) { setStatus("Could not import presets: " + (e.message || e), true); }
});
$("resetBtn").addEventListener("click", () => { pushHist(); const keep = { output: st.output, open: st.open, wild: st.wild }; st = deep(BASE); Object.assign(st, keep); $("note").textContent = ""; showAll(); saveState(); setStatus("Back to defaults: one generator, whole image."); });

// ------------------------------------------------------------------ randomise, shake up, back
// Randomise builds a new rack: a random chain of generators from different families with values drawn from their
// ranges. Shake up keeps the chain and moves the values. Randomise stage replaces only the selected stage. Wildness sets
// how far from the defaults (or, for Shake up, from the current values) they may go. None of them touch Where or Output.
// Back undoes any of them (and a preset choice), up to 30 steps.

const HIST = [], HIST_MAX = 30;
function pushHist() { HIST.push(deep({ stages: st.stages, stage: st.stage, preset: st.preset, modified: st.modified, note: $("note").textContent })); if (HIST.length > HIST_MAX) HIST.shift(); }
const RND = Math.random, pick = (a) => a[Math.floor(RND() * a.length)], newSeed = () => 1 + Math.floor(RND() * 999998);
// option choices Randomise may pick (Fog's depth layer needs a layer you have painted, so it is left out)
const choicesOf = (o) => o.choices.filter(c => !(o.id === "depth" && c[0] === "layer"));
// families that mostly add grain to a picture, good as a first stage
const GRAIN_FAMS = ["Chemical and photographic", "Electronic sensors", "Audio-born noise"];
// how likely each family is to be picked (the "as grit" families more than the literal ones)
const FAM_ODDS = { "Chemical and photographic": 1.2, "Electronic sensors": 1, "Audio-born noise": 1, "Digital and computational": 0.9, "Pixel-randomising": 0.8,
    "Weather and atmosphere": 0.6, "Wear and tear": 0.7, "Mechanical reproduction": 0.6, "Weather as grit": 1.3, "Wear as grit": 1.4, "Copying as grit": 1.1, "Transmission as grit": 1.3 };
// parameters whose top end wipes the picture out: kept below this share of their range
const STRONG = { amount: 0.7, strength: 0.75, opacity: 0.8, density: 0.7, depth: 0.8 };
function weighted(list, wt) { let t = 0; for (const x of list) t += wt(x); let r = RND() * t; for (const x of list) { r -= wt(x); if (r <= 0) return x; } return list[list.length - 1]; }
// a value for q: a random step of up to `spread` (a share of its range) either side of `from`
function drawVal(g, q, from, spread) {
    const wide = q.min > 0 && q.max / q.min > 20, lo = wide ? Math.log(q.min) : q.min, hi = wide ? Math.log(q.max) : q.max;
    const toT = v => ((wide ? Math.log(Math.max(q.min, v)) : v) - lo) / (hi - lo), fromT = t => wide ? Math.exp(lo + t * (hi - lo)) : lo + t * (hi - lo);
    let t = toT(clamp(from, q.min, q.max)) + (RND() * 2 - 1) * spread;
    if (STRONG[q.id] != null) t = Math.min(t, Math.max(STRONG[q.id], toT(q.def)));
    let v = fromT(clamp(t, 0.02, 0.98));
    if (g.id === "dust" && q.id === "amount") v = Math.min(v, 0.2); // dust stays soft
    return +(Math.round(v / q.step) * q.step).toFixed(4);
}
function randomParams(g, wild) {
    const prm = NF_GENS.defaults(g), spread = 0.15 + 0.35 * wild;
    for (const q of g.params) if (q.id !== "quality") prm[q.id] = drawVal(g, q, q.def, spread);
    for (const o of (g.options || [])) if (RND() < 0.3 + 0.6 * wild) prm[o.id] = pick(choicesOf(o))[0];
    return prm;
}
function randomStage(g, wild) {
    const sg = deep(BASE_STAGE);
    sg.gen = g.id; sg.params[g.id] = randomParams(g, wild); sg.seed = newSeed();
    if (wild > 0.4 && RND() < wild * 0.5) sg.mix = +(0.55 + 0.45 * RND()).toFixed(2);
    if (RND() < wild * 0.25) sg[pick(["shadows", "mids", "highs"])] = +(0.3 + 0.5 * RND()).toFixed(2);
    return sg;
}
function afterRandom(msg) { st.preset = ""; st.modified = false; $("note").textContent = msg; $("preset").value = ""; showAll(); saveState(); setStatus(msg + " Press Preview."); }

$("rackRandBtn").addEventListener("click", () => {
    pushHist();
    const wild = st.wild, fams = NF_GENS.FAMILIES.slice();
    let n = weighted([1, 2, 3, 4], x => [0.15, 0.4, 0.32, 0.13][x - 1]);
    if (RND() < wild * 0.35) n++;
    n = Math.min(n, 5, MAX_STAGES);
    const used = new Set(), stages = [];
    for (let i = 0; i < n; i++) {
        let fam;
        if (i === 0 && RND() < 0.55) fam = pick(GRAIN_FAMS.filter(f => fams.includes(f)));
        else fam = weighted(fams.filter(f => !used.has(f)), f => FAM_ODDS[f] || 1);
        used.add(fam);
        stages.push(randomStage(pick(NF_GENS.LIST.filter(g => g.family === fam)), wild));
    }
    st.stages = stages; st.stage = 0;
    afterRandom("Random rack: " + stages.map(stageLabel).join(" → ") + ".");
});
$("shakeBtn").addEventListener("click", () => {
    pushHist();
    const wild = st.wild, spread = 0.04 + 0.16 * wild;
    for (const sg of st.stages) {
        const g = genOf(sg), prm = paramsOf(sg);
        for (const q of g.params) if (q.id !== "quality") prm[q.id] = drawVal(g, q, prm[q.id], spread);
        for (const o of (g.options || [])) if (RND() < 0.12 * wild) prm[o.id] = pick(choicesOf(o))[0];
        sg.params[g.id] = prm;
        if (RND() < 0.5) sg.seed = newSeed();
    }
    afterRandom("Shook up the values of " + st.stages.length + " stage" + (st.stages.length === 1 ? "" : "s") + ", same chain.");
});
$("backBtn").addEventListener("click", () => {
    const h = HIST.pop();
    if (!h) { setStatus("Nothing to go back to.", true); return; }
    st.stages = h.stages.map(toStage); st.stage = h.stage; st.preset = h.preset; st.modified = h.modified;
    $("note").textContent = h.note; rebuildPresetMenu(); showAll(); saveState();
    setStatus("Back one step" + (HIST.length ? " (" + HIST.length + " more)." : "."));
});
// Randomise the selected stage only
$("randomBtn").addEventListener("click", () => {
    pushHist();
    const g = pick(NF_GENS.LIST), sg = cur();
    sg.gen = g.id; sg.params[g.id] = randomParams(g, st.wild); sg.seed = newSeed();
    afterRandom("Randomised stage " + (st.stage + 1) + ": " + g.name + ".");
});

// ------------------------------------------------------------------ photoshop helpers

function allLayers(layers, out) { out = out || []; for (const l of layers) { out.push(l); if (l.layers && l.layers.length) allLayers(l.layers, out); } return out; }
async function setOpacity(docID, layerID, pct) {
    await batchPlay([{ _obj: "set", _target: [{ _ref: "layer", _id: layerID }, { _ref: "document", _id: docID }], to: { _obj: "layer", opacity: { _unit: "percentUnit", _value: pct } } }], {});
}
let opTimer = null;
function liveOpacity() {
    if (!lastResult) return;
    clearTimeout(opTimer);
    opTimer = setTimeout(async () => {
        try { await core.executeAsModal(async () => { if (!app.activeDocument || app.activeDocument.id !== lastResult.docID) return; await setOpacity(lastResult.docID, lastResult.layerID, st.output.strength); }, { commandName: "Noisefloor opacity" }); } catch (e) { /* layer gone */ }
    }, 150);
}
async function getSelectionBounds(docID) {
    const r = await batchPlay([{ _obj: "get", _target: [{ _property: "selection" }, { _ref: "document", _id: docID }] }], {});
    const s = r && r[0] && r[0].selection;
    if (!s || s.top === undefined) return null;
    const v = (x) => (typeof x === "object" ? x._value : x);
    const b = { left: Math.round(v(s.left)), top: Math.round(v(s.top)), right: Math.round(v(s.right)), bottom: Math.round(v(s.bottom)) };
    if (b.right - b.left < 1 || b.bottom - b.top < 1) return null;
    return b;
}
// A document-wide 8-bit mask { data (Uint8, W*H), } from the selection
async function readSelectionMask(doc, W, H) {
    const b = await getSelectionBounds(doc.id);
    if (!b) return null;
    const m = new Uint8Array(W * H);
    try {
        const sel = await imaging.getSelection({ documentID: doc.id });
        const img = sel.imageData, sb = sel.sourceBounds, d = await img.getData({ chunky: true });
        const w = img.width, h = img.height, comps = img.components, mx = img.componentSize === 16 ? 32768 : (img.componentSize === 32 ? 1 : 255);
        for (let y = 0; y < h; y++) { const Y = sb.top + y; if (Y < 0 || Y >= H) continue; for (let x = 0; x < w; x++) { const X = sb.left + x; if (X >= 0 && X < W) m[Y * W + X] = Math.round(clamp(d[(y * w + x) * comps] / mx, 0, 1) * 255); } }
        img.dispose();
    } catch (e) {
        for (let y = Math.max(0, b.top); y < Math.min(H, b.bottom); y++) for (let x = Math.max(0, b.left); x < Math.min(W, b.right); x++) m[y * W + x] = 255;
    }
    return m;
}
// A layer's transparency as a document-wide 8-bit mask. Type, shape and smart-object layers can't always be read
// directly, so if that fails a temporary copy is rasterised, read and deleted.
async function readLayerAlpha(doc, layer, W, H, bits) {
    const MAXV = bits === 16 ? 32768 : 255;
    const readFrom = async (lay) => {
        const got = await imaging.getPixels({ documentID: doc.id, layerID: lay.id, componentSize: bits, colorSpace: "RGB", sourceBounds: { left: 0, top: 0, right: W, bottom: H } });
        const img = got.imageData, d = await img.getData({ chunky: true }), w = img.width, h = img.height, c = img.components, sb = got.sourceBounds;
        const m = new Uint8Array(W * H);
        for (let y = 0; y < h; y++) { const Y = sb.top + y; if (Y < 0 || Y >= H) continue; for (let x = 0; x < w; x++) { const X = sb.left + x; if (X >= 0 && X < W) m[Y * W + X] = c === 4 ? Math.round(d[(y * w + x) * 4 + 3] / MAXV * 255) : 255; } }
        img.dispose();
        return m;
    };
    if (layer.kind === constants.LayerKind.NORMAL) return await readFrom(layer);
    try { return await readFrom(layer); } catch (e) { /* fall through to a rasterised copy */ }
    const dup = await layer.duplicate();
    try { await dup.rasterize(constants.RasterizeType.ENTIRELAYER); return await readFrom(dup); }
    finally { try { await dup.delete(); } catch (e) { /* already gone */ } }
}
// A layer's brightness (times its opacity) as a document-wide 8-bit plane, for the Fog depth map
async function readLayerLuma(doc, layer, W, H, bits) {
    const MAXV = bits === 16 ? 32768 : 255;
    let lay = layer, dup = null;
    if (layer.kind !== constants.LayerKind.NORMAL) { dup = await layer.duplicate(); await dup.rasterize(constants.RasterizeType.ENTIRELAYER); lay = dup; }
    try {
        const got = await imaging.getPixels({ documentID: doc.id, layerID: lay.id, componentSize: bits, colorSpace: "RGB", sourceBounds: { left: 0, top: 0, right: W, bottom: H } });
        const img = got.imageData, d = await img.getData({ chunky: true }), w = img.width, h = img.height, c = img.components, sb = got.sourceBounds;
        const m = new Uint8Array(W * H);
        for (let y = 0; y < h; y++) { const Y = sb.top + y; if (Y < 0 || Y >= H) continue; for (let x = 0; x < w; x++) { const X = sb.left + x; if (X < 0 || X >= W) continue; const o = (y * w + x) * c, a = c === 4 ? d[o + 3] / MAXV : 1; m[Y * W + X] = Math.round(clamp((0.2126 * d[o] + 0.7152 * d[o + 1] + 0.0722 * d[o + 2]) / MAXV * a, 0, 1) * 255); } }
        img.dispose();
        return m;
    } finally { if (dup) { try { await dup.delete(); } catch (e) { /* gone */ } } }
}
function label() { return st.stages.filter(s => s.enabled !== false).map(stageLabel).join(" → ") || "nothing"; }
function engineChain() { return st.stages.map(sg => ({ gen: sg.gen, params: paramsOf(sg), seed: sg.seed, enabled: sg.enabled !== false, mix: sg.mix, shadows: sg.shadows, mids: sg.mids, highs: sg.highs, colourMode: sg.colourMode })); }
function engineTarget() { return deep(st.target); }
const tick = () => new Promise(r => setTimeout(r, 0));

// ------------------------------------------------------------------ render

async function render(mode) {
    const t0 = Date.now();
    let info = "", replace = false;
    if (mode === "update") { if (!lastResult) throw new Error("Nothing to update yet: Preview or Render first."); mode = lastResult.mode; replace = true; }
    else if (mode === "preview" && lastResult && lastResult.mode === "preview") replace = true; // previews are throwaway
    const chain = engineChain(), target = engineTarget(), out = st.output;
    if (!chain.some(s => s.enabled)) throw new Error("Every generator is switched off.");
    await core.executeAsModal(async (ctx) => {
        const doc = app.activeDocument;
        const suspensionID = await ctx.hostControl.suspendHistory({ documentID: doc.id, name: "Noisefloor" });
        const hidden = [];
        let dst = null;
        try {
            if (doc.mode !== constants.DocumentMode.RGB) throw new Error("Noisefloor works on RGB documents (Image > Mode > RGB Color).");
            const bits = doc.bitsPerChannel === constants.BitsPerChannelType.SIXTEEN ? 16 : (doc.bitsPerChannel === constants.BitsPerChannelType.THIRTYTWO ? 32 : 8);
            if (bits === 32) throw new Error("32-bit documents aren't supported; convert to 16-bit first.");
            const W = Math.round(doc.width), H = Math.round(doc.height), MAXV = bits === 16 ? 32768 : 255;

            if (replace && lastResult && lastResult.docID === doc.id) { const old = allLayers(doc.layers).find(l => l.id === lastResult.layerID); if (old) await old.delete(); lastResult = null; }

            const active = doc.activeLayers[0] || null;
            const needLayer = out.source === "layer" || target.area === "layer" || (out.kind === "grit" && out.clip);
            if (needLayer && !active) throw new Error("Select a layer first (Source, Target or Clip uses the selected layer).");
            if (needLayer && active.kind === constants.LayerKind.GROUP && (out.source === "layer" || target.area === "layer")) throw new Error("Select a layer, not a group.");
            const src = out.source === "layer" ? active : null;
            if (src && src.kind !== constants.LayerKind.NORMAL) throw new Error("Reading from the selected layer needs a pixel layer. For type or shapes, set Read pixels from to Everything visible and Where to Contents of the selected layer.");

            // the region to render: everything, or a 100% crop for a preview
            let R = { left: 0, top: 0, right: W, bottom: H };
            if (mode === "preview") {
                const sb = await getSelectionBounds(doc.id);
                let cx = W / 2, cy = H / 2;
                if (sb) { cx = (sb.left + sb.right) / 2; cy = (sb.top + sb.bottom) / 2; }
                else if (target.area === "layer" && active && active.bounds) { const b = active.bounds; cx = (b.left + b.right) / 2; cy = (b.top + b.bottom) / 2; }
                const S = Math.round(out.proxy), hw = Math.min(W, S), hh = Math.min(H, S);
                const l = clamp(Math.round(cx - hw / 2), 0, W - hw), t = clamp(Math.round(cy - hh / 2), 0, H - hh);
                R = { left: l, top: t, right: l + hw, bottom: t + hh };
            }

            // the target area as a document-wide mask
            let area = null;
            if (target.area === "selection") { area = await readSelectionMask(doc, W, H); if (!area) throw new Error("Where is set to Selection, but there is no selection."); }
            else if (target.area === "layer") area = await readLayerAlpha(doc, active, W, H, bits);
            target.area = undefined;

            // a depth map for Fog: a greyscale layer named "depth" (white = far). It is hidden while the picture is read.
            let depth = null;
            if (chain.some(sg => sg.enabled && sg.gen === "fog" && sg.params.depth === "layer")) {
                const dl = allLayers(doc.layers).find(l => l.name.trim().toLowerCase() === "depth");
                if (!dl) throw new Error("Fog is set to take depth from a layer, but there is no layer named depth. Paint one in greys (white = far) and name it depth.");
                depth = await readLayerLuma(doc, dl, W, H, bits);
                if (!src && dl.visible) { dl.visible = false; hidden.push(dl); }
            }

            // hide our own earlier layers so the merged read doesn't include them
            if (!src) for (const l of allLayers(doc.layers)) if (l.name.indexOf("Noisefloor") === 0 && l.visible) { l.visible = false; hidden.push(l); }

            // the output layer, made first and kept hidden while the merged picture is read
            const lname = (mode === "preview" ? "Noisefloor preview · " : "Noisefloor · ") + label();
            const clipTo = out.kind === "grit" && out.clip && active && active.kind !== constants.LayerKind.GROUP ? active : null;
            const anchor = clipTo || src || doc.layers[0];
            await batchPlay([
                { _obj: "select", _target: [{ _ref: "layer", _id: anchor.id }], makeVisible: false },
                { _obj: "make", _target: [{ _ref: "layer" }], using: { _obj: "layer", name: lname } }
            ], {});
            dst = doc.activeLayers[0];
            if (!src && !clipTo) { const top = doc.layers[0]; if (top && top.id !== dst.id) await dst.move(top, constants.ElementPlacement.PLACEBEFORE); }
            dst.visible = false;

            const M = NF_ENGINE.margin(chain, target);
            const regionW = R.right - R.left, stripH = mode === "preview" ? (R.bottom - R.top) : clamp(Math.floor(4e6 / Math.max(1, regionW + 2 * M)), 64, 1024);
            const strips = Math.ceil((R.bottom - R.top) / stripH);
            const stageMs = {};
            for (let sI = 0; sI < strips; sI++) {
                if (ctx.isCancelled) throw new Error("Cancelled.");
                const y0 = R.top + sI * stripH, y1 = Math.min(R.bottom, y0 + stripH);
                const bx0 = Math.max(0, R.left - M), bx1 = Math.min(W, R.right + M), by0 = Math.max(0, y0 - M), by1 = Math.min(H, y1 + M);
                const bw = bx1 - bx0, bh = by1 - by0, n = bw * bh;
                const req = { documentID: doc.id, componentSize: bits, colorSpace: "RGB", sourceBounds: { left: bx0, top: by0, right: bx1, bottom: by1 } };
                if (src) req.layerID = src.id;
                const got = await imaging.getPixels(req);
                const img = got.imageData, gw = img.width, gh = img.height, comps = img.components, gb = got.sourceBounds;
                const data = await img.getData({ chunky: true });
                img.dispose();
                const P = [new Float32Array(n), new Float32Array(n), new Float32Array(n), new Float32Array(n)];
                if (!src) P[3].fill(1);
                for (let y = 0; y < gh; y++) { const Y = gb.top + y - by0; if (Y < 0 || Y >= bh) continue; for (let x = 0; x < gw; x++) { const X = gb.left + x - bx0; if (X < 0 || X >= bw) continue; const o = (y * gw + x) * comps, i = Y * bw + X; P[0][i] = data[o] / MAXV; P[1][i] = data[o + 1] / MAXV; P[2][i] = data[o + 2] / MAXV; P[3][i] = comps === 4 ? data[o + 3] / MAXV : 1; } }
                let ar = null;
                if (area) { ar = new Float32Array(n); for (let y = 0; y < bh; y++) { const o = (y + by0) * W + bx0; for (let x = 0; x < bw; x++) ar[y * bw + x] = area[o + x] / 255; } }
                let dp = null;
                if (depth) { dp = new Float32Array(n); for (let y = 0; y < bh; y++) { const o = (y + by0) * W + bx0; for (let x = 0; x < bw; x++) dp[y * bw + x] = depth[o + x] / 255; } }
                const buf = { w: bw, h: bh, x0: bx0, y0: by0, P, area: ar, docW: W, docH: H, depth: dp };
                const r = NF_ENGINE.run(buf, chain, target);
                for (const sgm of r.stages) stageMs[sgm.name] = (stageMs[sgm.name] || 0) + sgm.ms;
                const res = NF_ENGINE.compose(P, r.P, r.w, n, out.kind);
                // write the core of the strip
                const cw = R.right - R.left, chh = y1 - y0, buf8 = bits === 16 ? new Uint16Array(cw * chh * 4) : new Uint8Array(cw * chh * 4);
                for (let y = 0; y < chh; y++) { const sy = y + y0 - by0; for (let x = 0; x < cw; x++) { const si = sy * bw + (x + R.left - bx0), di = (y * cw + x) * 4; buf8[di] = Math.round(res[0][si] * MAXV); buf8[di + 1] = Math.round(res[1][si] * MAXV); buf8[di + 2] = Math.round(res[2][si] * MAXV); buf8[di + 3] = Math.round(res[3][si] * MAXV); } }
                const oi = await imaging.createImageDataFromBuffer(buf8, { width: cw, height: chh, components: 4, colorSpace: "RGB", chunky: true });
                await imaging.putPixels({ documentID: doc.id, layerID: dst.id, imageData: oi, targetBounds: { left: R.left, top: y0 }, replace: sI === 0 }); // replace: true would clear the strips already written
                oi.dispose();
                if (strips > 1) { try { ctx.reportProgress({ value: (sI + 1) / strips, commandName: "Noisefloor: strip " + (sI + 1) + " of " + strips }); } catch (e) { /* older Photoshop */ } setStatus("Rendering strip " + (sI + 1) + " of " + strips + "…"); await tick(); }
            }
            for (const l of hidden) l.visible = true; hidden.length = 0;
            dst.visible = true;
            if (out.kind === "grit") {
                await batchPlay([{ _obj: "set", _target: [{ _ref: "layer", _id: dst.id }, { _ref: "document", _id: doc.id }], to: { _obj: "layer", mode: { _enum: "blendMode", _value: "linearLight" } } }], {});
                if (clipTo) { try { await batchPlay([{ _obj: "groupEvent", _target: [{ _ref: "layer", _enum: "ordinal", _value: "targetEnum" }] }], {}); } catch (e) { /* leave unclipped */ } }
            }
            if (src && out.kind === "full") src.visible = false;
            if (out.strength < 100) await setOpacity(doc.id, dst.id, out.strength);
            lastResult = { docID: doc.id, layerID: dst.id, mode };
            const sec = (ms) => (ms / 1000).toFixed(1) + "s";
            info = (mode === "preview" ? "preview " : "") + (R.right - R.left) + "×" + (R.bottom - R.top) + (bits === 16 ? " (16-bit)" : "") + (strips > 1 ? ", " + strips + " strips" : "") + "\n" + Object.keys(stageMs).map(k => k + " " + sec(stageMs[k])).join(", ") + (src && out.kind === "full" ? "\nThe source layer is hidden under the result." : "");
        } catch (e) {
            if (dst) { try { await dst.delete(); } catch (e2) { /* fine */ } }
            throw e;
        } finally {
            for (const l of hidden) { try { l.visible = true; } catch (e) {} }
            await ctx.hostControl.resumeHistory(suspensionID);
        }
    }, { commandName: "Noisefloor" });
    return info + "\nTotal " + ((Date.now() - t0) / 1000).toFixed(1) + "s";
}

async function run(mode) {
    if (app.documents.length === 0) { setStatus("Open a document first.", true); return; }
    for (const b of ["renderBtn", "previewBtn", "updateBtn"]) $(b).disabled = true;
    setStatus(mode === "preview" ? "Rendering preview…" : "Rendering…");
    await tick();
    try { const r = await render(mode); setStatus("Done: " + r); }
    catch (e) { setStatus("Error: " + (e.message || e), true); }
    finally { for (const b of ["renderBtn", "previewBtn", "updateBtn"]) $(b).disabled = false; }
}
$("renderBtn").addEventListener("click", () => run("full"));
$("previewBtn").addEventListener("click", () => run("preview"));
$("updateBtn").addEventListener("click", () => run("update"));

// ------------------------------------------------------------------ start

loadState();
buildStaticUI();
rebuildPresetMenu();
if (st.preset) { const p = NF_PRESETS.find(x => x.id === st.preset); $("note").textContent = p ? p.note : (st.preset.indexOf("user:") === 0 ? "Your preset." : ""); }
showAll();
setStatus("Ready. Pick a preset or a generator, then Preview (a 100% crop) or Render.");
