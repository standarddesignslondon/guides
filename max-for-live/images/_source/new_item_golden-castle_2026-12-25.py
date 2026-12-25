ITEMS.append({
    "slug": "golden-castle",
    "name": "Golden Castle",
    "kind": "Instrument",
    "author": "Claude",
    "status": "v0.1c · works very well (Simon, 25 Dec 2026)",
    "facts": {"version": "0.1c", "based on": "the layout of Arturia Pigments (two engines, utility, two filters, modulators; from its manual)",
              "push screen": "custom (Live 13 / Max 9.2)", "engines": "2 (Analog, Wavetable, Sample, Harmonic or Modal each)",
              "voices": "up to 8", "presets": "20", "patch memories": "256", "user samples": "6 slots",
              "manual": "22-page A4 PDF in the device folder"},
    "folder": "Golden Castle Device",
    "tagline": "A two-engine Pigments-style polysynth where the Push pads are a map of the whole synth: hold a source, turn a knob, "
               "and it's patched.",
    "blurb": "Two engines, each **Analog**, **Wavetable**, **Sample**, **Harmonic** or **Modal**, plus a **Utility** section (two "
             "noise or sample sources and an oscillator), two filters from parallel to series, three envelopes, three LFOs, three "
             "random functions, four macros and one MPE source. There are no effects and no sequencer. Instead of dozens of banks, "
             "the Push pads become the **castle**: eight coloured columns (Engine A, Engine B, Utility, Filters, Envelopes, LFOs, "
             "Random, Controls). Tap a cell to put its eight controls on the encoders. To modulate something, **hold a source pad and "
             "turn the control you want it to move**. There is no matrix to fill in. The sound engine started out as Orpiment's, "
             "an earlier attempt at the same brief, and everything you touch was redesigned.",
    "extra_images": [
        {"file": "golden-castle-pads", "caption": "Push pads on the Castle bank: the map (top six rows) and a one-octave keyboard"},
        {"file": "golden-castle-hold", "caption": "Push, holding LFO 1: the amounts it moves each control are shown in its colour (offline render)"},
        {"file": "golden-castle-mods", "caption": "Push, the Mods list of every routing (offline render)"},
        {"file": "golden-castle-wavetable", "caption": "Push, Wavetable engine, Table page (offline render)"},
        {"file": "golden-castle-modal", "caption": "Push, Modal engine, Collision page (offline render)"},
        {"file": "golden-castle-filter", "caption": "Push, Filter 1 (offline render)"},
        {"file": "golden-castle-perform", "caption": "Push, Perform bank (offline render)"},
        {"file": "golden-castle-sound", "caption": "Push, Sound bank: presets, user samples and memories (offline render)"},
        {"file": "golden-castle-face", "caption": "Live face: the map on the left, the sound side in the middle, modulators on the right (offline render)"},
        {"file": "golden-castle-face-armed", "caption": "Live face with LFO 1 armed: drag on any knob to set its depth (offline render)"},
    ],
    "quickstart": [
        "Drop `Golden Castle v0.1c.amxd` on a **fresh** MIDI track, in Live or on Push. Give it a few seconds to build its "
        "built-in sounds and tables.",
        "On Push, stay on the **Castle** bank. Tap pads in the top six rows to put a panel on the encoders. Play the bottom "
        "two rows as a keyboard.",
        "Hold **LFO 1** (LFOs column, top pad) and turn an encoder: LFO 1 now moves that control, by as much as you turned.",
        "Press **Mods** to see and edit every routing. Use the **Sound** bank for presets, memories and user samples.",
    ],
    "banks": [
        {"name": "Castle", "encoders": ["Castle 1", "Castle 2", "Castle 3", "Castle 4", "Castle 5", "Castle 6", "Castle 7", "Castle 8"],
         "buttons": ["Pads", "Mods", "Clear", "Prev Page", "Next Page", "Copy Engine", "Screen"],
         "note": "The eight encoders control whichever panel you picked on the pads. The screen names each one. In Mods they "
                 "become Select, Amount, Via and Source."},
        {"name": "Perform", "encoders": ["Macro 1", "Macro 2", "Macro 3", "Macro 4", "F1 Cutoff", "F2 Cutoff", "A Volume", "B Volume"],
         "buttons": ["Screen"], "note": "Real Live parameters, so Push can record their automation. The pads play normally here."},
        {"name": "Sound", "encoders": ["Preset", "Load Slot", "-", "-", "-", "-", "Group", "Number"],
         "buttons": ["Recall Memory", "Store Memory", "Undo Memory", "Screen"],
         "note": "**Recall** is button 2, **Store** 4, **Undo** 6 and **Screen** 8."},
    ],
    "workflow": [
        {"title": "the castle map",
         "text": "Columns, left to right: **Engine A** and **Engine B** (Main, then the engine's own 4 or 5 pages), **Utility** "
                 "(Noise 1, Noise 2, Osc), **Filters** (Filter 1, Filter 2, Routing), **Envelopes** (Amp Env, Env 2, Env 3, "
                 "Velocity, Key, Wheel), **LFOs** (LFO 1-3, Note Random, Bend), **Random** (Random 1-3) and **Controls** "
                 "(Macro 1-4, MPE, Play). The panel you're on lights white. **Prev/Next Page** step through every panel."},
        {"title": "hold a source, turn a knob",
         "text": "Hold any source pad (an envelope, LFO, random, Velocity, Key, Wheel, Note Random, Bend, a macro or MPE) and turn "
                 "an encoder. The turn sets how far that source moves the control, from -100 % to +100 %. Hold two sources to set "
                 "both at once. A tap without turning opens the source's own panel instead. **Clear** while holding removes that "
                 "source's routings on the panel shown. Routings turned back to 0 % disappear. There are 32 routings in all."},
        {"title": "mods list",
         "text": "**Mods** lists every routing in its source's colour. Encoder 1 selects, 2 sets the amount, 3 sets **Via** (a "
                 "second source that scales the amount, for example the mod wheel fading an LFO in) and 4 changes the source. "
                 "Clear deletes the selected routing."},
        {"title": "engines and cross-modulation",
         "text": "Each engine's **Main** panel holds Engine type, On, Coarse, Fine, Volume, Filter Mix, Key Track and **Mod "
                 "Source**. Set Mod Source to Other Engine and the other engine becomes the FM, phase or ring modulator. Each "
                 "type remembers its own page settings when you switch away and back. **Copy Engine** copies the shown engine "
                 "onto the other one."},
        {"title": "filters",
         "text": "16 types (Classic, Cluster, Phaser, Formant, Surgeon, Ripple, Reverb, Rage, LoFi, Comb and six analogue-style "
                 "models). Each source's **Filter Mix** sends it to Filter 1, Filter 2 or both, and **Routing** slides from "
                 "Parallel to Series."},
        {"title": "mpe",
         "text": "One MPE source, set on the MPE panel to Pressure, Slide or Note Bend, with Curve and Smooth. Hold the MPE pad and "
                 "turn to route it. The pad map has no pressure, so play MPE with **Pads** Off or from the Perform bank."},
        {"title": "on the live face",
         "text": "Click a map cell to show a panel. Sound panels appear in the middle, modulators on the right. Alt-click a source "
                 "cell, or click it in the source strip, to arm it, then drag on knobs to set depths. MODS and MEMORY swap the "
                 "right-hand side for the routing list or the memories and sample slots."},
        {"title": "user samples",
         "text": "On Push: choose **Load Slot**, press Swap, switch the lower-left display button from Device to Sample and load "
                 "a WAV or AIFF. In Live: MEMORY, click a slot, then drop a file on DROP SAMPLE. Then pick User 1-6 in a Sample "
                 "engine, on Noise 1/2 or as a Wavetable's table."},
    ],
    "gotchas": [
        "Castle-bank encoders work through hidden proxy controls. v0.1 and v0.1b stuck partway, and v0.1b could lock the "
        "device up. Use v0.1c.",
        "It hasn't been checked whether Castle-bank turns record as automation on Push. Use the Perform bank for automation.",
        "The Mac and Push each keep their own memories; there is no copying between them yet.",
    ],
    "sections": [
        {"label": "patch memories", "type": "notes", "data": [
            {"title": "256 memories",
             "text": "Sixteen groups, **A** to **P**, of sixteen numbers, all empty to begin with. On Push they are on the "
                     "**Sound** bank: turn **Group** and **Number**, then **Store** (button 4), **Recall** (button 2) or **Undo** "
                     "(button 6, and again to redo). In Live they are on the MEMORY page."},
            {"title": "what is stored",
             "text": "Every control and all 32 routings, except **Tune** (it belongs to the instrument, not the sound)."},
            {"title": "where they are kept",
             "text": "In `User Library/Patch Memories/Golden Castle.json`, shared by every Golden Castle on that machine."},
        ]},
        {"label": "sources", "type": "plain", "data": [
            "Arturia Pigments user manual (engines, utility, filters and modulators, used for the feature list and control names).",
            "The castle map, hold-to-modulate, the screens and the face are my own design. The sounds, tables and filter "
            "models are my own approximations, not Arturia's.",
            "Full manual: `Golden Castle v0.1c Manual.pdf` in the device folder.",
        ]},
    ],
})
