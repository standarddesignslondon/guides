import re,sys,json,pprint
sys.dont_write_bytecode=True
sys.path.insert(0,'/home/user/w/patch-memory'); from banks import info
src=open(sys.argv[1]).read(); t=src
assert 'MEMORIES = {' not in t and "'hadal'" not in t
def span(sl):
    a=re.search(r"ITEMS\.append\(\{\s*['\"]slug['\"]: ['\"]%s['\"]"%re.escape(sl),t).start(); b=t.find('\nITEMS.append(',a+5)
    c=t.find('\n# ------',a+5); e=min(x for x in (b,c) if x>0); return a,e
def edit(sl,reps):
    global t
    a,b=span(sl); x=t[a:b]
    for o,n,cnt in reps:
        assert x.count(o)==cnt,(sl,o,x.count(o)); x=x.replace(o,n)
    t=t[:a]+x+t[b:]
V=dict(alloy=('0.4','0.6'),updraft=('0.4','0.6'),gossamer=('0.4c','0.6'),triptych=('0.4b','0.6'),snarl=('0.4','0.6'),undertow=('0.4','0.6'),hornet=('0.4','0.6'),haoma=('0.2','0.4'),
 lodestone=('0.2','0.4c'),ferrous=('0.1b','0.3'),mosaic=('0.1h','0.3'),relais=('0.4','0.5'))
for k in "junction dartford camerano eindhoven niagara conero tenryu guadalupe cherwell gesso meije musone topanga recanati belaya kachkanar aspio".split(): V[k]=('0.1','0.3')
for sl,(o,n) in V.items():
    N=sl.capitalize(); a,b=span(sl); x=t[a:b]
    st=re.search(r"'status': '([^']*)'",x).group(1); assert st.startswith('v'+o+' '),(sl,st)
    new='v%s · complete (Simon, 23 Dec 2026)'%n if sl!='lodestone' else 'v0.4c · confirmed in Live and on Push 3 standalone (22 Dec 2026)'
    edit(sl,[(st,new,1),("'version': '%s'"%o,"'version': '%s'"%n,1),('`%s v%s.amxd`'%(N,o),'`%s v%s.amxd`'%(N,n),1)])
edit('ferrous',[('Use v0.1b: in v0.1','Use v0.1b or later: in v0.1',1),
  ('keep Ferrous v0.1b in','the three Ferrous Kits use v0.1b, so keep that in',1)])
edit('mosaic',[('use v0.1h.','use v0.1h or later.',1)])
edit('relais',[("'intro': 'The same in every bank.'","'intro': 'The same in every bank except Memories.'",1),('The buttons are the same in every bank:','The buttons are the same in every bank except Memories:',1),
  ('v0.4 English words and icons on the module boxes.','v0.4 English words and icons on the module boxes; v0.5 patch memories.',1)])
edit('ondes-martenot',[
 ('"status": "Complete (frozen build)",','"status": "v0.2 · confirmed by Simon (23 Dec 2026)",\n    "facts": {"version": "0.2", "push screen": "custom (Live 13 / Max 9.2)"},',1),
 ('"resonating speakers: spring, gong, and sympathetic strings.",\n','"resonating speakers: spring, gong, and sympathetic strings. v0.2 adds "\n        "an Art Deco Push screen and 256 patch memories; the sound is unchanged.",\n    "extra_images": [\n        {"file": "ondes-martenot-push", "caption": "Push, Timbre bank (offline render)"},\n        {"file": "ondes-martenot-diffuseurs", "caption": "Push, Diffuseurs + Jeu bank (offline render)"},\n        {"file": "ondes-martenot-fond", "caption": "Push, Fond + Bend bank (offline render)"},\n    ],\n',1),
 ('"Drop `Ondes Martenot.amxd` on a MIDI track.",','"Drop `Ondes Martenot v0.2.amxd` on a **fresh** MIDI track.",\n        "On Push, choose MPE in Setup > Expression (the default). Any scale or "\n        "layout works; Chromatic with 4ths gives every semitone.",',1),
 ('''{"name": "Timbre stops",
         "encoders": ["Onde", "Creux", "Gambé", "Nasal", "Octave", "Souffle",
                      "Drift", "Warmth"],
         "note": "These banks come from the parameters ordering alphabetically "
                 "by long name (a1…c2) rather than from named banks."},''','''{"name": "Timbre",
         "encoders": ["Onde", "Creux", "Gambe", "Nasillard", "Octaviant",
                      "Souffle", "Drift", "Warmth"],
         "buttons": ["Screen"]},''',1),
 ('''{"name": "Diffuseurs & jeu",
         "encoders": ["Princip", "Spring", "Metal", "Palme", "Glide", "Touche",
                      "Vibrato", "Volume"]},''','''{"name": "Diffuseurs + Jeu",
         "encoders": ["D1 Principal", "D2 Resonance", "D3 Metallique",
                      "D4 Palme", "Glide", "Touche", "Vibrato", "Volume"],
         "buttons": ["Screen"]},''',1),
 ('''{"name": "Extras",
         "encoders": ["Bend rg", "Fond"],
         "note": "Banks 1 and 2 are full at eight encoders each, so Fond lives "
                 "here rather than with the other timbre stops."},''','''{"name": "Fond + Bend",
         "encoders": ["Fond", "Bend Range"],
         "buttons": ["Screen"],
         "note": "**Screen** (button 8) switches between the device's own "
                 "picture and Push's normal view."},''',1),
 ('''"The ribbon — two ways, and one of them is better"''','''"The ribbon — two ways"''',1),
 ('''"on** gives true per-note bend, but Push's pads only emit "
                 "continuous bend *within* a pad — sliding across pads "
                 "retriggers notes. So MPE = per-pad vibrato, not long sweeps."},''','''"on** gives true per-note bend and finger vibrato. If sliding "
                 "sideways plays new notes instead of bending, set **Note Pitch "
                 "Bend** to On in Setup → Expression."},''',1),
 ('''    "rebuild": [
''','''    "sections": [
        {"label": "push 3 screen", "type": "notes", "data": [
            "Drawn after Maurice Martenot's early instruments, in particular "
            "the 1929 model with its seven-octave keyboard: pale maple, black "
            "lacquer, ivory and brass.",
            {"title": "middle", "text": "The player's ring on its wire, above "
             "the keyboard. It follows bends and vibrato and travels at the "
             "speed of **Glide**. The sunburst loudspeaker cabinet behind it "
             "glows with the volume."},
            {"title": "left", "text": "The left hand's drawer. Ivory tabs O C "
             "G N 8 S F are Onde, Creux, Gambe, Nasillard, Octaviant, Souffle "
             "and Fond, and slide with their level. The valve glows with "
             "**Warmth** and flickers with **Drift**. The *touche d'intensité* "
             "sinks as you press harder."},
            {"title": "right", "text": "The four diffuseurs, D1 Principal, D2 "
             "Résonance, D3 Métallique (the gong) and D4 Palme (the strings), "
             "which brighten as you turn them up."},
        ]},
        {"label": "sources", "type": "plain", "data": [
            "120 Years of Electronic Music, the Ondes-Martenot (photos of the "
            "early models): "
            "https://120years.net/the-ondes-martenotmaurice-martenotfrance1928/",
            "Thomas Bloch, ondes Martenot: "
            "https://www.thomasbloch.net/en_ondes-martenot.html",
        ]},
    ],
    "rebuild": [
        "v0.2 = the June device plus the Push banks and screen "
        "(`build_ondes_v02.py`), then the memories (`addmem.py`). Neither "
        "touches the engine or the voice script.",
''',1)])
# Hadal
B,_=info('/mnt/project-files/patch-memory/devices/Hadal v0.2.amxd'); rows=[]
for n,e,b in B[:-1]:
    while e and e[-1] is None: e=e[:-1]
    rows.append('        {"name": %s, "encoders": %s,\n         "buttons": ["Screen"]%s},'%(json.dumps(n),json.dumps(e),', "note": "**Screen** (button 8) is the same in every bank."' if n=='Presets' else ''))
h=open('hadal_item.py').read().replace('@@BANKS@@','\n'.join(rows))
i=t.index('# ---------------------------------------------------------------- picture index'); t=t[:i]+h+t[i:]
assert t.count("    'messwand': 'other',\n}")==1; t=t.replace("    'messwand': 'other',\n}","    'messwand': 'other',\n    'hadal': 'synth',\n}")
# table
NAMES={'ondes-martenot':'Ondes Martenot'}
MEM='gossamer hornet conero gesso tenryu topanga recanati kachkanar mosaic'.split()
end=('hadal','relais','ondes-martenot'); notune={'ferrous','gesso','hadal','haoma','undertow','mosaic'}
left={'tenryu':'"**Tuning** (it belongs to the instrument, not the sound)"','cherwell':'"**Fine Tune** (it tunes the instrument, not the sound)"','recanati':'"**Pitch** (it tunes the instrument, not the sound)"',
 'relais':'"**Pin Kind**, **Pin Chance** and **Grid Colours** (they set how you work, not the sound)"','ondes-martenot':'"**Bend Range** (it has to match your pads, not the sound)"'}
ex={'ferrous':("on a drum rack","Every pad's Ferrous shares the same 256 memories, so a drum stored on one pad can be recalled on any other. **Tune** is stored too, because it is the drum's pitch."),
 'relais':("pins","A memory holds the whole network: all 64 pins with their kinds and chances, as well as every module's dials."),
 'mosaic':("category and sound","These two only load factory sounds, so after a Recall they still show whichever factory sound you picked last."),
 'topanga':("more than a preset","A memory also stores what the presets leave alone: Hold, Chord, the lever settings, Transpose, Volume, LFO Sync, Voices and Pan Spread."),
 'guadalupe':("more than a preset","A memory also stores Volume, LFO Sync and the Mod Wheel dial, which the presets leave alone."),
 'haoma':("more than a preset","A memory also stores Touch, Pad Map, Hold Gate and the Scale Guide settings, which the presets leave alone, and all eight Tune dials.")}
L=[]
for sl in list(V)+['ondes-martenot','hadal']:
    w='_END' if sl in end else '_MEM' if sl in MEM else '_PAGE'
    lo=left.get(sl) or ('None' if sl in notune else '_TUNE')
    e='None' if sl not in ex else '{"title": %s, "text": %s}'%tuple(json.dumps(z) for z in ex[sl])
    L.append('    %s: (%s, %s, %s, %s),'%(json.dumps(sl),json.dumps(NAMES.get(sl,sl.capitalize())),w,lo,e))
t=t.rstrip('\n')+'\n'+open('mem_block.py').read().replace('@@TABLE@@','\n'.join(L))
open('site_data.py','w').write(t)
