#!/usr/bin/env python3
"""18 Dec 2026: add the fold-out picture index ("gallery") to build_site.py
(all four byte-identical copies) and the device categories to the M4L
site_data.py. Refuses to run twice. Run from the Guides folder."""
import os, shutil, sys

G = os.getcwd()
COPIES = ["build_site.py", "max-for-live/build_site.py",
          "library/build_site.py", "photoshop-guide/build_site.py"]
src = open(os.path.join(G, COPIES[0])).read()
if "def gallery_html" in src:
    sys.exit("build_site.py already has the gallery; nothing done.")
for c in COPIES:
    assert open(os.path.join(G, c)).read() == src, c + " differs"

# ---------------------------------------------------------- build_site.py
GALLERY_FN = r'''

def gallery_html():
    """Optional fold-out picture index above the list. Switched on by
    SUBJECT["gallery"] = {"field": <item key holding a category>,
    "order": [category, ...], "label": "...", "hint": "..."}. Each item may
    name "gallery_image" (fuzzy file name in images/) to use a picture other
    than its main one."""
    g = SUBJECT.get("gallery")
    if not g:
        return ""
    pd = SUBJECT.get("page_dir", "pages")
    field = g.get("field", "category")
    idx = image_index()

    def card(item):
        img = idx.get(key(item.get("gallery_image", ""))) \
            if item.get("gallery_image") else None
        img = img or find_images(item)[0]
        url = f'{E(pd)}/{E(item["slug"])}.html'
        pic = (f'<img src="images/{E(img)}" alt="{E(item["name"])}" '
               f'loading="lazy">' if img else '<span class="no-thumb"></span>')
        return (f'<div class="g-card"><a class="g-pic" href="{url}">{pic}</a>'
                f'<a class="g-name" href="{url}">{E(item["name"].lower())}</a>'
                f'<p class="g-line">{rich(item["tagline"])}</p></div>')

    az = sorted(ITEMS, key=lambda it: it["name"].lower())
    order = list(g.get("order", []))
    cats = sorted({str(it.get(field, "")) for it in ITEMS})
    order += [c for c in cats if c and c not in order]
    groups, jump = [], []
    for c in order + [""]:
        members = [it for it in az if str(it.get(field, "")) == c]
        if not members:
            continue
        name = c or "uncategorised"
        jump.append(f'<a href="#g-{anchor(name)}">{E(name.lower())}</a>')
        groups.append(f'<h3 class="g-head" id="g-{anchor(name)}">'
                      f'{E(name.lower())} <span>{len(members)}</span></h3>'
                      f'<div class="g-grid">{"".join(card(m) for m in members)}'
                      f'</div>')
    noun = SUBJECT.get("noun_plural", "items")
    return f"""<details class="gallery" id="gallery">
<summary><span class="g-title">{E(g.get("label", "picture index"))}</span>
<span class="g-hint">{E(g.get("hint", "every " + SUBJECT.get("noun", "item") + " at a glance"))} &middot; {len(ITEMS)} {E(noun)}</span></summary>
<div class="g-views"><button class="gv on" data-view="az">a–z</button><button class="gv" data-view="type">by type</button></div>
<div class="g-view" data-view="az"><div class="g-grid">{"".join(card(it) for it in az)}</div></div>
<div class="g-view" data-view="type" hidden><nav class="g-jump">{"".join(jump)}</nav>{"".join(groups)}</div>
</details>
"""
'''

old_idx = "\ndef index_page():"
assert src.count(old_idx) == 1
src = src.replace(old_idx, GALLERY_FN + "\n" + old_idx, 1)

old_body = "</header>\n{''.join(f)}\n<div class=\"index-list\" id=\"grid\">\n{''.join(rows)}"
assert src.count(old_body) == 1
src = src.replace(old_body, "</header>\n{gallery_html()}{''.join(f)}\n"
                  "<div class=\"index-list\" id=\"grid\">\n{''.join(rows)}", 1)

CSS_ADD = """
/* ---------- picture index (gallery) ---------- */
.gallery{border-bottom:1px solid var(--line)}
.gallery>summary{list-style:none; cursor:pointer; padding:18px 0;
  display:flex; align-items:baseline; gap:14px; flex-wrap:wrap}
.gallery>summary::-webkit-details-marker{display:none}
.gallery>summary:before{content:"+"; font-size:15px; width:12px;
  color:var(--accent); font-weight:600}
.gallery[open]>summary:before{content:"−"}
.g-title{font-size:15px; font-weight:600}
.g-hint{font-size:12px; color:var(--soft)}
.gallery>summary:hover .g-title{color:var(--accent)}
.g-views{display:flex; gap:16px; padding:0 0 18px}
.gv{font:inherit; font-size:13px; padding:0; cursor:pointer; border:0;
  background:none; color:var(--soft); border-bottom:1px solid transparent;
  line-height:1.9}
.gv:hover{color:var(--ink)}
.gv.on{color:var(--ink); border-bottom-color:var(--accent)}
.g-view[hidden]{display:none}
.g-grid{display:grid; grid-template-columns:1fr 1fr; gap:34px 30px;
  padding:0 0 36px}
.g-card{min-width:0}
.g-pic{display:flex; align-items:center; justify-content:center;
  background:var(--panel); height:170px; padding:14px; overflow:hidden}
.g-pic img{max-width:100%; max-height:100%; object-fit:contain; display:block}
.g-pic .no-thumb{height:100%}
.g-name{display:inline-block; font-size:17px; font-weight:600;
  letter-spacing:-0.01em; margin:11px 0 3px}
.g-card:hover .g-name{color:var(--accent)}
.g-line{font-size:13px; color:var(--mid); line-height:1.45; margin:0}
.g-jump{display:flex; flex-wrap:wrap; gap:6px 18px; font-size:13px;
  color:var(--soft); padding:0 0 8px}
.g-jump a:hover{color:var(--accent)}
.g-head{font-size:12px; font-weight:600; letter-spacing:.06em;
  text-transform:uppercase; padding:22px 0 9px; margin:0 0 18px;
  border-bottom:1px solid var(--ink); scroll-margin-top:60px}
.g-head span{color:var(--soft); font-weight:400; margin-left:6px}
@media (max-width:760px){
  .g-grid{grid-template-columns:1fr}
  .g-pic{height:130px}
}
"""
old_css_end = '\n@media (max-width:980px){\n  .row{'
assert src.count(old_css_end) == 1
src = src.replace(old_css_end, "\n" + CSS_ADD.strip("\n") + "\n" + old_css_end, 1)

JS_ADD = """
(function () {
  var g = document.getElementById('gallery');
  if (!g) return;
  var btns = g.querySelectorAll('button.gv');
  var views = g.querySelectorAll('.g-view');
  function show(v) {
    btns.forEach(function (b) { b.classList.toggle('on', b.dataset.view === v); });
    views.forEach(function (d) { d.hidden = d.dataset.view !== v; });
    try { localStorage.setItem('gallery-view', v); } catch (e) {}
  }
  btns.forEach(function (b) {
    b.addEventListener('click', function () { show(b.dataset.view); });
  });
  try { var s = localStorage.getItem('gallery-view'); if (s) show(s); } catch (e) {}
})();
"""
old_js_end = '    apply();\n  });\n})();\n"""'
assert src.count(old_js_end) == 1
src = src.replace(old_js_end, '    apply();\n  });\n})();\n' + JS_ADD.lstrip("\n") + '"""', 1)

os.makedirs(os.path.join(G, "max-for-live/images/_source"), exist_ok=True)
shutil.copy(os.path.join(G, COPIES[0]),
            os.path.join(G, "max-for-live/images/_source/build_site_backup_2026-12-18.py"))
for c in COPIES:
    open(os.path.join(G, c), "w").write(src)

# ---------------------------------------------------------- site_data.py
SD = os.path.join(G, "max-for-live/site_data.py")
sd = open(SD).read()
shutil.copy(SD, os.path.join(G, "max-for-live/images/_source/site_data_backup_2026-12-18.py"))

CATS = {
 # same type as the library (library/index.html), 33 devices
 "cascade": "delay", "microcosmos": "granular", "kurzwellen": "other",
 "pulsograph": "drums", "oram": "synth", "the-1958-machine": "tape",
 "splice-tape-collage": "tape", "ondes-martenot": "synth", "sw-radio": "other",
 "yt-sampler": "sampler", "preset-scroll": "utility", "manual-tape": "sampler",
 "scene-placer": "spatial", "false-memory": "distortion", "tape-error": "tape",
 "strip-silence": "utility", "disintegration": "tape", "magnabelt": "sampler",
 "evening-star": "tape", "mood": "delay", "bad-mood": "delay", "gen-loss": "tape",
 "composite": "other", "regatta": "sequencer", "remainder": "other",
 "reverie": "granular", "divisor": "other", "telegraph": "sequencer",
 "lens": "sampler", "tracking-lines": "tape", "lucky-dip": "utility",
 "harvest": "sequencer", "platter": "sampler",
 # added 18 Dec 2026, following how the library types similar plugins
 # (organs and string machines = synth, slicers = sampler, KAZU-style = other)
 "hornet": "synth", "alloy": "synth", "updraft": "synth", "gossamer": "synth",
 "triptych": "synth", "snarl": "synth", "undertow": "synth",
 "lodestone": "synth", "junction": "synth", "niagara": "synth",
 "conero": "synth", "tenryu": "synth", "guadalupe": "synth",
 "cherwell": "synth", "gesso": "synth", "topanga": "synth",
 "recanati": "synth", "belaya": "synth", "kachkanar": "synth",
 "haoma": "synth", "dartford": "synth", "camerano": "synth",
 "eindhoven": "synth", "aspio": "synth", "meije": "synth", "musone": "synth",
 "prospect": "reverb", "pollen": "granular", "fx-dice": "utility",
 "allele": "granular", "athanor": "other", "cyclostyle": "delay",
 "ferrous": "drums", "breakwater": "sampler", "mosaic": "synth",
 "airplay-receiver": "utility", "spall": "sequencer", "dilate": "utility",
 "partitur": "other", "capstan": "tape",
}
BLOCK = '''

# ---------------------------------------------------------------- picture index
# Fold-out picture index at the top of the landing page (build_site.py
# gallery_html). Categories match the library's types; add a new device's
# slug here when it gets a page. Order = the library's filter order.
SUBJECT["gallery"] = {
    "field": "category",
    "label": "picture index",
    "hint": "every device at a glance, a\u2013z or by type",
    "order": ["delay", "reverb", "eq", "dynamics", "distortion", "modulation",
              "filter", "pitch", "spatial", "tape", "granular", "amp", "vocal",
              "synth", "sampler", "drums", "sequencer", "analyser", "utility",
              "other"],
}
CATEGORY = %s
for _it in ITEMS:
    _it.setdefault("category", CATEGORY.get(_it["slug"], ""))
''' % ("{\n" + "".join("    %r: %r,\n" % kv for kv in CATS.items()) + "}")
open(SD, "w").write(sd.rstrip("\n") + "\n" + BLOCK)
print("patched", len(COPIES), "build_site.py copies and site_data.py")
