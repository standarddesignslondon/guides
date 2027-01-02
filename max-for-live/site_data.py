# -*- coding: utf-8 -*-
"""
Content for the Max for Live device guide.

Everything the site shows lives here. Edit a value, run `python3 build_site.py`,
refresh the page. Inline markup: **bold**, *italic*, `code`.

SUBJECT configures the site as a whole; ITEMS is one dict per device. The full
schema is documented in the reference-guide-site skill.
"""

SUBJECT = {
    "short": "max for live",
    "title": "max for live\ndevices",
    "subtitle": "user guide",
    "blurb": (
        "An aide-m\u00e9moire for the devices in the Max for Live folder \u2014 what "
        "every control does, how the Push 3 encoders are laid out, and the "
        "handful of things each one needs you to remember."
    ),
    "noun": "device",
    "noun_plural": "devices",
    "page_dir": "devices",
    "hub": "../index.html",
    "hub_label": "guides",
    "accent": "#ff4f00",
    "facets": [
        {"field": "kind", "label": "types", "all": "all types",
         "fact_label": "type"},
        {"field": "author", "label": "makers", "all": "everyone",
         "fact_label": "built by"},
    ],
}

ITEMS = []

# --------------------------------------------------------------------------
# CASCADE
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "cascade",
    "name": "Cascade",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "Complete · v1.1 Push screen awaiting test",
    "facts": {"version": "1.1", "push screen": "Live 13 / Max 9.2"},
    "folder": "Cascade Device",
    "extra_images": [{"file": "cascade-push", "caption": "Push 3 screen, Live 13 (rendered offline; Push's own font differs slightly)"}],
    "tagline": "Multi-tap machine — up to 64 echoes spread across a window "
               "you shape by hand.",
    "blurb":
        "An UltraTap-equivalent built from scratch. Rather than one delay time, "
        "Cascade scatters 1–64 taps across a **Length** window and lets you "
        "reshape their spacing (Spread), level contour (Taper) and stereo "
        "placement (Width). Add Feedback, Tone, Slurm and a Chop block in front "
        "and it runs from tight slapback through rhythmic clouds to full "
        "soundscape wash. Wet level is energy-normalised, so Taps and Taper "
        "change *character*, not loudness.",
    "quickstart": [
        "Drop `Cascade.amxd` on an audio track — drums or a short vocal phrase "
        "show it off best.",
        "Mix ~50, Taps 8, Length ~800 ms gives eight even echoes. That's the "
        "baseline everything else deforms.",
        "Sweep **Spread** to hear the taps bunch toward the end (+) or the "
        "start (−); **Taper** fades them down (+) or swells them up (−).",
        "For the soundscape: Taps 30+, Length 5 s, Slurm 80, Feedback 70, "
        "Taper −30, Tone −80.",
    ],
    "controls": [
        {
            "title": "Tap machine",
            "rows": [
                ["Length", "10 ms – 10 s (log)",
                 "The time over which all the taps are spaced. Dragging it "
                 "crossfades each tap to its new position (40 ms, equal-power) "
                 "so there is **no pitch shift and no judder**."],
                ["Taps", "1 – 64", "How many echoes fill the window."],
                ["Pre-delay", "0 – 1 s", "Silence before the first tap."],
                ["Spread", "±100",
                 "0 = even. Positive groups taps toward the end (speeding up), "
                 "negative toward the start (slowing down). Past ±50 the "
                 "spacing goes exponential."],
                ["Taper", "±100",
                 "Positive fades the taps down, negative fades them up "
                 "(reverse-ish). Past ±50 exponential."],
                ["Width", "±100",
                 "Alternating equal-power pans; the sign picks which side the "
                 "first tap lands on. 0 = centred, stereo input preserved."],
                ["Feedback", "0 – 100 %",
                 "The whole tap pattern repeats every Length. `tanh` in the "
                 "loop means it saturates rather than running away, even at 100."],
                ["Sync", "Free / Sync",
                 "Sync quantises Length, Pre-delay and the Chop LFO to note "
                 "values at Live's tempo (1/64 to 8 bars, incl. dotted and "
                 "triplet). The same dials keep working — values snap to the "
                 "grid. Swell/Trig envelope times stay free."],
            ],
        },
        {
            "title": "Signal",
            "rows": [
                ["Mix", "0 – 100 %", "100 = all wet. Gentle nonlinear taper."],
                ["In / Out", "−60 … +12 dB",
                 "In feeds wet **and** dry, as on the original."],
                ["Tone", "±100",
                 "Tilt at 700 Hz: negative darker taps, positive brighter "
                 "(±10 dB shelves). Wet only — the dry signal is untouched."],
                ["Slurm", "0 – 100 %",
                 "Slow multi-voice detune (~8–17 cents at full) plus "
                 "small-reverb diffusion. Taps lose their attacks and chorus "
                 "into a wash as it rises. 0 is exactly transparent."],
            ],
        },
        {
            "title": "Chop (pre-tap, wet input only)",
            "intro": "Chop happens *before* the tap machine, so feedback tails "
                     "are not re-chopped.",
            "rows": [
                ["Chop", "Off / Tri / Saw / Ramp / Sqr / S+H / Swell / Trig",
                 "Tri through S+H are tremolo LFOs. **Swell** removes attacks "
                 "so notes fade up. **Trig** lets each hit through then chokes "
                 "it; silence re-arms it."],
                ["Rate", "0 – 100",
                 "Multi-function: LFO speed 0.1–20 Hz; Swell rise 5 ms–2 s; "
                 "Trig release 10 ms–2 s. All log."],
                ["Sens", "0 – 100 %",
                 "Onset threshold for Swell and Trig — higher is more "
                 "sensitive. Ignored by the LFO modes."],
            ],
        },
        {
            "title": "Morph",
            "rows": [
                ["Morph", "0 – 100 %",
                 "Travels 12 sound parameters (everything except In/Out/Chop "
                 "mode/Sync) from the **current** dial positions toward the "
                 "stored B snapshot. 0 = dials live and exact; 100 = pinned to "
                 "B. Automate 0↔100 for the Hotswitch trick."],
                ["Set B", "button",
                 "Captures the current dial state as the B snapshot. Persists "
                 "with the Set."],
            ],
        },
    ],
    "banks": [
        {"name": "Machine", "encoders": ["Length", "Taps", "Predelay", "Spread", "Taper", "Width", "Feedbk", "Sync"], "buttons": ["Screen"]},
        {"name": "Perform", "encoders": ["Morph", "Mix", "Tone", "Slurm", "Chop", "Rate", "Sens"], "buttons": ["Set B", "Screen"], "note": "Set B on Push is momentary — it fires the snapshot capture and resets itself."},
        {"name": "Levels", "encoders": ["In", "Out"], "buttons": ["Screen"], "note": "**Screen** is the last button above the display (slot 8) in every bank: it switches between the device's own picture and Push's normal view."},
    ],
    "workflow": [
        {"title": "Length is a shape control, not a time control",
         "text": "Because each tap crossfades to its new position rather than "
                 "the read head travelling, you can drag Length live — even "
                 "with feedback up — and hear the echo pattern redistribute "
                 "smoothly. That's the whole point of the machine."},
        {"title": "The party trick",
         "text": "Square Chop + Slurm 60 + Feedback 60 + Taps 30 — chopped "
                 "fragments smear into rhythmic clouds."},
        {"title": "Morph as a performance move",
         "text": "Dial a sound, press Set B, twist the dials somewhere else, "
                 "then ride Morph. The journey survives a Set save/reload."},
    ],
    "gotchas": [
        "**Freeze after every rebuild.** `build_cascade.py` writes an "
        "*unfrozen* device; without a freeze the js can't be found and Morph "
        "is dead. Open in Live → Edit (spanner) → snowflake → Cmd+S.",
        "\"no function cur\" errors *at device load* are benign (messages beat "
        "the js compile). The same errors *after* load mean the freeze didn't "
        "happen.",
        "Never rescue a copy from an old Set — rebuild from the script instead.",
    ],
    "sections": [
        {"label": "push 3 screen", "type": "notes", "data": [
            {"title": "what it shows", "text": "**The cascade.** Time runs left to right from the input meter to the last echo. What you play flows along the middle (already Chopped) and lights each tap as it arrives. Each tap is a bar: up is its left-channel share, down its right. Width zig-zags them, Taper shortens them, Spread bunches them, Pre-delay shifts them right, Feedback adds fainter repeats a Length further on, Slurm blurs and wobbles them and Tone colours them from dark blue to warm gold. With Sync on the ruler counts beats. The right panel follows the bank: **Machine** shows the taps from above (stereo position against delay), **Perform** the Morph loom between A (the dials) and B (Set B) with the Chop shape and rate, **Levels** the In and Out meters and the Mix."},
            {"title": "the screen button", "text": "**Screen** is the last button above the display, in every bank. It switches between this picture and Push's normal view. Push still draws the encoder names and values on top of the picture, so turning an encoder works exactly as before."},
            {"title": "what it needs", "text": "Live 13 with Max 9.2 or later, and Push 3. Custom Push graphics are a Live 13 beta feature, so Ableton may still change how they work. The picture is drawn only while this device is the one showing on Push."},
            {"title": "not yet tried on push", "text": "Built and checked in the offline Push Screen Kit simulator on 23 Nov 2026 (the picture above is its render); not yet run in Live or on Push. The old version is kept beside the new one."},
        ]},
        {"label": "rebuilding", "type": "notes", "data": [
            "`python3 build_cascade_v11.py` builds v1.1 (the Push screen), already frozen with the morph and screen js embedded, so no freeze step. v1.0 is kept as `Cascade v1.0.amxd`. Don't run the old `build_cascade.py` on its own: it would write an unfrozen v1.0 over `Cascade.amxd`.",
        "`python3 build_cascade.py` builds `Cascade.amxd` + `Cascade.maxpat` "
        "from nothing and runs the wiring post-checks. Then **freeze**.",
        "`python3 sim_cascade.py` is an offline mirror of the DSP maths — run "
        "it after any change to the gen~ code."
        ]},
    ],
})

# --------------------------------------------------------------------------
# MICROCOSMOS
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "microcosmos",
    "name": "Microcosmos",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "Complete — v1.1 Push screen",
    "facts": {"version": "1.1", "push screen": "Live 13 / Max 9.2"},
    "folder": "Microcosmos Device",
    "extra_images": [{"file": "microcosmos-push", "caption": "Push 3 screen, Live 13 (rendered offline; Push's own font differs slightly)"}],
    "tagline": "Replica of the Hologram Microcosm pedal — 11 granular / loop "
               "effects, 44 variations, and a 30-second phrase looper.",
    "blurb":
        "Eleven effects in four families (Micro Loop, Granules, Glitch, "
        "Multidelay), each with four variations, sitting in front of a post "
        "section of pitch modulation, four-mode reverb and a master filter. "
        "**Activity** and **Repeats** are the two macros that reshape whatever "
        "effect you're in. Tempo follows Live. The signal path is engines → "
        "pitch mod → reverb (Space) → filter → mix.",
    "quickstart": [
        "Drop `Microcosmos.amxd` on an audio track and play something.",
        "Turn **Effect** and **Variation** — that's most of it.",
        "**Activity** = more of whatever this effect does. **Repeats** = how "
        "long it goes on for.",
        "**Subdiv** sets the musical grid the effect works on (and the Hold "
        "capture length).",
    ],
    "controls": [
        {
            "title": "Engine",
            "rows": [
                ["Effect",
                 "Mosaic · Seq · Glide · Haze · Tunnel · Strum · Blocks · "
                 "Intrpt · Arp · Pattern · Warp",
                 "Manual order — the four families are Micro Loop (1–3), "
                 "Granules (4–6), Glitch (7–9), Multidelay (10–11)."],
                ["Variation", "A / B / C / D", "Four per effect, 44 in total."],
                ["Subdiv", "1/4 – 8x",
                 "The effect's musical grid: loop lengths, tap spacing, step "
                 "sizes, and the Hold capture length."],
                ["Activity", "0 – 100",
                 "The \"more of what this effect does\" macro — voices, "
                 "density, glide rate, manipulation or step count depending on "
                 "the effect."],
                ["Repeats", "0 – 100",
                 "The \"how long it goes on\" macro — feedback, loop decay, or "
                 "burst frequency in Interrupt."],
                ["Direction", "Fwd / Rev",
                 "Reverse playback of the effect engines — backwards grains "
                 "and loops at true pitch."],
                ["Shape", "Rise / Flat / Fall / Tri",
                 "Gain contour across voices/taps; the glide pattern in Glide."],
                ["Hold", "toggle",
                 "Freezes the last Subdiv of input and loops it into the "
                 "engines indefinitely. Dry stays live so you play on top. "
                 "Cleared when the looper activates."],
            ],
        },
        {
            "title": "Post section",
            "rows": [
                ["Space", "0 – 100", "Wet ↔ reverb blend. 100 % = reverb only."],
                ["Reverb", "Room / Dark / Hall / Amb",
                 "Fixed-geometry tank; switchable mid-tail without clicks."],
                ["Filter / Reso", "0 – 100",
                 "Master resonant low-pass at the end of the chain. 100 = "
                 "bypass, 0 kills the wet."],
                ["Mod Depth / Mod Rate", "0 – 100 · 0.1–8 Hz",
                 "Pitch modulation: 0 = off and exactly transparent, through "
                 "chorus, to a ±4.6-semitone wobble."],
                ["Mix", "0 – 100",
                 "Dry/wet crossfade. 100 % mutes the dry, so Interrupt truly "
                 "interrupts — as on the pedal."],
                ["Eff Vol", "−60 … +12 dB", "Wet master volume."],
            ],
        },
        {
            "title": "Phrase looper (30 s stereo + overdub layer)",
            "intro": "The round light beside the PHRASE LOOPER label is the "
                     "pedal's indicator LED: **red = recording, green = "
                     "playing, amber = overdub, off = empty or stopped**.",
            "rows": [
                ["Looper", "Off / On",
                 "Master on/off for the looper. Turning it on clears Hold."],
                ["Rec", "footswitch-style",
                 "Empty → **Recording** (capturing silently) → press again: "
                 "loop closes and **Playing** starts → again: **Overdub** → "
                 "again: back to Playing. From Stopped, Rec resumes playback."],
                ["Stop / Undo / Erase", "buttons",
                 "Stop keeps the loop. Undo wipes overdubs, leaving the first "
                 "phrase. Erase clears everything."],
                ["Loop Spd", "1/4x – 4x", "Playback speed of the loop."],
                ["Loop Dir", "Fwd / Rev", "Loop playback direction."],
                ["Loop Lvl", "0 – 100", "Loop return level."],
                ["Routing", "Post / Pre",
                 "**Post** records the wet — layer different effects per pass. "
                 "**Pre** records dry and replays it through the engines, so "
                 "tweaking knobs reprocesses the loop."],
                ["Quantize", "Free / Quant",
                 "Rounds the loop to Live's beat grid when it closes."],
                ["Loop Only", "FX / Loop",
                 "Mutes the engines; the loop passes through the post section "
                 "alone."],
            ],
        },
    ],
    "banks": [
        {"name": "Engine", "encoders": ["Effect", "Var", "Subdiv", "Activity", "Repeats", "Mix", "Shape", "Dir"], "buttons": ["Screen"]},
        {"name": "Post", "encoders": ["Filter", "Reso", "Space", "Reverb", "MDepth", "MRate", "EffVol"], "buttons": ["Hold", "Screen"]},
        {"name": "Looper", "encoders": ["LoopSpd", "LoopDir", "LoopLvl", "Routing", "Quant", "LoopOnly"], "buttons": ["Looper", "Rec", "Stop", "Undo", "Erase", "Screen"], "note": "Button rows start at slot 2 — Push 3 reserves the leftmost top-row button for the device name. **Screen** is the last button above the display (slot 8) in every bank: it switches between the device's own picture and Push's normal view."},
    ],
    "workflow": [
        {"title": "To record a NEW phrase over an old one, Erase first",
         "text": "Like the pedal, pressing Rec on an existing loop means "
                 "overdub or resume — never re-record."},
        {"title": "The two routing modes are different instruments",
         "text": "Post-routing layers finished sounds pass by pass. "
                 "Pre-routing keeps the loop dry, so every knob move "
                 "reprocesses the whole phrase live."},
        {"title": "The eleven effects, briefly",
         "text": "**Mosaic** layered octave-stacked loopers · **Seq** 8-step "
                 "slice sequencer · **Glide** four loopers gliding in pitch · "
                 "**Haze** grain cloud · **Tunnel** three drone micro-loopers · "
                 "**Strum** repeats of the last note onset · **Blocks** step "
                 "glitch rearranger · **Intrpt** clean passthrough interrupted "
                 "by micro-montage bursts · **Arp** arpeggiates slices of the "
                 "last 8 onsets · **Pattern** multi-tap in 4 rhythms · **Warp** "
                 "multi-tap with per-tap treatments."},
    ],
    "gotchas": [
        "The looper is 30 s at 48 kHz and drops proportionally at higher "
        "sample rates — it's sized to stay under gen~'s per-device memory "
        "ceiling. Going bigger makes Live silently bypass the device (knobs "
        "inert, audio dry: that's the tell).",
        "**Strum** waits for a note onset before it does anything.",
        "Push banks are baked statically into the device file, so they exist "
        "before Push scans the device — fresh adds, Set loads and Push "
        "reconnects all show the same layout.",
        "Not replicated on purpose: the 16 preset slots (Live's presets cover "
        "it), expression pedal, MIDI CC map, bypass/trails modes, and the "
        "Burst looper mode.",
    ],
    "sections": [
        {"label": "push 3 screen", "type": "notes", "data": [
            {"title": "what it shows",
             "text": "An **orrery** of the engine: the effect's category and name with its variation (A to D) and subdivision on the left, the voices orbiting in the middle, and the phrase looper drawn as a **turntable** on the right with its state, length, speed and routing."},
            {"title": "the screen button",
             "text": "**Screen** is the last button above the display, in every bank. It switches between this picture and Push's normal view. Push still draws the encoder names and values on top of the picture, so turning an encoder works exactly as before."},
            {"title": "what it needs",
             "text": "Live 13 with Max 9.2 or later, and Push 3, tethered or standalone. Custom Push graphics are a Live 13 beta feature, so Ableton may still change how they work. The picture is drawn only while this device is the one showing on Push."},
            {"title": "confirmed on push",
             "text": "Simon has run this screen on Push 3 (23 Nov 2026). The picture above is the offline render from the Push Screen Kit simulator."},
        ]},
        {"label": "rebuilding", "type": "notes", "data": [
        "`python3 build_microcosmos_v11.py` builds v1.1: the stage-8 device plus the Push screen (gen~ streams an 80-slot display frame into the screen js). v1.1 is frozen at build because of that js; v1.0 is kept as `Microcosmos v1.0.amxd`. The older build scripts beside it rebuild earlier versions and overwrite `Microcosmos.amxd`, so run this one last.",
        "`python3 build_microcosmos.py` regenerates the `.amxd` + `.maxpat` "
        "with full validation. **No freeze is ever needed** — there's no "
        "external js anywhere.",
        "`python3 sim_microcosmos.py` runs 15 suites / 102 checks mirroring "
        "the DSP maths.",
        "Never rescue a copy from an old Live Set — rebuild instead.",
    ]}],
})

# --------------------------------------------------------------------------
# KURZWELLEN
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "kurzwellen",
    "name": "Kurzwellen",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "Complete · v1.2 crash fix + Push screen, awaiting test",
    "facts": {"version": "1.2", "push screen": "Live 13 / Max 9.2"},
    "folder": "Kurzwellen Device",
    "extra_images": [{"file": "kurzwellen-push", "caption": "Push 3 screen, Live 13 (rendered offline; Push's own font differs slightly)"}],
    "tagline": "Shortwave-radio simulator \u2014 makes anything sound like it is "
               "being received rather than played.",
    "blurb":
        "Not another tape device. Tape degradation is **mechanical**; shortwave "
        "degradation is **atmospheric**, and the signatures are completely "
        "different \u2014 multipath comb filtering that sweeps as the ionosphere "
        "moves, fades that an AGC chases back up, a receiver hissing into its "
        "own noise floor, and interference arriving in bursts. Nine modules, "
        "each with a toggle and an amount, all breathing together under one "
        "shared drift source: the coherence of everything degrading *at the "
        "same time* is what sells it. Named for Stockhausen's *Kurzwellen* "
        "(1968), for players with shortwave receivers.",
    "quickstart": [
        "Drop `Kurzwellen.amxd` on an audio track. Play something with a voice "
        "in it.",
        "That's most of it \u2014 the defaults are the classic \"voice on a "
        "distant station\".",
        "**Bandwidth** is how much radio. **Fade** is how much ionosphere.",
        "**Shape** and **Depth** set how the whole device moves. Depth 0 "
        "freezes everything and costs nothing in level.",
    ],
    "controls": [
        {
            "title": "Receiver",
            "intro": "The chain models propagation then reception: "
                     "Width \u2192 Tune \u2192 Fade \u2192 Band \u2192 Grit "
                     "\u2192 AGC \u2192 Events \u2192 +Het \u2192 Mix.",
            "rows": [
                ["Bandwidth", "1.0 \u2013 8.0 kHz",
                 "The IF filter, and the thing that makes it a radio. Fixed "
                 "90 Hz high-pass plus a 4-pole low-pass, 24 dB/oct \u2014 "
                 "shortwave sounds *band-limited*, not merely darkened. Always "
                 "on; there is no bypass."],
                ["Width", "0 \u2013 100",
                 "Stereo \u2192 mono collapse. 100 is bit-exact passthrough, 0 "
                 "is full L+R mono. Defaults to 0 because real shortwave is "
                 "mono."],
                ["Mix", "0 \u2013 100",
                 "Dry/wet. 100 mutes the dry entirely \u2014 this is usually an "
                 "insert \"make it radio\" effect, so that is the default."],
            ],
        },
        {
            "title": "Ionosphere",
            "rows": [
                ["Fade", "0 \u2013 100 + toggle",
                 "Multipath. Direct plus two delayed copies (0.7 and 1.9 ms) "
                 "whose times and gains drift independently, making a slowly "
                 "sweeping comb \u2014 the hollow, almost-reverby character. "
                 "Plus a flat fade of up to \u221214 dB on the slowest drift "
                 "phase. Sets blend only; **Depth** sets how far things move."],
                ["Tune", "\u2212150 \u2026 +150 Hz + toggle",
                 "A **frequency** shifter, not a pitch shifter: every partial "
                 "moves by a fixed number of Hz, so the harmonic series goes "
                 "inharmonic. That is the queasy metallic sound of a mistuned "
                 "SSB receiver. Centre-detented \u2014 \u00b12 Hz snaps to "
                 "zero, and at zero it is exactly zero."],
            ],
        },
        {
            "title": "Detector and gain",
            "rows": [
                ["Grit", "0 \u2013 100 + toggle",
                 "Detector distortion plus signal-correlated noise. The noise "
                 "is multiplied by the input envelope, so it makes the *signal* "
                 "gritty and dies when the input stops \u2014 it will not fight "
                 "anything layered underneath. Subtle around 20\u201335, proper "
                 "AM overmodulation crunch at 100."],
                ["AGC", "0 \u2013 100 + toggle",
                 "The receiver's gain stage. Boost only, up to +18 dB, slewing "
                 "down fast and up slowly. That recovery lag is the breathing, "
                 "and it is what chases Fade's flat fades back up \u2014 "
                 "blooming slightly loud before it settles."],
            ],
        },
        {
            "title": "Interference",
            "rows": [
                ["Events", "0 \u2013 100 + toggle",
                 "Density, from roughly one every 20 s at 10 to one every "
                 "1.5 s at 100. Three types, weighted 4/2/2: **Dropout** "
                 "(ducks 20\u201340 dB for 60\u2013400 ms, and dips the AGC "
                 "detector too, so you get a swell afterwards), **Crash** "
                 "(band-passed noise burst, 80\u2013300 ms decay, louder at "
                 "higher density) and **Flutter** (200\u2013600 ms of "
                 "8\u201320 Hz shallow AM, 6 dB deep)."],
                ["Hetero", "0 \u2013 100 + toggle",
                 "The adjacent-carrier whistle. One sine wandering 400\u20132800 "
                 "Hz with a slow amplitude wobble so it never sounds like a "
                 "test tone. **Defaults off.**"],
            ],
        },
        {
            "title": "Conditions",
            "intro": "One generator with eight decorrelated output phases, one "
                     "per consumer \u2014 not eight LFOs. Everything degrades "
                     "together, which is the whole illusion.",
            "rows": [
                ["Shape", "Sine / Drift / Jump / Iono",
                 "**Sine** plain LFO, predictable. **Drift** smoothed random "
                 "walk \u2014 the default, and the one that sounds most like "
                 "real propagation. **Jump** sample-and-hold steps. **Iono** "
                 "Drift with sudden lurches every 10\u201330 s, which also "
                 "double the event rate for about a second afterwards."],
                ["Rate", "0.02 \u2013 2 Hz",
                 "Log-scaled. The flat fade deliberately rides the slowest "
                 "phase, so at the default 0.12 Hz it takes around 25 seconds "
                 "to come round."],
                ["Depth", "0 \u2013 100",
                 "Scales every consumer's modulation span. 0 freezes all drift "
                 "\u2014 still filtered and gritty, but stationary \u2014 and "
                 "costs exactly nothing in level."],
            ],
        },
    ],
    "banks": [
        {"name": "Signal", "encoders": ["BandW", "Fade", "Tune", "Grit", "AGC", "Events", "Hetero", "Mix"], "buttons": ["Screen"]},
        {"name": "Conditions", "encoders": ["Shape", "Rate", "Depth", "Width"], "buttons": ["FadeOn", "TuneOn", "GritOn", "AGCOn", "EvtsOn", "HetOn", "Screen"], "note": "Button rows start at slot 2 — Push 3 reserves the leftmost top-row button for the device name. **Screen** is the last button above the display (slot 8) in every bank: it switches between the device's own picture and Push's normal view."},
    ],
    "workflow": [
        {"title": "It processes only what you feed it",
         "text": "There is no background static bed \u2014 that was left out on "
                 "purpose. Layer real atmosphere from the **SW Radio** device "
                 "underneath if you want it. What Kurzwellen *does* generate is "
                 "receiver behaviour: correlated detector noise, AGC hiss, "
                 "static crashes and the heterodyne whistle."},
        {"title": "Set the weather first, then the radio",
         "text": "Shape, Rate and Depth decide how the whole device moves; the "
                 "module amounts decide how much of each symptom you hear. "
                 "Getting the Conditions right first makes the rest quick."},
        {"title": "Iono is the one to reach for when it feels too even",
         "text": "Lurches arrive every 10\u201330 s and drag everything with "
                 "them, and they double the event rate while they last. Bad "
                 "conditions cluster; that is what stops long passages sounding "
                 "like an LFO."},
        {"title": "The whistle re-tunes itself in Jump and Iono",
         "text": "It rides the same Conditions phase everything else does, so "
                 "when that phase steps, the whistle steps with it \u2014 like "
                 "a neighbouring station being retuned. No separate control for "
                 "it."},
    ],
    "gotchas": [
        "**AGC only boosts.** On a signal already above its target it correctly "
        "sits at unity and does nothing \u2014 that is what an AGC does, not a "
        "fault. It earns its keep on quieter material and on anything Fade is "
        "already pulling down.",
        "**With AGC on, silence does not go fully silent.** The receiver turns "
        "itself up into its own noise floor between phrases: about \u221255 dB "
        "at the default 45, rising to a \u221230 dB ceiling at 100. Turn AGC "
        "off if that is a nuisance.",
        "**Width does not deepen Fade's comb**, despite what you might expect. "
        "Fade processes left and right with shared control signals, so each "
        "channel gets an identically-defined comb whatever the source "
        "correlation \u2014 measured, it is 10.7 dB at Width 0 against 10.8 dB "
        "at Width 100. Width is a stereo-image utility, nothing more.",
        "**Tune's wander scales with the dial.** At centre it is exactly 0 Hz. "
        "That is deliberate: applied at centre the wander was the entire shift, "
        "and \u00b16.6 Hz is 93 cents on a 120 Hz voice \u2014 nearly a "
        "semitone of wobble.",
        "Every module is bit-exact transparent at amount 0 or toggle off. All "
        "eight of them, verified individually and together.",
    ],
    "sections": [
        {"label": "push 3 screen", "type": "notes", "data": [
            {"title": "what it shows", "text": "**The path the signal takes.** Left, a night-time cross-section of the world: the transmitter sends the input up to the ionosphere, which bends it back down to the receiver aerial. The ionosphere is drawn from the real Conditions generator: its height follows the slow flat-fade phase, its ripples move with Rate and grow with Depth, and an Iono lurch sends a shock along it. With Fade on, the two delayed multipath rays bounce higher in the layer the longer their real delay. The events happen in the picture: a dropout breaks the rays up, a static crash is lightning with a sky flash, flutter is aurora above the layer, and Hetero adds a second station on the horizon, whistling at its real frequency. Right, the receiver: a **magic-eye** tube (signal strength, closing on a dropout) with the AGC's real gain, the glass tuning dial with the real frequency shift, the IF passband from Bandwidth with the grit in it and the het whistle as a spike, and a lamp for each module."},
            {"title": "the screen button", "text": "**Screen** is the last button above the display, in every bank. It switches between this picture and Push's normal view. Push still draws the encoder names and values on top of the picture, so turning an encoder works exactly as before."},
            {"title": "what it needs", "text": "Live 13 with Max 9.2 or later, and Push 3. Custom Push graphics are a Live 13 beta feature, so Ableton may still change how they work. The picture is drawn only while this device is the one showing on Push."},
            {"title": "not yet tried on push", "text": "Built and checked in the offline Push Screen Kit simulator on 23 Nov 2026 (the picture above is its render); not yet run in Live or on Push. The old version is kept beside the new one."},
        ]},
        {"label": "rebuilding", "type": "notes", "data": [
            "`python3 build_kurzwellen_v12.py` builds v1.2: v1.1 plus the static-crash fix (Grit's envelope variable renamed from `ea` to `gea`, which had been overwriting the Events amount, so crashes were about 30 dB quieter than designed). v1.1 is kept as `Kurzwellen v1.1.amxd`. Run it last: the v1.1 script would write the unfixed version over `Kurzwellen.amxd`.",
            "`python3 build_kurzwellen_v11.py` builds v1.1 from `Kurzwellen v1.0.amxd` with `Push Screen Kit/pushscreen_genfx.py`: 18 report outlets for the screen (the sound is unchanged), frozen.",
        "`python3 build_kurzwellen.py` regenerates the `.amxd` + `.maxpat` with "
        "full validation. **No freeze is ever needed** \u2014 there is no "
        "external js anywhere.",
        "`python3 sim_kurzwellen.py` runs 11 suites mirroring the DSP maths "
        "(about 150 s). `--full` adds the 60 s stability soak.",
        "Rebuilding from the script alone into an empty folder produces "
        "byte-identical files. Never rescue a copy from an old Live Set."
        ]},
    ],
})

# --------------------------------------------------------------------------
# PULSOGRAPH
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "pulsograph",
    "name": "Pulsograph",
    "kind": "Instrument",
    "author": "Claude",
    "status": "Complete · v1.1 Push screen awaiting test",
    "facts": {"version": "1.1", "push screen": "Live 13 / Max 9.2"},
    "folder": "Pulsograph Device",
    "extra_images": [{"file": "pulsograph-push", "caption": "Push 3 screen, Live 13 (rendered offline; Push's own font differs slightly)"}],
    "tagline": "Early-electronic rhythm machine — four synthesis lanes on a "
               "32-step grid that drifts like a real motor.",
    "blurb":
        "Four lane voices, each able to be any of four classes (Thud, Tick, "
        "Burst, Odd), sequenced on a 32-step grid with per-lane length, "
        "direction and rate. Timing is sample-accurate inside gen~ and derived "
        "from Live's transport, so loops and relocates resync for free — but "
        "**Drift** lets the whole thing breathe against the grid like a "
        "machine with a motor. Add per-lane Grit, slow parameter wander (Var), "
        "a delay circuit and hum/hiss, and it exports to audio or MIDI.",
    "quickstart": [
        "Drop `Pulsograph.amxd` on a MIDI track. The face is cream; the grid "
        "is top-left.",
        "Click cells on lane 1 and press play. Click cycles a cell: off → red "
        "(on) → dark (accent) → off. Drag to paint.",
        "**Alt-click** (or ctrl-click) a cell to move the red bracket — that's "
        "the lane's loop length. Set lanes to 16 / 12 / 13 / 8 and a phasing "
        "polyrhythm develops.",
        "**Shift-drag vertically** on a cell to pitch that step ±12 semitones "
        "around the lane's Tune. A tick mark appears in the cell.",
        "Notes **36–39** (C1–D#1) fire lanes 1–4 from pads, merged with the "
        "internal sequence.",
    ],
    "controls": [
        {
            "title": "Per lane (×4)",
            "intro": "Tune, Tone and Decay are **class-relative** — the same "
                     "dial means something different per class.",
            "rows": [
                ["Class", "Thud / Tick / Burst / Odd",
                 "The lane's synthesis engine. Changing it while playing may "
                 "cut or morph a ringing tail — that's fine."],
                ["Tune", "class-relative",
                 "Thud: pitch 30–120 Hz · Tick: ping 1.5–8.5 kHz · Burst: band "
                 "centre 200 Hz–4 kHz · Odd: carrier 80–1280 Hz."],
                ["Tone", "class-relative",
                 "Thud: harmonic drive (sine → square-ish) · Tick: sine ping ↔ "
                 "noise click · Burst: filter resonance · Odd: ring-mod ratio "
                 "0.5–7, non-integer."],
                ["Decay", "0 – 1", "Length of the hit."],
                ["Level", "0 – 1", "Lane level. At 0 the lane is silent "
                 "whatever Var is doing (the wander is multiplicative)."],
                ["Grit", "0 – 1",
                 "Decimation down to ~2 kHz sample-hold, quantisation to ~4 "
                 "bits, sporadic static crackle and a dusty tail. Exactly "
                 "transparent at 0."],
                ["Var", "0 – 1",
                 "How far Tune, Tone, Decay and Level may slowly wander "
                 "(5–8 s memory), independently. At 0.15 the lane subtly "
                 "changes over a minute; at 1 it wanders far from the dials — "
                 "which themselves don't move."],
            ],
        },
        {
            "title": "Grid (per lane)",
            "rows": [
                ["Length", "1 – 32 steps", "Alt-click a cell to set it."],
                ["End mode", "`>` loop / `<>` ping-pong",
                 "Ping-pong bounces; endpoints play once per cycle."],
                ["Rate", "x2 x1 /2 /3 /4 /6 /8", "Multiplier on 16ths. `/3` "
                 "against `x1` gives a dotted-8th feel."],
                ["Step offsets", "±12 semitones",
                 "Shift-drag a cell. Class-relative, applied at fire time. MIDI "
                 "pad hits ignore offsets and always play the lane's dialled "
                 "tune."],
            ],
        },
        {
            "title": "Delay circuit",
            "rows": [
                ["Mode", "Steps / Time",
                 "**Steps**: delay = n × one 32nd at Live's tempo, on the same "
                 "grid the sequencer walks. **Time**: dialled directly."],
                ["Steps", "1 – 32",
                 "n = 3 against 16ths is the classic dotted echo; 5 or 7 give "
                 "polyrhythmic echoes."],
                ["Time", "0.1 – 1000 ms (log)",
                 "Sub-millisecond turns the circuit into a comb "
                 "filter/resonator — try high Feedback and Wet with a Tick lane."],
                ["Feedback", "0 – 0.95",
                 "One-pole lowpass + `tanh` per pass: repeats get duller and "
                 "rounder, never louder."],
                ["Wet / Tone", "0 – 1", "Wet 0 is exactly the dry machine. Tone "
                 "sets loop darkness."],
                ["Grit", "0 – 1",
                 "The same dirt, but **inside** the feedback loop, so it "
                 "compounds per repeat."],
            ],
        },
        {
            "title": "Master & export",
            "rows": [
                ["Volume", "0 – 1", "Master level."],
                ["Drift", "0 – 1",
                 "Sequencer hits land late by a wandering few ms — one slow "
                 "shared motor curve (~2 s memory) plus tiny per-hit jitter, "
                 "0–~20 ms. **MIDI hits are never drifted** — you're playing "
                 "those. 0 = sample-tight."],
                ["Electricity", "0 – 1",
                 "Always-present 50 Hz hum + harmonics, hiss bed, faint "
                 "supply-sag ripple, and extra drive into the master "
                 "saturation. The hum bed is *not* sent to the delay — it's "
                 "chassis, not signal."],
                ["Bars", "1 – 8", "Export length."],
                ["To MIDI", "button",
                 "Writes the grid as a MIDI clip in this track's first empty "
                 "Session slot. Notes 36–39, accents = velocity 127, plain = "
                 "88. Lengths, modes and rates are flattened over n bars."],
                ["Bounce", "button",
                 "Transport must be running. Records the device's actual "
                 "output — drift, grit, hum, delay — from the next bar for n "
                 "bars, writes a wav, then creates a new audio track with the "
                 "clip. Press again mid-bounce to cancel."],
            ],
        },
    ],
    "banks": [
        {"name": "Lane1", "encoders": ["Class", "Tune", "Tone", "Decay", "Level", "Grit", "Var"], "buttons": ["Screen"]},
        {"name": "Lane2", "encoders": ["Class", "Tune", "Tone", "Decay", "Level", "Grit", "Var"], "buttons": ["Screen"]},
        {"name": "Lane3", "encoders": ["Class", "Tune", "Tone", "Decay", "Level", "Grit", "Var"], "buttons": ["Screen"]},
        {"name": "Lane4", "encoders": ["Class", "Tune", "Tone", "Decay", "Level", "Grit", "Var"], "buttons": ["Screen"]},
        {"name": "Delay", "encoders": ["DMode", "DSteps", "DTime", "DFdbk", "DWet", "DTone", "DGrit"], "buttons": ["Screen"]},
        {"name": "Master", "encoders": ["Volume", "Drift", "Elec", "Bars", "Source"], "buttons": ["To MIDI", "Bounce", "Screen"], "note": "Lanes never straddle banks — one lane per page. Buttons are momentary and self-resetting. Button rows start at slot 2 — Push 3 reserves the leftmost top-row button for the device name. **Screen** is the last button above the display (slot 8) in every bank: it switches between the device's own picture and Push's normal view."},
    ],
    "workflow": [
        {"title": "Polyrhythm comes from lane lengths, not from the grid",
         "text": "Different lengths per lane phase against each other. Add "
                 "per-lane Rate dividers on top and complex patterns fall out "
                 "of very few clicks."},
        {"title": "Var is what makes it a piece rather than a loop",
         "text": "Small Var values (~0.15) make a lane drift in character over "
                 "a minute or two without you touching anything. It's the "
                 "difference between a pattern and a performance."},
        {"title": "Bounce captures the imperfections",
         "text": "To MIDI gives you the notes; Bounce gives you the actual "
                 "sound including drift, hum and delay. If you play the "
                 "exported MIDI clip on the same track it will retrigger the "
                 "lanes — mute them (Level 0) or move the clip elsewhere."},
    ],
    "gotchas": [
        "**Freeze required from stage 2 on** — there's external js. Rebuild → "
        "Edit in Max → snowflake → Cmd+S. A blank/white grid area means the "
        "device isn't frozen.",
        "\"no function beats\" errors at the *top* of the Max console are "
        "benign — messages arriving before the js engines compile.",
        "Bounces land in **`~/Music/Pulsograph`** — create that folder once in "
        "Finder; the device can't make it.",
        "Don't change tempo mid-bounce.",
    ],
    "sections": [
        {"label": "push 3 screen", "type": "notes", "data": [
            {"title": "what it shows", "text": "A **pen chart recorder**. Dark chart paper scrolls with the song, bar numbers along the bottom, and four pens ink every hit as a little trace of its voice: THUD a slowing swing, TICK a needle, BURST a scribble, ODD a beating pattern. Height is Level and accent, length is Decay, swing rate is Tune, shape is Tone; Grit steps and crackles the trace, Var varies each hit, delay echoes trail behind, Drift nudges hits off the grid lines (drawn twice as large as heard) and Electricity adds hum. Ahead of the pens the coming steps are punched into the paper (filled = accent, a tick = that lane's loop restarting). The right panel follows the bank: a lane's voice as a large specimen trace, the echo train (Delay), or the motor, mains, volume and pattern source (Master). The pens lift when the transport stops."},
            {"title": "pattern from a clip", "text": "**Source** (Master bank, knob 5; on the face under BOUNCE) chooses **Grid** or **Clip**. Clip reads the MIDI clip playing on Pulsograph's track, so the pattern can be made on Push: notes 36–39 map straight to lanes 1–4, otherwise the clip's pitches, lowest first, become lanes 1–4. Velocity 101 or more is an accent; up to 32 sixteenths (2 bars). No clip playing gives an empty pattern. Entering Clip sets every lane to loop at x1; in Clip mode the grid shows FROM CLIP, can't be clicked, and MIDI notes 36–39 stop triggering lanes so the clip doesn't play twice. The hand-made grid is overwritten by the clip."},
            {"title": "the screen button", "text": "**Screen** is the last button above the display, in every bank. It switches between this picture and Push's normal view. Push still draws the encoder names and values on top of the picture, so turning an encoder works exactly as before."},
            {"title": "what it needs", "text": "Live 13 with Max 9.2 or later, and Push 3. Custom Push graphics are a Live 13 beta feature, so Ableton may still change how they work. The picture is drawn only while this device is the one showing on Push."},
            {"title": "not yet tried on push", "text": "Built and checked in the offline Push Screen Kit simulator on 23 Nov 2026 (the picture above is its render); not yet run in Live or on Push. The old version is kept beside the new one."},
        ]},
        {"label": "rebuilding", "type": "notes", "data": [
            "`python3 build_pulsograph_v11.py` builds v1.1 (Push screen + pattern from a clip), already frozen with all four js files embedded. v1.0 is kept as `Pulsograph v1.0.amxd`. Don't run the old `build_pulsograph.py` on its own: it would overwrite `Pulsograph.amxd` with an unfrozen v1.0.",
        "`python3 build_pulsograph.py`, then add to Live and **freeze**.",
        "Offline checks: `sim_voice.py`, `sim_seq.py`, `sim_drift.py`, "
        "`sim_delay.py`, `sim_grit.py`, plus `node test_grid_node.js` and "
        "`node test_export_node.js`."
        ]},
    ],
})

# --------------------------------------------------------------------------
# ORAM
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "oram",
    "name": "ORAM",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "Stages 1–5 passed · 6a–6d awaiting test · v1.1 Push screen awaiting test",
    "facts": {"version": "1.1", "push screen": "Live 13 / Max 9.2"},
    "folder": "ORAM Device",
    "extra_images": [{"file": "oram-push", "caption": "Push 3 screen, Live 13 (rendered offline; Push's own font differs slightly)"}],
    "tagline": "Drawn sound after Daphne Oram's Oramics — paint film strips "
               "and the machine performs them.",
    "blurb":
        "Four voices read single-cycle waveforms (\"slides\") from a 128-strong "
        "library; seven painted lanes (\"film strips\") drive pitch, vibrato, "
        "four voice volumes and a reverb send across a bar-synced loop. It also "
        "listens: **Capture** turns whatever is playing into a new slide, and "
        "**To Score** transcribes a phrase you just played straight into the "
        "strips. Then you vandalise the drawing.",
    "quickstart": [
        "Drop `ORAM.amxd` on an audio track — it's an audio effect so it can "
        "hear the instrument before it.",
        "Pick slides for the four voices; set **Freq** and the Gains to hear "
        "the drone.",
        "**Open Editor** → a floating window with seven painted lanes. Draw "
        "freehand with the mouse.",
        "Turn **Scan** on and start the transport: the strips drive the engine, "
        "looping over **Bars**. Scan off returns to Freq/dial behaviour.",
        "Play a phrase into the track, then press **To Score** — the editor "
        "opens with your phrase drawn into Pitch and Vol 1.",
    ],
    "controls": [
        {
            "title": "Voices",
            "rows": [
                ["Slide 1–4", "1 – 256",
                 "Which single-cycle waveform each voice reads. The library is "
                 "128 starter slides; captured ones continue from 129."],
                ["Gain 1–4", "0 – 1", "Per-voice trim. Still active in Scan "
                 "mode — the volume lanes multiply these."],
                ["Freq", "20 – 2000 Hz",
                 "The drone pitch when **Scan** is off."],
                ["Master", "0 – 1",
                 "Overall level. Scales dry **and** the chamber send."],
                ["Scan", "Off / On",
                 "On = the painted strips drive the engine, bar-synced to "
                 "Live's transport. Off = Freq and the dials work alone."],
                ["Bars", "1 / 2 / 4 / 8",
                 "Strip length. The drawing always spans the whole loop, so "
                 "dropping from 4 to 1 plays the same drawing four times as "
                 "fast."],
            ],
        },
        {
            "title": "The strips (editor window)",
            "intro": "Seven lanes: **Pitch** (double height, spans MIDI 36–84, "
                     "mid-line ≈ C4), **Vibrato** (up to ±2 st of 5.5 Hz "
                     "wobble), **Vol 1–4**, and **Send** (to the chamber).",
            "rows": [
                ["Res", "2 – 512",
                 "Transcription detail — how many values per strip a scoring "
                 "pass writes. 512 = nimble tracking, 32 = stepped terraces, "
                 "8 = big gated slabs, 2 = two long tones. Never touches lanes "
                 "you drew by hand."],
                ["Mode", "Literal / Portrait",
                 "How **Capture** builds a slide. Literal finds one stable "
                 "cycle of the source (degrades on noisy material). Portrait "
                 "averages the magnitude spectrum and resynthesises from the "
                 "first ~64 harmonics — robust, and the default."],
                ["Target", "Score / Pitch / Vol 1–4 / Send",
                 "Where the next **To Score** pass lands. **Score** = full "
                 "replace (melody → Pitch, envelope → Vol 1, everything else "
                 "cleared). The others overdub a single lane and change nothing "
                 "else."],
                ["Capture", "button",
                 "Turns the recent audio into a new slide, written to "
                 "`slides/` and appended to the library live."],
                ["To Score", "button",
                 "Transcribes the last strip-length of audio into the strips "
                 "via **Target**."],
            ],
        },
        {
            "title": "Film gate",
            "intro": "Drop a WAV or AIFF straight in — no sampler, no realtime "
                     "playing, exact alignment.",
            "rows": [
                ["Drop WAV", "drop zone",
                 "The whole file appears in the waveform, is selected end to "
                 "end, and is immediately transcribed through the current "
                 "Target."],
                ["Gate Start / Gate Length", "nudge encoders",
                 "Bracket a slice. On screen, drag in the waveform or edit the "
                 "ms readouts; on Push these are relative spring-back dials."],
                ["Gate Step", "1 / 10 / 100 / 1000 ms",
                 "How far one encoder detent moves a bracket."],
                ["Preview", "toggle", "Auditions the bracketed slice raw "
                 "through the track, with a playhead."],
                ["Rescore", "button",
                 "Re-transcribes the current slice via Target. So: Target = "
                 "Score for melody + Vol 1, then bracket a different stretch, "
                 "Target = Vol 2, Rescore — one file scoring several voices."],
            ],
        },
        {
            "title": "Chamber",
            "intro": "\"The room down the hall\" — a gen~ comb/allpass network "
                     "fed by the **Send** lane, exactly the strip the real "
                     "machine had for its echo-chamber send.",
            "rows": [
                ["Chamber", "0 – 1", "Wet return level. 0 = dry device."],
                ["Decay", "0.2 – 12 s", "RT60. Long decays mean long tails, "
                 "not louder reverb — comb feedback is compensated."],
                ["Damp", "0 – 0.95",
                 "The room eats its highs; also shortens the audible tail."],
            ],
        },
    ],
    "banks": [
        {"name": "Perform", "encoders": ["Freq", "Gain 1", "Gain 2", "Gain 3", "Gain 4", "Master", "Chamber", "Scan"], "buttons": ["Screen"]},
        {"name": "Score", "encoders": ["Target", "Res", "Bars", "Mode", "Slide 1", "Slide 2", "Slide 3", "Slide 4"], "buttons": ["Screen"]},
        {"name": "Gate", "encoders": ["Start", "Length", "Step", "Decay", "Damp"], "buttons": ["Capture", "To Score", "Rescore", "Preview", "Screen"], "note": "The full loop with hands on Push: play pads → Score page, set Target → Gate page, press To Score. Or: Gate page, nudge the brackets, Preview, Rescore. Button rows start at slot 2 — Push 3 reserves the leftmost top-row button for the device name. **Screen** is the last button above the display (slot 8) in every bank: it switches between the device's own picture and Push's normal view."},
    ],
    "workflow": [
        {"title": "Scoring passes — build the score up in layers",
         "text": "Play the line with Target = Score, then switch to Vol 2, "
                 "choose a different slide for voice 2, play the phrase again "
                 "(only its dynamics are kept), and so on. Four performances "
                 "breathing inside one drawn melody. One pitch serves all four "
                 "voices — that's the machine's own monophony."},
        {"title": "The Send-lane trap",
         "text": "With **Scan on**, the chamber only sounds where the Send lane "
                 "is painted — and both the default lanes and To Score leave "
                 "Send at zero. If the chamber seems dead, turn Scan off first "
                 "and check the wet meter."},
        {"title": "The ring remembers 60 seconds",
         "text": "Capture and To Score rewind through the ring to the most "
                 "recent audio, so you can press them any time within a minute "
                 "of playing. A fully quiet ring reports \"too quiet\"."},
        {"title": "Where the breadcrumbs live",
         "text": "All capture diagnostics print to the **Max window** prefixed "
                 "\"ORAM:\". In Live: right-click the device title bar → Open "
                 "Max Window. They name the failing step instantly."},
    ],
    "gotchas": [
        "**Freezing is required** from stage 3 on — two external js files. "
        "Delete the old instance, drag `ORAM.amxd` in fresh from the folder "
        "(*not* from an old Set), Edit in Max, snowflake, Cmd+S. A healthy "
        "freeze prints \"Adding file oram_strips.js\" and \"Adding file "
        "oram_capture.js\" with no \"Unable to add\".",
        "Script builds are **always unfrozen**. If a device opens in Max "
        "already frozen, it isn't a fresh build — delete it, don't save it. "
        "Saving a stale frozen instance overwrites the good `ORAM.amxd`.",
        "Slide files are indexed by their 3-digit filename prefix. **Never "
        "rename them** — captured slides continue the numbering.",
        "A flat Pitch line after To Score is usually correct: a single repeated "
        "pitch transcribes as a level line. Play a phrase with moving notes.",
        "The slide-library path is baked into the device's readfolder message. "
        "If the folder moves, re-run `build_oram.py`.",
    ],
    "sections": [
        {"label": "push 3 screen", "type": "notes", "data": [
            {"title": "what it shows", "text": "**The film gate.** The seven strips run through the gate right to left past the photocell scan line, the whole loop always in view: PITCH as a melody line, VIB, VOL 1–4 and SEND as filled shapes. Each photocell lights by what it reads, the pitch it reads is tagged beside the line, bar notches run along the top and a bright seam marks where the loop restarts. The right panel follows the bank: **Perform** shows the four glass slides glowing by their level right now, with the summed waveform, note and Hz; **Score** shows what the next transcription will write, the Mode and the slide rack; **Gate** shows the dropped file's waveform with its bracket and preview playhead, and the chamber's tail."},
            {"title": "standalone push", "text": "The slide library is read from a folder on the Mac, so on Push standalone the slides won't load. The screen is for Push 3 with Live on the Mac."},
            {"title": "the screen button", "text": "**Screen** is the last button above the display, in every bank. It switches between this picture and Push's normal view. Push still draws the encoder names and values on top of the picture, so turning an encoder works exactly as before."},
            {"title": "what it needs", "text": "Live 13 with Max 9.2 or later, and Push 3. Custom Push graphics are a Live 13 beta feature, so Ableton may still change how they work. The picture is drawn only while this device is the one showing on Push."},
            {"title": "not yet tried on push", "text": "Built and checked in the offline Push Screen Kit simulator on 23 Nov 2026 (the picture above is its render); not yet run in Live or on Push. The old version is kept beside the new one."},
        ]},
        {"label": "rebuilding", "type": "notes", "data": [
            "`python3 build_oram_v11.py` builds v1.1 (the Push screen), already frozen with the strips, capture and screen js embedded. v1.0 is kept as `ORAM v1.0.amxd`. Don't run the old `build_oram.py` on its own: it would write an unfrozen v1.0 over `ORAM.amxd`.",
        "`python3 build_oram.py` regenerates `ORAM.maxpat` + `ORAM.amxd`. Then "
        "freeze. `generate_slides.py` rewrites the 128-slide starter library "
        "(deterministic, seed 1957).",
        "Parked by choice: scores-on-disk, a FIDELITY/anti-alias switch, and a "
        "manual."
        ]},
    ],
})

# --------------------------------------------------------------------------
# THE 1958 MACHINE
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "the-1958-machine",
    "name": "The 1958 Machine",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "v2.2 · Push screen awaiting test",
    "facts": {"version": "2.2", "push screen": "Live 13 / Max 9.2"},
    "folder": "The 1958 Machine",
    "extra_images": [{"file": "the-1958-machine-push", "caption": "Push 3 screen, Live 13 (rendered offline; Push's own font differs slightly)"}],
    "tagline": "Turns anything into the sound of the early European "
               "electronic-music studios, c. 1950–65.",
    "blurb":
        "A single chain modelled on the Philips NatLab / Room 306 workflow: "
        "band-limiting, a singing band-pass, ring modulation, bell resonators, "
        "a tape stage with true varispeed loop capture, a granular splicer, a "
        "delay wheel, an FDN chamber and tape echo. **Every module bypasses at "
        "0**, so all dials down passes clean.",
    "quickstart": [
        "Drop `The1958Machine.amxd` on an audio track. All dials at 0 = clean "
        "pass-through.",
        "Start with **Colour** and **Resonance** — the band-pass is the "
        "\"noise melody\" tool.",
        "For the tape workflow: **Capture** on → play material in → Capture "
        "off (loop length is stamped automatically) → **Play** on. Now "
        "**Speed** is true varispeed and **Reverse** plays it backwards.",
        "Try the presets table below as starting points, then save each as an "
        "`.adv` once you've auditioned it.",
    ],
    "controls": [
        {
            "title": "The chain (all dials 0–10 unless noted)",
            "intro": "Signal flow: In → mono sum + DC block → **Era** "
                     "band-limit → **Colour/Resonance** band-pass → **Metal** "
                     "ring mod → **Bell** resonators → **Tape** → **Splice** "
                     "delay wheel → FDN chamber → tape echo → width → limiter.",
            "rows": [
                ["Era", "0 – 10",
                 "Band-limit: HP 40→300 Hz, LP 14k→2.2 kHz. The single "
                 "\"how old\" control."],
                ["Colour / Resonance", "0 – 10",
                 "SVF band-pass, 100 Hz–6 kHz, Q up to ~46. Ride Colour with "
                 "Resonance at 10 over noise for the classic noise melody."],
                ["Metal", "0 – 10", "Ring modulator, 60 Hz–1.8 kHz, tracking "
                 "the dial."],
                ["Bell", "0 – 10",
                 "Five tuned comb resonators at 110 Hz plus inharmonic "
                 "partials."],
                ["Tape", "0 – 10",
                 "Wow/flutter, hiss, `tanh` saturation and HF loss. Also "
                 "carries the hiss/hum/crackle floor."],
                ["Splice", "0 – 10",
                 "The granular splicer: six grain voices cut from a rolling "
                 "tape of the processed signal, each with random position, "
                 "pitch (±1 octave at full), length, and a 20 % chance of "
                 "playing reversed. Works on live input or a capture."],
                ["Grain", "18 – 103 ms", "Base grain length for the splicer."],
                ["Space / Feedback", "0 – 10",
                 "The four-line FDN chamber (Householder). Both loops have "
                 "`tanh` plus a final `limi~`, so Feedback + Space at 10 is a "
                 "bounded scream, not a runaway."],
                ["Instability", "0 – 10", "General pitch/time unsteadiness."],
                ["EchoAmt / EchoTime", "0 – 10 · 30 – 1000 ms",
                 "Flutter-modulated tape echo with damped repeats."],
                ["Shift", "±500 Hz",
                 "Bode-style SSB frequency shifter (IIR Hilbert pair). "
                 "Sideband follows the dial's sign; 0 = bypassed. Sits after "
                 "the ring mod — the Varèse metallic-dissonance tool."],
                ["Width / Mono", "0 – 10 · toggle", "Stereo width stage."],
            ],
        },
        {
            "title": "Tape loop & failure",
            "rows": [
                ["Capture", "toggle",
                 "Records input into a 10 s mono buffer. Switching it off "
                 "stamps the loop length (shown in the LOOP s readout)."],
                ["TapePlay", "toggle",
                 "The tape stage now plays the captured loop instead of the "
                 "live stream."],
                ["Speed", "±12 semitones",
                 "True varispeed — pitch and time linked."],
                ["Reverse", "toggle",
                 "Plays backwards; the crossfade passes through zero speed, "
                 "like grabbing the reel."],
                ["HandSync", "0 – 10",
                 "A second playhead with independent slow drift, mixed with "
                 "the first. Only audible with a captured loop playing — the "
                 "two-machine hand-synchronisation wobble."],
                ["Dropout", "0 – 10",
                 "**How often** tape-failure events happen — rare single "
                 "events low, up to ~3/s high. 0 = off, fully clean."],
                ["Damage", "0 – 10",
                 "**How bad** each one is: gentle level dips → deeper dips + "
                 "oxide-shed HF choke → near-mutes, splice thumps and a pitch "
                 "lurch as the splice passes the head. Every event rolls its "
                 "own severity, length and direction."],
                ["IRMix", "0 – 10",
                 "Blend for the convolved impulse response (**Load IR** or "
                 "drag onto **Drop IR**). The first ~93 ms is convolved with "
                 "zero latency, in parallel with the chamber — real "
                 "chamber/plate/spring *onsets* over the FDN tail."],
            ],
        },
    ],
    "banks": [
        {"name": "Performance", "encoders": ["Colour", "Reson", "Metal", "Tape", "Splice", "Space", "Feedbk", "Instab"], "buttons": ["Screen"]},
        {"name": "Machine", "encoders": ["Era", "Bell", "Speed", "EchTime", "EchAmt", "Width", "Dropout", "Damage"], "buttons": ["Capture", "TapePlay", "Reverse", "Mono", "Screen"]},
        {"name": "Studio", "encoders": ["Shift", "HdSync", "Grain", "IRMix"], "buttons": ["Capture", "TapePlay", "Reverse", "Mono", "Screen"], "note": "The four buttons appear on both Machine and Studio, as before. Button rows start at slot 2 — Push 3 reserves the leftmost top-row button for the device name. **Screen** is the last button above the display (slot 8) in every bank: it switches between the device's own picture and Push's normal view."},
    ],
    "workflow": [
        {"title": "Presets to dial in (values 0–10)",
         "text": "**1958 Pure** Era 3, Colour 5, Reson 6, Metal 1, Tape 2, "
                 "Space 4, Fdbk 2, Instab 1, Echo 1 / 240 ms, Width 2 · "
                 "**Noise Melody** Era 2, *ride Colour*, Reson 10, Tape 1, "
                 "Space 3, Fdbk 1, Instab 2 (put noise or vinyl crackle in "
                 "front) · **Concret PH** Era 4, Colour 4, Reson 3, Tape 4, "
                 "Splice 8, Space 8, Fdbk 7, Instab 3, Echo 2 / 370 ms, Width 5 "
                 "— wants a captured loop · **Kid Baltan** Era 1, Colour 7, "
                 "Reson 4, Tape 3, Space 2, Fdbk 3, Instab 2, Echo 6 / 180 ms, "
                 "Width 3 · **Kaïn en Abel** Era 3, Colour 4, Reson 3, Metal 6, "
                 "Bell 8, Tape 2, Space 7, Fdbk 9, Instab 2, Echo 1 / 300 ms, "
                 "Width 4 · **Poème Spatial** Era 4, Colour 4, Reson 4, Metal "
                 "3, Bell 2, Tape 4, Splice 4, Space 5, Fdbk 4, Instab 3, Echo "
                 "3 / 240 ms, Width 8."},
        {"title": "Tired archive reel vs. genuinely broken tape",
         "text": "Dropout 3 / Damage 4 on live input reads as a tired reel. "
                 "Dropout 6 / Damage 8 on a captured loop is properly broken. "
                 "The damage sits before the delay wheel, so it echoes through "
                 "the space."},
    ],
    "gotchas": [
        "With **Tape > 0** on the *live* stream there's a ~30 ms wobble-delay "
        "latency by design — you can't flutter a signal that hasn't happened "
        "yet.",
        "The loaded IR is **not** stored in the Live Set. Reload it per session, "
        "or resave the device with a default.",
        "If you hear pumping at silly settings, that's the final `limi~ 2` "
        "doing its job.",
        "If the `.amxd` ever refuses to load: open `The1958Machine.maxpat` in "
        "Max, select all, copy, paste into a blank Max Audio Effect, save.",
    ],
    "sections": [
        {"label": "push 3 screen", "type": "notes", "data": [
            {"title": "what it shows", "text": "**The Room 306 signal chain as a studio rack**, in the order the sound passes through it: ERA, COLOUR, METAL, SHIFT, BELL, TAPE, SPLICE, WHEEL, CHAMBER, ECHO. A unit lights when its dial is above 0 and stays grey when bypassed; the units the current bank controls get amber titles. Each draws what it is doing from the real gen~ values: the era's band, the band-pass at its real centre (wandering with Instability), the ring modulator's carrier, harmonics moved by the shifter, the bell's five partials ringing. **TAPE** has reels turning at Speed (backwards with Reverse), REC while capturing, then the captured loop itself with the real playhead and the HandSync second machine drifting against it, and a red flash on a dropout. SPLICE shows the grains being cut, WHEEL the five taps glowing with the feedback, CHAMBER the room filling (and a loaded IR when IRMix is up), ECHO the repeats at EchoTime and the Width."},
            {"title": "the screen button", "text": "**Screen** is the last button above the display, in every bank. It switches between this picture and Push's normal view. Push still draws the encoder names and values on top of the picture, so turning an encoder works exactly as before."},
            {"title": "what it needs", "text": "Live 13 with Max 9.2 or later, and Push 3. Custom Push graphics are a Live 13 beta feature, so Ableton may still change how they work. The picture is drawn only while this device is the one showing on Push."},
            {"title": "not yet tried on push", "text": "Built and checked in the offline Push Screen Kit simulator on 23 Nov 2026 (the picture above is its render); not yet run in Live or on Push. The old version is kept beside the new one."},
        ]},
        {"label": "rebuilding", "type": "notes", "data": [
            "`python3 build_1958machine_v22.py` builds v2.2 from `The1958Machine v2.1.amxd` with `Push Screen Kit/pushscreen_genfx.py`: 13 report outlets for the screen (the sound is unchanged), the banks made static, frozen.",
        "`python3 build_1958machine.py` regenerates both device files from "
        "`the1958machine_dsp.genexpr`. The DSP is embedded — no freeze needed."
        ]},
    ],
})

# --------------------------------------------------------------------------
# SPLICE
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "splice-tape-collage",
    "image_aliases": ["splice1", "splice"],
    "name": "Splice (Tape Collage)",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "Shipping",
    "folder": "Splice Tape Collage Device",
    "tagline": "A 1950s random tape editor — razor-blades your recordings and "
               "splices them back together, imperfections included.",
    "blurb":
        "Load up to eight sources, press Play, and the machine cuts random "
        "sections, levels and speeds them, and splices them end to end until "
        "you stop it. Four dials take it from frenetic musique concrète to slow "
        "ambient drift. Every decision — source, region, length, level, speed, "
        "effect, joint character — is rolled **once** at each splice boundary "
        "and held; nothing modulates mid-clip.",
    "quickstart": [
        "Drag WAV/AIFF onto the **drop boxes** (not the waveforms). **Main 1–4** "
        "is your material, **BG 1–2** are atmosphere beds, **IR 1–2** are "
        "impulse responses for the reverbs.",
        "Press **Play** — it starts instantly. Stopping lets the current splice "
        "and its tails finish.",
        "**Min/Max Length** is *the* composition control. Short and narrow = "
        "stutter chaos; long and wide = drifting collage.",
        "When something good happens, sweep **Loop** up: the last N seconds "
        "repeat and generation pauses. Ride it to re-cut the same moment; back "
        "to 0 releases it.",
    ],
    "controls": [
        {
            "title": "Performance",
            "rows": [
                ["Play", "on / off",
                 "Instant start. Stopping lets the current splice and tails "
                 "finish."],
                ["Min / Max Length", "30 ms – 8 s",
                 "The length range each splice is rolled from. Changes land on "
                 "the *next* splice, never the current one."],
                ["Balance", "0 – 100 %",
                 "0 % is all Main material; raise it for backgrounds and period "
                 "electronics (sine tones, buzzes, mains hum, slow sweeps)."],
                ["Silence", "0 – 100 %",
                 "How often the machine leaves real gaps. Languid moods need "
                 "some."],
                ["Bad Splice / Severity", "0 – 100 %",
                 "The engineer's condition — from careful (occasional soft "
                 "thumps) to drunk (clicks, dead air, double-speak overlaps, "
                 "transport sag, outright dropouts)."],
                ["Loop", "0 – 30 s",
                 "The freeze gesture. The last N seconds repeat and generation "
                 "pauses."],
            ],
        },
        {
            "title": "Character",
            "rows": [
                ["Level Min / Max", "−36 … 0 dB", "Per-splice level range."],
                ["Varispeed", "0 – 100 %",
                 "Chance of half-speed, double-speed and reversed splices."],
                ["FX Amount", "0 – 100 %",
                 "How often a splice gets **one** effect: convolution A/B "
                 "(your IRs), tape echo, age filter, or drive."],
                ["Echo Char", "0 – 100 %",
                 "Echo time, feedback and wow, moving together."],
                ["Age", "0 – 100 %", "How narrow and old effected splices get."],
                ["Drive / Output", "0 – 100 % · −36…+6 dB",
                 "Warmth, then master level."],
            ],
        },
        {
            "title": "Extras",
            "rows": [
                ["Tones", "0 – 100 %",
                 "The electronics' share of the atmosphere."],
                ["Sync + Loop Div", "on/off · 1/32 – 16 bars",
                 "Locks Loop lengths to project tempo (a bar = 4 beats). The "
                 "Loop dial still triggers and releases."],
                ["Tail Cut", "on / off",
                 "Reverb tails die at every new splice, as if printed to the "
                 "tape."],
                ["Slot toggles", "yellow, per slot",
                 "Turn individual sources on/off; *clear* empties a slot. "
                 "Files persist with the Set."],
            ],
        },
    ],
    "banks": [
        {"name": "Performance",
         "encoders": ["Play", "Min Length", "Max Length", "Balance", "Silence",
                      "Bad Splice", "Severity", "Loop"]},
        {"name": "Character",
         "encoders": ["Level Min", "Level Max", "Varispeed", "FX Amount",
                      "Echo Char", "Age", "Drive", "Output"]},
        {"name": "Extras",
         "encoders": ["Tones", "Loop Div", "Sync", "Tail Cut"]},
    ],
    "workflow": [
        {"title": "The rules it lives by",
         "text": "Every decision is rolled once at each splice boundary and "
                 "held. Nothing modulates mid-clip. One effect per splice. No "
                 "colour that couldn't exist in 1958."},
        {"title": "Drop boxes, not waveforms",
         "text": "The drop targets are the small boxes, not the waveform "
                 "displays — a common miss."},
    ],
    "gotchas": [
        "WAV/AIFF only, and it's a **mono** collage by design (reads channel 1).",
        "Needs the HISSTools IR Toolbox from the Max Package Manager unless the "
        "`.amxd` is frozen with it bundled — the shipping copy is.",
        "~2 % CPU.",
    ],
    "rebuild": [
        "`Splice-Manual.pdf` is the printable version of the manual. "
        "`Splice 1.adv` is a saved preset.",
    ],
})

# --------------------------------------------------------------------------
# ONDES MARTENOT
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "ondes-martenot",
    "image_aliases": ["ondes-martenot-fond-version"],
    "name": "Ondes Martenot",
    "kind": "Instrument",
    "author": "Claude",
    "status": "v0.2 · confirmed by Simon (23 Dec 2026)",
    "facts": {"version": "0.2", "push screen": "custom (Live 13 / Max 9.2)"},
    "folder": "Ondes Device",
    "tagline": "Monophonic MPE Ondes voice for Push 3 pads — pressure is the "
               "envelope.",
    "blurb":
        "Not a museum replica, but built around the three things that make the "
        "Ondes sound like the Ondes: combinable timbre stops from drifting "
        "\"tube\" oscillators, the *touche d'intensité* (**pressure is the "
        "envelope** — there is no fixed one), and the *diffuseurs*, the "
        "resonating speakers: spring, gong, and sympathetic strings. v0.2 adds "
        "an Art Deco Push screen and 256 patch memories; the sound is unchanged.",
    "extra_images": [
        {"file": "ondes-martenot-push", "caption": "Push, Timbre bank (offline render)"},
        {"file": "ondes-martenot-diffuseurs", "caption": "Push, Diffuseurs + Jeu bank (offline render)"},
        {"file": "ondes-martenot-fond", "caption": "Push, Fond + Bend bank (offline render)"},
    ],
    "quickstart": [
        "Drop `Ondes Martenot v0.2.amxd` on a **fresh** MIDI track.",
        "On Push, choose MPE in Setup > Expression (the default). Any scale or "
        "layout works; Chromatic with 4ths gives every semitone.",
        "Play Push 3 pads. **Per-pad pressure = volume** — press harder to "
        "swell, release to fade. Notes are silent without pressure.",
        "**Slide up/down on a pad** (CC74) changes brightness.",
        "Mix the timbre stops like drawbars: Onde (pure), Creux (hollow), "
        "Gambé (string), Nasal (reedy), Octave.",
    ],
    "controls": [
        {
            "title": "Timbre stops",
            "intro": "Mix these like drawbars — they combine rather than "
                     "switch.",
            "rows": [
                ["Onde", "0 – 1", "The pure fundamental."],
                ["Creux", "0 – 1", "Hollow."],
                ["Gambé", "0 – 1", "String-like."],
                ["Nasillard", "0 – 1", "Reedy, nasal."],
                ["Octaviant", "0 – 1", "The octaviant partial."],
                ["Souffle", "0 – 1", "Breath noise."],
                ["Fond", "0 – 1",
                 "Sub-octave — a clean sine one octave below the note, for body "
                 "and weight. Defaults to 0."],
                ["Drift", "0 – 1",
                 "Tube age: pitch wobble, hum and hiss."],
                ["Warmth", "0 – 1", "Saturation."],
            ],
        },
        {
            "title": "Diffuseurs & jeu",
            "rows": [
                ["Principal", "0 – 1", "The dry speaker."],
                ["Résonance", "0 – 1", "The spring diffuseur."],
                ["Métallique", "0 – 1",
                 "The gong diffuseur — rings on attacks."],
                ["Palme", "0 – 1",
                 "Sympathetic strings; blooms on C3–B3 and their octaves."],
                ["Glide", "1 – 800 ms", "Portamento time between notes."],
                ["Touche", "0.25 – 4",
                 "Pressure response curve: low = touchy, high = needs a firm "
                 "press."],
                ["Vibrato", "0 – 1",
                 "Automatic vibrato. Finger vibrato on the pads is usually "
                 "better."],
                ["Volume", "0 – 1", "Master level."],
                ["Bend range", "1 – 96 st",
                 "Defaults to 48, the MPE/Push standard. Adjust if pitch glides "
                 "land wrong."],
            ],
        },
    ],
    "banks": [
        {"name": "Timbre",
         "encoders": ["Onde", "Creux", "Gambe", "Nasillard", "Octaviant",
                      "Souffle", "Drift", "Warmth"],
         "buttons": ["Screen"]},
        {"name": "Diffuseurs + Jeu",
         "encoders": ["D1 Principal", "D2 Resonance", "D3 Metallique",
                      "D4 Palme", "Glide", "Touche", "Vibrato", "Volume"],
         "buttons": ["Screen"]},
        {"name": "Fond + Bend",
         "encoders": ["Fond", "Bend Range"],
         "buttons": ["Screen"],
         "note": "**Screen** (button 8) switches between the device's own "
                 "picture and Push's normal view."},
    ],
    "workflow": [
        {"title": "The ribbon — two ways",
         "text": "**Portamento (recommended):** take the Push pads *out* of MPE "
                 "(Setup → Expression → Mono or Poly Aftertouch). Moving across "
                 "pads then plays stepped notes on one channel, and turning up "
                 "**Glide** slurs the mono voice between them — the *au ruban* "
                 "feel. Keep aftertouch on so the touche still works. **MPE "
                 "on** gives true per-note bend and finger vibrato. If sliding "
                 "sideways plays new notes instead of bending, set **Note Pitch "
                 "Bend** to On in Setup → Expression."},
        {"title": "Starting points",
         "text": "*Messiaen*: Onde 0.9, Octave 0.2, Drift 0.35, Spring 0.3, "
                 "Palme 0.5, Glide 80 ms, slow pressure swells. "
                 "*Radiophonic*: Creux 0.7, Nasal 0.3, Drift 0.6, Metal 0.5, "
                 "Touche 0.7. *Ghost choir*: Souffle 0.4, Onde 0.5, Palme 0.7, "
                 "Spring 0.5, slide low."},
    ],
    "gotchas": [
        "If pressure or bend seem global rather than per-note, check the track "
        "is receiving MPE. If you edit the patch in Max, the inspector's Max "
        "for Live → `is_mpe` flag must stay on.",
        "The shipped device is **frozen** (`ondes_voice.js` embedded). "
        "`build_ondes.py` now writes a frozen, self-contained device — there's "
        "no manual freeze step any more.",
        "A blank black UI means the background panel was drawn first — in "
        "patcher JSON the *first* box draws frontmost. The build script appends "
        "the panel last.",
    ],
    "sections": [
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
        "`python3 build_ondes.py` writes a frozen `.amxd` with the current "
        "`ondes_voice.js` embedded. Run `python3 sim_test.py` first after any "
        "DSP change to catch instabilities.",
        "`Ondes Martenot.amxd.frozen-bak` is a known-good copy.",
    ],
})

# --------------------------------------------------------------------------
# SW RADIO
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "sw-radio",
    "name": "SW Radio",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "Working",
    "folder": "SW Radio Device",
    "facts": {"standalone version": "SW Radio Standalone v0.3c", "standalone folder": "SW Radio Standalone Device", "push screen": "Live 13 / Max 9.2"},
    "extra_images": [{"file": "sw-radio-push", "caption": "SW Radio Standalone on Push 3, Radio bank: tuned to a station on the On Now list (rendered offline; Push's own font differs slightly)"}, {"file": "sw-radio-push-map", "caption": "Radio bank, touching Receiver: the world map of receivers (rendered offline; Push's own font differs slightly)"}, {"file": "sw-radio-push-browse", "caption": "Browse bank: the On Now station, the 8 memories and the transmitters on air now (rendered offline; Push's own font differs slightly)"}],
    "tagline": "Tunes a KiwiSDR shortwave receiver anywhere in the world from "
               "inside Live, and now from Push 3 standalone, with a 1950s "
               "radiogram dial on Push's screen.",
    "blurb":
        "A Max for Live device can't carry live audio in from the internet, so "
        "this is a **controller**: it launches KiwiSDR's `kiwiclientd` in the "
        "background, which plays the radio audio into the free **BlackHole** "
        "virtual audio device. Live records that as an input. Frequency and "
        "mode change live over rigctl — no restart, no gaps. Only changing "
        "server restarts the stream. **SW Radio Standalone**, a separate device (see below), has no Mac parts at all: it talks to the receiver itself and the radio comes out of the device like an instrument, so it runs on Push 3 standalone, with its own picture on Push's screen.",
    "quickstart": [
        "One-time: run `SW Radio - SETUP.command` (installs the Python packages "
        "and `kiwiclient` into `~/SWRadio`), and install **BlackHole** from "
        "existential.audio/blackhole.",
        "In Live: Preferences → Audio → Input Device = `BlackHole 2ch`. On the "
        "track: Audio From = Ext. In 1/2, Monitor = In, armed.",
        "Drop `SW Radio.amxd` on that track. Pick a **Receiver** — this fills "
        "in the server and port for you.",
        "Pick a **Mode**, set the **Freq**, then flick **Connect** on. The "
        "status line reads ready → connecting → connected.",
        "Tune live. Switching receiver while connected re-tunes automatically.",
    ],
    "controls": [
        {
            "title": "Tuning",
            "rows": [
                ["Receiver", "37 curated KiwiSDRs",
                 "Public receivers around the world — UK, Europe, Africa, "
                 "Asia, Oceania, the Americas. The list is long for redundancy; "
                 "if one is silent, pick another."],
                ["Freq", "0 – 30000 kHz", "The frequency, in kHz."],
                ["Freq Fine", "relative dial",
                 "A spring-back fine-tune encoder — rests at centre, never hits "
                 "an end stop."],
                ["Mode", "AM / LSB / USB / CW / NBFM", "Demodulation mode."],
                ["Connect", "off / on",
                 "Starts and stops the background client."],
                ["Region", "36 regions",
                 "Which target region the **what's on now** list is built for "
                 "— Europe, Africa, Asia, the Americas, Global and their "
                 "sub-regions."],
                ["Station", "browse encoder",
                 "Steps through the broadcasts on the air *right now* beamed at "
                 "that region, from the EiBi shortwave schedule. Picking one "
                 "tunes frequency **and** mode. The readout shows e.g. "
                 "\"West Europe: 41 on now\"."],
                ["Refresh list", "button",
                 "Re-downloads the EiBi season file. It's cached in "
                 "`~/SWRadio/eibi/` and re-downloaded automatically when more "
                 "than a week old; the on-now filter re-runs every 5 minutes."],
                ["Favourite", "0 – 32",
                 "Recall a saved favourite — each stores frequency **and** "
                 "mode."],
            ],
        },
    ],
    "banks": [],
    "workflow": [
        {"title": "Favourites",
         "text": "Type an optional name and press **Add** to save the current "
                 "Freq and Mode (blank auto-names it, e.g. \"9250 kHz AM\"). "
                 "The **Recall** menu loads one and retunes live if connected; "
                 "**Del** removes the selected one. They live in "
                 "`~/SWRadio/favourites.json` — hand-editable to rename or "
                 "reorder."},
        {"title": "Editing the receiver list",
         "text": "The drop-down is built from the `SERVERS` array near the top "
                 "of `swradio.js`, and the first entry is the default. Because "
                 "the menu is a Push-controllable Live parameter (a fixed "
                 "list), changing that array means **re-running "
                 "`build_patch.py`** — reloading the JS isn't enough."},
        {"title": "Troubleshooting",
         "text": "Open the Max window — the device prints `[SWRadio]` and "
                 "`[kiwi]` lines including the exact command it ran. Status "
                 "stuck on \"connecting\" = wrong host/port or the receiver is "
                 "full. No audio = check `kiwiclientd` found the sound device "
                 "name and that Live's track input matches. \"spawn failed\" = "
                 "`PYTHON_BIN` / `KIWI_DIR` paths are wrong."},
    ],
    "gotchas": [
        "The folder's README predates the **Region / Station** \"what's on "
        "now\" browser and still calls the KiwiSDR picker *Station*. On the "
        "current device face that picker is **Receiver**, and Station is the "
        "schedule browser.",
        "Keep `SW Radio.amxd` and `swradio.js` in the **same folder**.",
        "Config lives at the top of `swradio.js`: `PYTHON_BIN` (`python3`), "
        "`KIWI_DIR` (`~/SWRadio/kiwiclient`), `SND_DEVICE` (`BlackHole 2ch`), "
        "`RIGCTL_PORT` (`6400`).",
        "To use a BlackHole variant (e.g. 16ch), edit `SND_DEVICE` or send the "
        "device a `device <name>` message.",
    ],
    "sections": [{"label": "standalone version", "type": "notes", "data": [{"title": "what it is", "text": "`SW Radio Standalone.amxd` (in `SW Radio Standalone Device/`) is a rebuild for Push 3 standalone. The original needed a Python program and BlackHole on the Mac; this one connects to the KiwiSDR directly from a node.script inside the device, and the radio is the device's own audio output. Put it on an audio track and switch **Power** on. Everything is embedded, nothing sits beside it."}, {"title": "getting it onto push", "text": "Use it in a Set on the Mac and send that Set to Push, or drag the device onto Push in Live's browser. It loads no samples, so the standalone sample-loading limit doesn't apply."}, {"title": "recording it", "text": "The radio is the device's output, so arming its own track won't record it. Record it on a second audio track with **Input Type = the radio track, Post FX** (Push's resampling route)."}, {"title": "status", "text": "Confirmed working on Push 3 standalone (19 Nov 2026), and the screen confirmed on Push (18 Nov)."}]}, {"label": "standalone controls", "type": "reference", "data": [{"title": "Radio bank", "rows": [["Power", "off / on", "Connects and disconnects. Turns itself off if the connection fails after trying other receivers, so check Status."], ["Receiver", "37 KiwiSDRs", "The same receivers as SW Radio, UK Wessex first. Changing it while on reconnects. A full, down or silent receiver hands over to the next in the list by itself (up to 8 tries), and Receiver follows."], ["Freq", "kHz, 1 kHz steps", "Coarse tuning."], ["Fine", "0.01 kHz steps, endless", "Added to Freq. Past 1 kHz either way the whole kHz moves into Freq, so you can keep turning. Use it for SSB and CW."], ["Mode", "AM, AM-N, SAM, LSB, USB, CW, FM", "CW plays the signal as a 500 Hz tone."], ["Band", "LW, MW, 120m - 11m", "Jumps to the start of a broadcast band. `--` does nothing."], ["Volume", "dB", "Output gain (receivers apply their own AGC)."], ["Status", "read-only", "Off, Connecting, On, No network, Busy, No answer, Closed, Time limit."]]}, {"title": "Browse bank", "rows": [["Region / On Now", "EiBi regions / 1, 2, 3 ...", "Pick a region, then turn On Now to step through what's broadcasting there right now, in frequency order, one station per encoder click. Each step retunes. The list refreshes every 5 minutes from eibispace.de."], ["Memory / Store", "8 slots", "Turning Memory tunes to that slot; Store saves what you're tuned to into it. Saved with the Set."], ["Width", "20 - 120 %", "Passband width, relative to the receiver's normal width for the mode."], ["Drift", "kHz", "Slowly wanders the tuning by up to this much, for evolving textures. 0 = off."], ["Latency", "ms (default 400)", "Audio held in reserve. Raise it if the sound drops out on weak Wi-Fi."]]}]}, {"label": "standalone push 3", "type": "slots", "data": [{"name": "Radio", "encoders": ["Power", "Receiver", "Freq", "Fine", "Mode", "Band", "Volume", "Status"], "buttons": ["Power", "Screen"]}, {"name": "Browse", "encoders": ["Region", "On Now", "Memory", "Store", "Width", "Drift", "Latency"], "buttons": ["Store", "Screen"], "note": "Buttons from slot 2: **Screen** is button 3 in both banks and switches between the radiogram picture and Push's normal view."}]}, {"label": "push 3 screen", "type": "notes", "data": [{"title": "radio bank", "text": "A backlit amber **radiogram dial** with three scales (LW/MW, SW 2-10 MHz, SW 10-30 MHz), the broadcast bands, and the names of stations on air now at their place on the scale, each with a tick at its exact frequency. A red needle glides to the frequency. As you tune towards a named station its name, tick and lamp glow brighter, fully lit when you're on it, and the name shows under the big frequency. On the right: frequency, receiver and status, a rolling mode drum, a magic-eye **signal** meter with an S-unit reading (S9 = -73 dBm), and a round scope of the sound, delayed by Latency so it matches what you hear. The glow warms up at switch-on, throbs gently, and flickers while connecting."}, {"title": "touching receiver", "text": "The right panel becomes a world map with the receivers in green and the current one ringed. Receiver positions come from each receiver's own GPS, read weekly and cached; until then they're approximate."}, {"title": "browse bank", "text": "The On Now station large, with its frequency and place in the list; the 8 memories as radiogram keys; and the map with the transmitters of what's on now in amber (positions from EiBi's transmitter-site list)."}, {"title": "what it needs", "text": "Live 13 with Max 9.2 or later. Custom Push graphics are a Live 13 beta feature, so Ableton may still change how they work. The radio itself works without the screen."}]}, {"label": "standalone gotchas", "type": "flags", "data": ["The Mac face shows extra readouts (signal, buffer, station name, memory contents); on Push those live in the screen picture instead.", "Receivers limit how long you can listen (Status reads Time limit) and how many people can connect (Busy); the device moves on to another receiver by itself when one is full.", "Rebuilding: `python3 build_swr_standalone.py` in `SW Radio Standalone Device/` (needs the `Push Screen Kit` folder beside it). Receivers, bands, modes, regions and default memories are read from the node script and built into the Push menus, so edit those lists, then rebuild."]}],
    "rebuild": [
        "`python3 build_patch.py` rebuilds the device. Required after any "
        "change to the `SERVERS` array, since the receiver menu is a fixed-list "
        "Live parameter.",
    ],
})

# --------------------------------------------------------------------------
# YT SAMPLER
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "yt-sampler",
    "image_aliases": ["youtube-sampler", "yt sampler"],
    "name": "YT Sampler",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "Working",
    "folder": "YT Sampler Device",
    "tagline": "Paste a YouTube link, bracket a phrase, drop it into Session "
               "view as a clip.",
    "blurb":
        "Fetches a video's audio, draws the whole waveform, and lets you "
        "bracket a section — by dragging, by typing millisecond values, by "
        "nudging from Push, or by **searching the transcript**. Hit Sample It "
        "and the selection lands as a wav clip in the first empty slot on the "
        "track. Personal sampling use only.",
    "quickstart": [
        "One-time: `brew install yt-dlp ffmpeg`, and keep the folder together "
        "(`ytsampler.js`, `ytclip.js`, `package.json` beside the `.amxd`).",
        "Drag **YT Sampler.amxd** onto an **audio track** — it's an audio "
        "effect and passes the track through.",
        "Paste a link into the URL box, hit **Fetch**. The full audio is drawn "
        "in the waveform strip.",
        "Drag in the waveform to set the brackets. **Preview** auditions; "
        "**Sample It** renders and adds the clip.",
        "To sample the whole video, just don't drag — the brackets default to "
        "full length after a fetch.",
    ],
    "controls": [
        {
            "title": "On the face",
            "rows": [
                ["URL + Fetch", "text",
                 "Paste a share link and hit Fetch (or press Enter). Status "
                 "shows progress."],
                ["Waveform brackets", "drag",
                 "Start/end in ms show in the two readouts. Those readouts are "
                 "live: click and type, drag vertically, or use arrow keys. "
                 "Coarse vs fine drag is by digit — drag the integer part for "
                 "coarse, the decimal for fine."],
                ["find + Find", "text",
                 "Searches the auto-generated English captions (word-level "
                 "timings). The brackets jump to that phrase and the view zooms "
                 "in; hit Find again to cycle matches (\"2/7: …\"). Matching "
                 "ignores punctuation and case."],
                ["Full", "button",
                 "Resets view and brackets to the whole file."],
                ["Preview / Stop", "buttons",
                 "Plays the selection through the track."],
                ["Sample It", "button",
                 "Renders the selection to wav and adds it as a Session clip. "
                 "If every slot is full, a new scene is created."],
            ],
        },
    ],
    "banks": [
        {"name": "Encoders",
         "encoders": ["Start", "Length", "Play", "Grab", "Step"],
         "note": "**Start** and **Length** are relative nudge dials — each "
                 "detent moves by the **Step** size (1/10/100/1000 ms, default "
                 "100). They're clamped so they can't invert the brackets. "
                 "**Play** twists right to preview, left to stop. **Grab** "
                 "fires Sample It when twisted to \"Go\", then resets itself."},
    ],
    "workflow": [
        {"title": "The full Push workflow",
         "text": "Rough the brackets on the laptop (or with transcript search), "
                 "then nudge Start/Length from Push, audition with Play, and "
                 "drop the clip with Grab — no trackpad needed."},
        {"title": "Where the files live",
         "text": "Everything goes in `~/YTSampler/` — paths kept space-free on "
                 "purpose. `downloads/<videoid>.wav` is the cached full audio "
                 "(re-fetching the same video is instant; safe to clear). "
                 "`samples/<title>_<start>-<end>.wav` are the rendered samples "
                 "— **Live clips reference these**, so don't delete ones you're "
                 "still using, or use *File → Collect All and Save*."},
    ],
    "gotchas": [
        "**Freeze the device once after building.** `[js]` won't reliably find "
        "`ytclip.js` on the search path; freezing embeds the js/node files "
        "inside the `.amxd`. Re-do it after any `build_yt_sampler.py` re-run.",
        "If a fetch fails, first fix is always `brew upgrade yt-dlp` — YouTube "
        "changes things regularly. Other causes: age-restricted or "
        "region-locked videos, or a non-video link.",
        "Auto-caption timings are good but not sample-accurate — nudge the "
        "brackets to taste. If a video has no captions the status line says so.",
    ],
    "rebuild": [
        "`python3 build_yt_sampler.py` authors the patcher JSON and assembles "
        "the `.amxd` from scratch, then **freeze**. The circular-arrows button "
        "in the device title bar reloads the `.amxd` from disk.",
    ],
})

# --------------------------------------------------------------------------
# PRESET SCROLL
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "preset-scroll",
    "name": "Preset Scroll",
    "kind": "MIDI Effect",
    "author": "Claude",
    "status": "Working",
    "folder": "Preset Scroll Device",
    "tagline": "Scroll an Arturia plugin's preset browser from a Push encoder.",
    "blurb":
        "Arturia plugins don't expose their preset library to the host, and "
        "MIDI Program Change only addresses a 128-slot playlist — useless for a "
        "~2000-patch filtered list. But the **Next/Previous Preset arrows in "
        "the plugin GUI are MIDI-learnable**, and each trigger steps one preset "
        "through whatever list is currently showing. This device drives those.",
    "quickstart": [
        "Drag `Preset Scroll.amxd` onto a **MIDI track**. It must sit "
        "**before the instrument** in the chain.",
        "Use the **AU or VST2** version of the Arturia plugin — Live does not "
        "pass MIDI to VST3 instruments.",
        "In the plugin, MIDI-learn **Next Preset** to **CC 29** and **Previous "
        "Preset** to **CC 28**, both on channel 1. (Analog Lab uses 28/29 by "
        "default, so you may not need to.)",
        "Map the **Preset** dial to a Push encoder — it's the first parameter. "
        "Right = next, left = previous.",
    ],
    "controls": [
        {
            "title": "Controls",
            "rows": [
                ["Preset", "spring-back dial",
                 "Rests at centre (127) and never hits an end stop, so you can "
                 "keep scrolling indefinitely. Spin fast to skip several; nudge "
                 "slowly to audition one at a time."],
                ["Next CC / Prev CC", "0 – 127",
                 "Retarget the controllers for other plugins. Channel is fixed "
                 "to 1 in this version."],
            ],
        },
    ],
    "banks": [],
    "workflow": [
        {"title": "How it works",
         "text": "`midiin → midiout` passes all incoming MIDI through. The "
                 "Preset dial outputs on turn; the patch takes the delta from "
                 "127, fires that many momentary CC pulses (value 127 then 0) "
                 "on the Next or Prev controller, then sends `set 127` to "
                 "recentre the dial without retriggering. The same spring-back "
                 "pattern as the SW Radio fine-tune dial."},
    ],
    "gotchas": [
        "**VST3 will not work** — Live doesn't pass MIDI to VST3 instruments. "
        "Use AU or VST2.",
        "The device must be **before** the instrument in the chain.",
    ],
    "rebuild": [
        "`python3 build_preset_scroll.py` — pure Python, no dependencies. It "
        "hand-authors the patcher JSON and assembles the `.amxd` chunk format "
        "with the `mmmm` (MIDI effect) type code. Live's title-bar reload "
        "button picks up a rebuild without re-adding the device.",
    ],
})

# --------------------------------------------------------------------------
# MANUAL TAPE
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "manual-tape",
    "name": "Manual Tape",
    "kind": "Instrument",
    "author": "ChatGPT",
    "status": "v0.2.1",
    "folder": "manual-tape",
    "tagline": "Hand-controlled sample playback — a tape reel you push forwards "
               "and backwards by hand.",
    "blurb":
        "Load an audio file and drive it with a speed dial that stops at the "
        "centre, reverses below it and runs forward above it. The selected "
        "Start–End region loops continuously; you can either let pitch rise and "
        "fall naturally with speed, or lock it and timestretch instead.",
    "quickstart": [
        "Drag `device/Manual Tape v0.2.1.amxd` onto a **MIDI track**.",
        "Click **Load Tape** and choose a file, or drop audio onto **Drop Audio "
        "Here**.",
        "Drag the **orange** line for Start, the **amber** line for End, and "
        "click or drag the **white** line for Playhead.",
        "Turn **Tape Speed** off centre to move. Use **Engage Head** to set a "
        "speed silently first, then start.",
    ],
    "controls": [
        {
            "title": "Controls",
            "rows": [
                ["Tape File", "drop / Load Tape",
                 "The loaded sample. Drop audio on **Drop Audio Here** or use "
                 "the **Load Tape** button. The main tape window shows the "
                 "whole waveform with the Start–End region and playhead drawn "
                 "over it."],
                ["Start / End", "0 – 1",
                 "The looping region. Drag the orange (start) and amber (end) "
                 "lines in the waveform."],
                ["Playhead", "0 – 1",
                 "The white line — click or drag it to move the head."],
                ["Tape Speed", "−127 … +127",
                 "Zero stops; negative reverses; positive runs forward. At zero "
                 "the output fades to silence so the held sample doesn't become "
                 "DC."],
                ["Max Range", "±2x / 4x / 8x / 16x / 32x",
                 "What the ends of the Tape Speed dial mean. Default ±8x. "
                 "(Labelled **Max Range** on the device face, **Max Speed** in "
                 "Live's parameter list and on Push.)"],
                ["Engaged", "Off / On",
                 "Lets you prepare a speed silently, then engage playback."],
                ["Gate Mode", "Manual / MIDI",
                 "**Manual**: Engage Head controls playback. **MIDI**: any "
                 "note-on engages the tape and the final held note-off stops "
                 "it. Note pitch and channel don't affect the tape."],
                ["Pitch Lock", "Off / On",
                 "On = timestretched playback at the sample's original pitch. "
                 "Off = pitch rises and falls naturally with speed."],
            ],
        },
    ],
    "banks": [
        {"name": "Tape",
         "encoders": ["Start", "End", "Playhead", "Tape Speed", "Max Speed",
                      "Engaged", "Pitch Lock", "Gate Mode"],
         "note": "Engaged and Pitch Lock are toggle parameters, so Push can "
                 "switch them straight from their parameter slots."},
    ],
    "workflow": [
        {"title": "The file is referenced, not embedded",
         "text": "The path is stored with the Live Set and the sample reloads "
                 "automatically when the Set reopens — but keep the source "
                 "audio in place, or use **Collect All and Save** when moving "
                 "the project. The display reads **Missing** if the stored file "
                 "can't be reopened; dropping or loading it again repairs the "
                 "reference."},
    ],
    "gotchas": [
        "The older `Manual Tape v0.1.amxd` audio-effect build is still in the "
        "folder for compatibility, but it has **no MIDI gating and no automatic "
        "sample recall**.",
    ],
    "rebuild": [
        "`node scripts/build_manual_tape.js`, then `node tests/test_structure.js` "
        "and `node tests/test_engine.js`. No external js, patcher or media "
        "dependencies.",
    ],
})

# --------------------------------------------------------------------------
# SCENE PLACER
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "scene-placer",
    "name": "Scene Placer",
    "kind": "Audio Effect",
    "author": "ChatGPT",
    "status": "v0.1",
    "folder": "scene-placer",
    "tagline": "Places a voice or source inside a loaded environment recording.",
    "blurb":
        "Combines a looped stereo ambience bed, distance filtering, "
        "sample-responsive brightness, sparse outdoor-style early reflections, "
        "stereo-width control and voice-keyed ducking. This is **perceptual "
        "scene construction, not measured convolution** — an ordinary field "
        "recording isn't an impulse response, so it doesn't claim to reproduce "
        "the exact acoustics of the place.",
    "quickstart": [
        "Drag `device/Scene Placer v0.1.amxd` onto the voice or source track.",
        "Leave **Source** on **Sample**, then drag a garden, room or field "
        "recording from Live's browser or the Finder onto the Environment area.",
        "Set **Place** high enough to enter the scene, then establish "
        "perspective with **Distance** and **Space**.",
        "Balance the audible recording with **Ambience**, then raise **Match** "
        "to let its changing upper-frequency energy animate the voice's air.",
    ],
    "controls": [
        {
            "title": "Controls",
            "rows": [
                ["Place", "0 – 1",
                 "Equal-power transition from the original track to the "
                 "constructed scene."],
                ["Distance", "0 – 1",
                 "Reduces direct level and high-frequency air."],
                ["Space", "0 – 1",
                 "Adds short ground and boundary reflections — not an indoor "
                 "reverb tail."],
                ["Ambience", "0 – 1", "Level of the loaded recording."],
                ["Match", "0 – 1",
                 "How much slow brightness movement derived from the recording "
                 "is applied to the placed source."],
                ["Width", "0 – 1",
                 "Stereo width of the environment bed. The direct source keeps "
                 "its original position."],
                ["Duck", "0 – 1",
                 "Gently lowers the ambience during foreground audio, for "
                 "intelligibility."],
                ["Output", "±12 dB", "Final trim."],
                ["Source", "Sample / Live",
                 "**Sample** uses the dropped recording. **Live** takes the "
                 "environment from another track via the Environment Sender."],
            ],
        },
    ],
    "banks": [
        {"name": "Placement",
         "encoders": ["Place", "Distance", "Space", "Ambience", "Match",
                      "Width", "Duck", "Output"]},
        {"name": "Source",
         "encoders": ["Source"],
         "note": "The less frequently changed Source selector sits on its own "
                 "bank."},
    ],
    "workflow": [
        {"title": "Using a live environment from another track",
         "text": "Put `Scene Placer Environment Sender v0.1.amxd` on the "
                 "environment track and choose **Live** in the main device. The "
                 "sender is transparent — it passes that track through "
                 "unchanged. **Use only one sender at a time in a Set.**"},
    ],
    "gotchas": [
        "The sample path is remembered by `live.drop`. Keep the source file "
        "available, or use **Collect All and Save** when moving the Set.",
    ],
    "rebuild": [
        "`node scripts/build_scene_placer.js`, then "
        "`node tests/test_structure.js`.",
    ],
})

# --------------------------------------------------------------------------
# FALSE MEMORY
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "false-memory",
    "name": "False Memory",
    "kind": "Audio Effect",
    "author": "ChatGPT",
    "status": "Working",
    "folder": "false-memory",
    "tagline": "Degradation effect — parallel analog and digital damage paths "
               "under one intensity macro.",
    "blurb":
        "A clean-room build from the published False Memory documentation. "
        "**Memory** is the master destruction intensity; **Character** "
        "crossfades between parallel analog and digital paths, and Drift, "
        "oxide dropout, Fog and Ghosts follow that stage. At Memory 0 the "
        "output is guaranteed clean even if Mix is fully wet.",
    "quickstart": [
        "Drag `device/False Memory.amxd` onto an audio or MIDI track.",
        "Raise **Memory** — that's the master intensity for everything else.",
        "Move **Character** to crossfade between the analog and digital paths, "
        "then pick the Type for each.",
        "**Randomize** for a new starting point — it leaves Mix, Hiss and "
        "Crackle alone.",
    ],
    "controls": [
        {
            "title": "Performance",
            "rows": [
                ["Memory", "0 – 1",
                 "Master destruction intensity. **At zero the output is clean**, "
                 "whatever Mix is doing."],
                ["Character", "0 – 1",
                 "Crossfades the parallel analog and digital paths."],
                ["Damage", "0 – 1", "Severity of the degradation."],
                ["Drift", "0 – 1", "Pitch/time instability."],
                ["Fog", "0 – 1", "Smearing haze over the signal."],
                ["Ghosts", "0 – 1", "Displaced repeats and imprints."],
                ["Mix", "0 – 1", "Dry/wet."],
                ["Randomize", "button",
                 "Rerolls the controls — but leaves Mix, Hiss and Crackle "
                 "unchanged, matching the documented exception."],
            ],
        },
        {
            "title": "Modes & texture",
            "rows": [
                ["Analog Type", "Cassette / Reel / VHS",
                 "Analog modes emphasise bandwidth loss, saturation, wow/flutter "
                 "and texture."],
                ["Digital Type", "Lo-fi / Circuit / Data-mosh",
                 "Digital modes emphasise sample-rate and bit-depth reduction, "
                 "and buffer repeats."],
                ["Fog Type", "Tonal / Inharmonic / Evolving", "Flavour of the fog."],
                ["Ghost Type", "Echoes / Imprints / Granular",
                 "Flavour of the ghosts."],
                ["Hiss / Crackle", "0 – 1", "Noise floor and surface noise."],
                ["Evolve", "Off / On",
                 "Pushes Memory, Damage, Fog and Ghosts toward maximum over "
                 "**Evolve Time**. Those four controls **resist manual changes** "
                 "until Evolve is switched off."],
                ["Evolve Time", "1 – 64 min", "How long the journey takes."],
            ],
        },
    ],
    "banks": [
        {"name": "Performance",
         "encoders": ["Memory", "Character", "Damage", "Drift", "Fog",
                      "Ghosts", "Mix", "Randomize"],
         "note": "Arranged for live playing — macro intensity and the six most "
                 "audible gestures under one hand, Randomize at the far right."},
        {"name": "Modes",
         "encoders": ["Analog Type", "Digital Type", "Fog Type", "Ghost Type",
                      "Hiss", "Crackle", "Evolve Time", "Evolve"],
         "note": "The choices you change less often."},
    ],
    "workflow": [
        {"title": "Memory is the safety valve",
         "text": "Because zero Memory guarantees a clean output regardless of "
                 "Mix, you can automate Memory alone to bring the whole effect "
                 "in and out without touching anything else."},
    ],
    "gotchas": [
        "While **Evolve** is on, Memory, Damage, Fog and Ghosts won't respond "
        "to manual changes — switch it off first.",
    ],
    "rebuild": [
        "`node scripts/build_false_memory.js`, then "
        "`node tests/test_structure.js`. The editable `.maxpat` and the "
        "packaged `.amxd` are generated together; no external abstractions, "
        "samples or js at runtime.",
    ],
})

# --------------------------------------------------------------------------
# TAPE ERROR
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "tape-error",
    "image_aliases": [],
    "extra_images": [{"file": "tape-error-trigger",
                      "caption": "Tape Error Trigger (MIDI track)"}],
    "name": "Tape Error",
    "kind": "Audio Effect",
    "author": "ChatGPT",
    "status": "Working",
    "folder": "Tape Error",
    "tagline": "Fire a tape fault on an audio track from a note on a MIDI "
               "track — velocity is severity.",
    "blurb":
        "**Two devices**, communicating via a shared channel number (1–16), so "
        "you can run several independent pairs in one Set. Audio is written "
        "continuously to a 12-second tape buffer with a read head chasing the "
        "write head; a trigger sags the motor speed, so pitch drops, the head "
        "falls behind, and the dropout smears in earlier programme material "
        "before over-speeding to wind the tape back in.",
    "quickstart": [
        "Put **Tape Error** on the audio track to be glitched, and **Tape Error "
        "Trigger** on the MIDI track that will fire it.",
        "Set both devices' **Chan** to the same number.",
        "Any note-on on the MIDI track fires one tape error. **Velocity = "
        "severity**, scaled by the Severity dial — so the dial sets the ceiling.",
        "The **Glitch** button on the audio device fires a test event "
        "(equivalent to velocity 100).",
    ],
    "controls": [
        {
            "title": "Audio device",
            "rows": [
                ["Chan", "1 – 16",
                 "Must match the trigger device. Lets several pairs coexist."],
                ["Severity", "0 – 1",
                 "Depth of slowdown, dropout and crackle — the ceiling that "
                 "incoming velocity scales against."],
                ["Length", "0.05 – 2 s",
                 "Nominal event duration. Actual duration is randomised around "
                 "this."],
                ["Muffle", "0 – 1",
                 "How dull the sound gets during slowdown and recovery."],
                ["Vary", "0 – 1",
                 "How much every parameter is re-randomised per event. 0 = "
                 "repeatable, 1 = wild. (Appears as `Variation` in Live's "
                 "parameter list.)"],
                ["Dry/Wet", "0 – 1",
                 "Usually leave at 100 % — the device is transparent when idle."],
                ["Glitch", "button", "Fires a test event."],
            ],
        },
        {
            "title": "Trigger device (MIDI track)",
            "rows": [
                ["Chan", "1 – 16", "Must match the audio device."],
            ],
        },
    ],
    "banks": [],
    "workflow": [
        {"title": "Tuning it by ear",
         "text": "All DSP is one gen~ codebox. Values worth adjusting after "
                 "listening: slowdown depth range (`rdepth`), motor inertia "
                 "(`0.0012` — smaller is more sluggish and tapey), catch-up "
                 "speed (`0.045`), crackle density (`0.9975` threshold), and "
                 "the muffle floor (`650` Hz)."},
    ],
    "gotchas": [
        "**These are `.maxpat` files, not draggable devices** in the original "
        "workflow: paste them into blank M4L shells. Drop a blank Max Audio "
        "Effect, click Edit, Select All + delete, then open `TapeError.maxpat` "
        "in Max, Select All, Copy, and Paste into the device patcher. Cmd+S. "
        "Same procedure with a blank Max **MIDI** Effect for "
        "`TapeErrorTrigger.maxpat`. (Built `.amxd` copies are in the folder.)",
    ],
    "rebuild": [
        "The patches are the source: `TapeError.maxpat` and "
        "`TapeErrorTrigger.maxpat`.",
    ],
})

# --------------------------------------------------------------------------
# STRIP SILENCE
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "strip-silence",
    "image_aliases": ["stripsilence"],
    "name": "Strip Silence",
    "kind": "Audio Effect",
    "author": "ChatGPT",
    "status": "v2",
    "folder": "StripSilence",
    "tagline": "Removes the silence from arrangement recordings — non-"
               "destructive clip trimming, one undo step.",
    "blurb":
        "Drop it on an audio track, set a threshold, press **Strip** — every "
        "unwarped arrangement clip on that track is rebuilt with its silent "
        "sections removed, muted, or split out, exactly as if you'd cut and "
        "trimmed by hand. No new audio files are created, and one Cmd+Z undoes "
        "the whole run. Every operation is verified by reading back what Live "
        "actually did; on any mismatch the original clip is restored "
        "automatically.",
    "quickstart": [
        "Drop `StripSilence.amxd` onto the **audio track** containing the "
        "recording. It must sit directly on the track, not inside a rack.",
        "Set **Thresh** (start ~−48 dB), **MinSil**, **Pad** and **MinAud**.",
        "Choose a **Mode** and press **Strip**. The status line reports "
        "progress and the result.",
        "Optionally press **Close Gaps** afterwards to ripple everything "
        "together.",
        "Not happy? **Cmd+Z once** — each button press is a single undo step.",
    ],
    "controls": [
        {
            "title": "Controls",
            "rows": [
                ["Thresh", "−80 … −12 dB",
                 "Anything quieter counts as silence. Start around −48 dB; "
                 "raise toward −36 for noisy recordings."],
                ["MinSil", "20 – 2000 ms",
                 "Silences shorter than this are left alone — stops it chopping "
                 "between words. Default 250 ms."],
                ["Pad", "0 – 500 ms",
                 "Audio kept either side of each region so attacks and tails "
                 "aren't clipped. Default 40 ms."],
                ["MinAud", "20 – 1000 ms",
                 "Audio blips shorter than this are treated as silence — "
                 "removes clicks. Default 80 ms."],
                ["Mode", "Delete / Mute / Split",
                 "**Delete** removes silence and leaves gaps. **Mute** makes "
                 "silent parts separate muted clips. **Split** just cuts at the "
                 "boundaries."],
                ["Strip", "button", "Runs the pass."],
                ["Close Gaps", "button",
                 "Ripples everything together: the first clip stays put, every "
                 "following clip shifts left to sit back-to-back. Works on any "
                 "clips (no analysis involved); contiguous or overlapping clips "
                 "are left alone."],
            ],
        },
    ],
    "banks": [],
    "workflow": [
        {"title": "Close Gaps changes musical timing",
         "text": "Rippling clips together moves them relative to the grid and "
                 "to other tracks. It's meant for spoken word and sound-design "
                 "edits, not beat-aligned material."},
        {"title": "If something fails",
         "text": "The status line says so, and full diagnostics print to the "
                 "Max window — open the device in the Max editor to see them. "
                 "Trim support is probed on a backup copy *before* your "
                 "original is touched."},
    ],
    "gotchas": [
        "**Unwarped clips only.** Warped clips are skipped. Arrangement "
        "recordings are unwarped by default; to process a warped clip, switch "
        "Warp off first.",
        "**Live 12.1 or later** — it needs the Max 9 engine, because the JS is "
        "embedded via `v8`. On Live 12.0, edit the device and replace the `v8` "
        "object with `js strip_silence.js`, keeping the .js beside the .amxd.",
        "Constant tempo assumed — tempo automation across the clip will "
        "misplace regions.",
        "Use **one instance at a time**: instances share the analysis buffer "
        "name.",
        "Clip fades aren't recreated on the new boundaries; add them after "
        "stripping.",
        "Each file is loaded fully into RAM during analysis. As with anything "
        "that edits your arrangement — test on a copy of the Set first.",
    ],
    "rebuild": [
        "`python3 build_device.py` rebuilds the `.amxd` and `.maxpat` from "
        "`strip_silence.js`, giving a code-only edit → rebuild → drop-into-Live "
        "workflow.",
    ],
})

# --------------------------------------------------------------------------
# DISINTEGRATION
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "disintegration",
    "name": "Disintegration",
    "kind": "Audio Effect",
    "author": "ChatGPT",
    "status": "Prototype 0.3.1",
    "folder": "Disintegration",
    "tagline": "Cumulative tape-oxide loss — one reel, deterministic damage, "
               "256 passes.",
    "blurb":
        "Models a reel wearing out. The damage pattern is **deterministic for "
        "one reel**: increasing Passes adds damage without moving or healing "
        "any of the earlier dropouts. High-frequency material fails faster than "
        "the low-frequency body, so early wear is heard as lost sheen before it "
        "becomes silence. Fixed \"relic\" islands guarantee that pass 256 "
        "leaves a few filtered fragments rather than mathematical silence.",
    "quickstart": [
        "Drag `Disintegration.amxd` onto an audio track.",
        "Move **Passes** by hand to audition any state from 0 (clean) to 256.",
        "For automatic ageing, turn **Run** on: Passes increments by one at "
        "each loop boundary while the transport runs.",
        "**Follow = Clip** uses a looped Session clip on the device's track for "
        "its loop length. **Manual** uses the **Cycle** setting instead.",
        "**New Reel** generates a different permanent damage map.",
    ],
    "controls": [
        {
            "title": "Controls",
            "rows": [
                ["Passes", "0 – 256",
                 "0 = clean, 256 = near-total loss with a few surviving "
                 "fragments."],
                ["Run", "Off / On",
                 "Increments Passes by one at each playing-clip loop boundary "
                 "(or manual Cycle boundary) while Live's transport runs."],
                ["Follow", "Manual / Clip",
                 "**Clip** uses a looped Session clip playing on the device's "
                 "track for its exact loop length and boundary events. "
                 "**Manual** uses Cycle."],
                ["Cycle", "1 / 2 / 4 / 8 / 16 bars",
                 "Bar length follows Live's current time-signature numerator. "
                 "Used whenever Clip follow is off or no looped Session clip is "
                 "playing."],
                ["New Reel", "button",
                 "Generates a different permanent damage map, then returns to "
                 "Ready."],
                ["Reel Seed", "1 – 999999",
                 "The reel's identity — the number behind the damage map."],
            ],
        },
    ],
    "banks": [
        {"name": "Bank 1",
         "encoders": ["Passes", "Run", "Follow", "Cycle", "New Reel"],
         "note": "The remaining three encoders are intentionally empty. The "
                 "buttons above the display toggle Run and Follow, advance "
                 "Cycle and trigger New Reel. On the Push display Follow reads "
                 "Manual or Clip; New Reel reads Ready and briefly shows New."},
    ],
    "workflow": [
        {"title": "The damage model",
         "text": "Four fixed scales combine: broad holes that emerge late and "
                 "expand slowly; medium oxide-loss regions; short pits and "
                 "frayed edges; and dust-scale losses that break the final "
                 "passes into fragments. Sustained material falls away first, "
                 "while strong attacks can briefly print through resilient "
                 "regions. A restrained nonlinear stage adds compression as the "
                 "reel ages."},
        {"title": "It's source-dependent on purpose",
         "text": "Pads, drums, speech and full mixes expose different remnants "
                 "at the same Passes value. Judge the voicing by ear against "
                 "your own material. The horizontal meter shows how much "
                 "material is surviving."},
    ],
    "gotchas": [
        "Automatic following currently targets **looped Session View clips**. "
        "Arrangement playback, stopped tracks and non-looped clips fall back to "
        "the manual Cycle value.",
        "Developed and tested for the Push 3 controller; Standalone hasn't been "
        "tested.",
    ],
    "rebuild": [
        "`source/Disintegration.maxpat` is the readable patch; the `.amxd` is "
        "built by `scripts/build_device.mjs`. Earlier builds and their notes "
        "are in `releases/`.",
    ],
})

# --------------------------------------------------------------------------
# MAGNABELT
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "magnabelt",
    "name": "Magnabelt",
    "kind": "Instrument",
    "author": "ChatGPT",
    "status": "v1.0",
    "folder": "magnabelt",
    "tagline": "Spiral-belt sampler after Holger Czukay's IBM dictaphone — "
               "one wandering head, adjacent passes, imperfect erasure.",
    "blurb":
        "Inspired by the IBM Executary 213 dictation machines Czukay played "
        "on David Sylvian's *Brilliant Trees*. A loaded sample becomes a "
        "circular magnetic belt with a three-layer memory: the **current "
        "pass** (the head, inside Start/End), **adjacent passes** one Turn "
        "Time either side (Tracking), and **old residue** seven turns back "
        "(Ghost — imperfect erasure, not a delay tap). Machine wear, rare "
        "slips and a deliberately grubby internal ambience sit on top. Not a "
        "circuit model — an interpretation of the technique.",
    "quickstart": [
        "Drop `Magnabelt v1.0.amxd` on a **MIDI track**. Drop audio on "
        "**DROP AUDIO HERE** or press **LOAD BELT**.",
        "Gate Mode **Manual** = self-running; **MIDI** = notes or Push pads "
        "open the playback key like an instrument.",
        "Drag the orange **Start**, amber **End** and white **Head** lines on "
        "the belt display. Move **Speed** away from zero — negative reverses.",
        "Raise **Tracking**, then **Ghost**, then moderate **Instability**.",
        "A good first setting: Manual, Speed +0.45x, Turn 6 s, Tracking 35, "
        "Ghost 20, Instability 30, Wander 35, Flutter 20, Slip 8, Send 30, "
        "Decay 55, Dark 65, Wear 25 — then move only Head, Speed and Send "
        "for a minute.",
    ],
    "controls": [
        {
            "title": "Belt / key",
            "rows": [
                ["Start / End", "0 – 100 %",
                 "The active circular region. Every adjacent pass and ghost "
                 "wraps inside these boundaries."],
                ["Head Position", "0 – 100 %",
                 "Moves the reader **immediately** — drag the white line, "
                 "automate it, or play it from Push for abrupt fragments."],
                ["Tape Speed", "−2x … +2x",
                 "True varispeed: pitch and duration together. Zero stops "
                 "audible playback; negative reverses the belt."],
                ["Turn Time", "1 – 12 s",
                 "Source-time spacing between neighbouring spiral passes. "
                 "Sets what Tracking and Ghost reach, and how far one "
                 "Backstep jumps. It does **not** resize the loop or set an "
                 "echo tempo."],
                ["Key / Gate Mode", "toggle · Manual / MIDI",
                 "The IBM-style playback key. Manual latches it; MIDI follows "
                 "held notes."],
                ["Backstep", "button",
                 "Jumps exactly one Turn Time backwards from the position "
                 "currently playing."],
            ],
        },
        {
            "title": "Machine",
            "rows": [
                ["Tracking", "0 – 100 %",
                 "Blends the neighbouring pass before or after the head — "
                 "the head hearing sideways into nearby memory."],
                ["Ghost", "0 – 100 %",
                 "Faint material **seven turns behind** — incompletely "
                 "erased residue. Long loops and big Turn values make it "
                 "feel most remote."],
                ["Instability", "0 – 100 %",
                 "Master depth for wander, flutter and tracking drift; also "
                 "raises the probability of rare faults."],
                ["Wander / Flutter", "0 – 100 %",
                 "Wander is slow, non-repeating speed drift (seasick, not "
                 "vibrato); Flutter is faster pitch tremor from two "
                 "mismatched cycles."],
                ["Slip", "0 – 100 %",
                 "Likelihood and severity of occasional slowdowns, dropouts "
                 "or temporary jumps to a neighbouring pass. Intentionally "
                 "rare — it never becomes metronomic."],
                ["Bandwidth / Drive", "0 – 100 %",
                 "Bandwidth opens from veiled dictation tone to a clearer "
                 "path; Drive saturates."],
                ["Hiss / Hum / Output", "0 – 100 % · dB",
                 "Hiss is high-frequency grain; Hum is 50/100 Hz mains "
                 "residue; Output is the final trim — leave headroom when "
                 "Drive, Tracking and Space are high."],
            ],
        },
        {
            "title": "Studio space",
            "intro": "A worn internal ambience **after** the playback key — "
                     "close the key and the room finishes the phrase. Short "
                     "recirculating delays and diffusion, not a pristine hall.",
            "rows": [
                ["Send", "0 – 100 %", "How much machine output enters the room."],
                ["Decay", "0 – 100 %",
                 "Feedback and tail length. High settings can accumulate."],
                ["Dark", "0 – 100 %",
                 "Lowers the return bandwidth for a distant, enclosed room."],
                ["Wear", "0 – 100 %",
                 "Saturation and slow level movement inside the return."],
                ["Space Type", "Room / Plate / Chamber",
                 "Room is compact, Plate balanced, Chamber largest."],
            ],
        },
    ],
    "banks": [
        {"name": "Perform",
         "encoders": ["Head", "Speed", "Key", "Backstep", "Tracking", "Ghost",
                      "Instability", "Space"],
         "note": "Deliberately performance-led — motion, memory, keying and "
                 "ambience under one hand."},
        {"name": "Belt",
         "encoders": ["Start", "End", "Head", "Speed", "Turn", "Gate", "Key",
                      "Backstep"]},
        {"name": "Machine",
         "encoders": ["Instability", "Wander", "Flutter", "Slip", "Tracking",
                      "Ghost", "Bandwidth", "Drive"]},
        {"name": "Texture Space",
         "encoders": ["Hiss", "Hum", "Space", "Decay", "Dark", "Wear", "Mode",
                      "Output"]},
    ],
    "workflow": [
        {"title": "Three performance gestures",
         "text": "**Pad and reveal** — MIDI gate, hold a pad, move Head, "
                 "release; the belt keeps travelling silently so the next "
                 "note reveals a different moment. **Turn and answer** — "
                 "press Backstep, then raise Tracking: the new turn and its "
                 "damaged neighbour at once. **Send the absence** — raise "
                 "Space Send, then close the Key; the source disappears "
                 "while the worn room finishes the phrase."},
        {"title": "Recipes",
         "text": "**Haunted room** Manual, Speed −0.35, Turn 6, Track 55, "
                 "Ghost 45, Instability 35, Send 55, Dark 75, Wear 30 · "
                 "**Cut-up instrument** MIDI, Speed +1.0 or −0.7, Turn 2, "
                 "Track 30, Ghost 12, Instability 20, Slip 5, Send 22 · "
                 "**Unstable archive** Manual, Speed +0.25, Turn 9, Track "
                 "72, Ghost 65, Instability 70, Slip 25, Send 65, Chamber."},
        {"title": "The animated reels",
         "text": "The belt display — draggable Start/End/Head lines and the "
                 "two spinning reels whose speed follows Tape Speed — is a "
                 "single **v8ui** object with its drawing code embedded in "
                 "the patch (mgraphics vector drawing, a `metro 50` driving "
                 "a `tick` that advances the reel angle by the current rate). "
                 "No external js file, so **no freeze is needed** — the "
                 "technique to steal for future devices."},
    ],
    "gotchas": [
        "The **Turn readout is mislabelled 'ms'** in v1.0 — read it as "
        "seconds: 3.25 means 3.25 s between passes. The engine is correct; "
        "only the unit label is wrong.",
        "**Head movement crackles by design** — the reader jumps without a "
        "crossfade, so continuous dial ramps become rough scrubbing. "
        "Automate sparse jumps rather than drawing ramps.",
        "The Live Set stores the sample **path**, not the audio. If the "
        "file moves, drop it in again — and use Collect All and Save for "
        "portability.",
        "No sound? Check: belt loaded, Speed not zero, Key open, Start "
        "before End, Output up.",
    ],
    "rebuild": [
        "`node scripts/build_magnabelt.js` generates `Magnabelt.maxpat`, "
        "`Magnabelt.amxd` and `Magnabelt v1.0.amxd` from nothing. All code "
        "is embedded (v8ui + v8.codebox) — **no freeze needed**.",
        "Tests live in `tests/` — packaging, banks, head/backstep, MIDI "
        "gating and pass gains — plus a Max host test patch.",
    ],
})

# --------------------------------------------------------------------------
# EVENING STAR
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "evening-star",
    "name": "Evening Star",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "v0.3",
    "facts": {"version": "0.3", "push screen": "Live 13 / Max 9.2"},
    "folder": "Evening Star Device",
    "extra_images": [{"file": "evening-star-push", "caption": "Push 3 screen, Live 13 (rendered offline; Push's own font differs slightly)"}],
    "tagline": "Frippertronics twin tape-loop system — two machine pairs "
               "that build slow soundscapes, darken with every pass and ebb "
               "away on command.",
    "blurb":
        "The two-Revox tape-delay feedback rig Eno set up for Fripp in 1972 "
        "(*No Pussyfooting*, *Evening Star*, the *Gone to Earth* loops), "
        "twice over. Each of the two loops is a circular tape whose length "
        "**is** the delay time: what you play recirculates, and every pass "
        "is a new tape generation — high end fades, saturation creeps in, "
        "and at higher **Wear** settings dropouts get printed permanently "
        "onto the tape. Separate Record and Listen switches per loop let "
        "you build on one machine, freeze it, work on the other, then bring "
        "both back and overdub over the lot. Named after the 1975 Fripp & "
        "Eno album.",
    "quickstart": [
        "Drop `EveningStar.amxd` (v0.3) on an **audio track**, in front of "
        "guitar or any input. Loop 1 starts armed (REC and EAR on).",
        "Play a phrase; it returns after **Time 1** and stacks up at the "
        "**Feedback 1** rate. Keep playing into the wash.",
        "Switch loop 1's **REC** off (its tape keeps playing), switch loop "
        "2's **REC** and **EAR** on, and build something different at a "
        "different Time.",
        "Bring loop 1's REC back and overdub over everything.",
        "Press **Ebb** and let the whole thing fade over **Ebb Time**; "
        "press again mid-fade to catch it and hold.",
        "For Basinski-style disintegration: build a loop, REC off, "
        "Feedback 100 %, Wear above 70 %, walk away.",
    ],
    "controls": [
        {
            "title": "Per machine pair",
            "rows": [
                ["Time 1 / Time 2", "0.5 - 30 s",
                 "The loop length — the distance between the two tape "
                 "machines. The right-hand reel in the display moves with "
                 "it. Changes glide over about a second, like dragging a "
                 "machine across the floor, rather than jumping cleanly."],
                ["Feedback 1 / 2", "0 - 105 %",
                 "Per-pass survival. 100 % sustains (Wear still dulls it — "
                 "that's the tape); above 100 % swells; below, the loop "
                 "ebbs at its own rate."],
                ["Record (REC)", "toggle",
                 "Feeds the input onto that loop's tape. Red dot in the "
                 "display — clickable there too."],
                ["Listen (EAR)", "toggle",
                 "Makes the loop audible. **Both off = full freeze**: the "
                 "tape holds its contents exactly, silently, indefinitely. "
                 "Record on with Listen off = silent overdub. Listen on "
                 "with Record off = playback, still decaying per pass."],
                ["Speed 1 / 2", "Reverse / Rev Half / Half / Normal",
                 "Normal locks the read head to the write head — a true "
                 "tape pair. Half plays an octave down; Reverse and Rev "
                 "Half let the head drift round the loop against the "
                 "writing, endlessly recombining the material."],
                ["Level 1 / 2", "0 - 100 %", "That loop's output volume."],
            ],
        },
        {
            "title": "Tape",
            "rows": [
                ["Wear", "0 - 100 %",
                 "Generation loss, on a power curve. Below ~30 % it is "
                 "gentle dulling; at full, each pass is filtered down "
                 "toward ~440 Hz, saturated hard, and random segments are "
                 "dipped — and because the damage is written back onto the "
                 "tape, it accumulates pass after pass."],
                ["Wow", "0 - 100 %",
                 "Slow twin-sine pitch drift on both loops' read heads."],
                ["Hiss", "0 - 100 %",
                 "Tape-noise floor added on every pass while a loop "
                 "circulates — an idling loop slowly drowns in it. "
                 "Wear-scaled crackle rides on top."],
                ["Sync", "Free / Half / Same / Double",
                 "Locks Loop 2's time to a ratio of Loop 1's. In Free, "
                 "Time 2 is its own dial. Mismatched times are where the "
                 "deep tidal washes live — two loops that never realign."],
                ["Ebb / Ebb Time", "button - 5 - 300 s",
                 "One press starts a slow fade of both loops over Ebb "
                 "Time; a second press catches the fade and holds at that "
                 "level. The amber bar in the display tracks it. After a "
                 "full fade the tapes are wiped and feedback restores "
                 "itself."],
            ],
        },
        {
            "title": "Mix",
            "rows": [
                ["Dry", "0 - 100 %", "The untreated input, always live."],
                ["Loops", "0 - 100 %", "Both loops' combined return."],
                ["Output", "-18 - +6 dB", "Final trim before the safety clip."],
            ],
        },
    ],
    "banks": [
        {"name": "Perform", "encoders": ["Feedbk 1", "Feedbk 2", "Time 1", "Time 2", "Dry", "Loops", "Ebb Time", "Output"], "buttons": ["Rec 1", "Ear 1", "Rec 2", "Ear 2", "Ebb", "Screen"], "note": "The playing surface: both feedbacks and times under one hand, transport on the button row."},
        {"name": "Machines", "encoders": ["Time 1", "Speed 1", "Feedbk 1", "Level 1", "Time 2", "Speed 2", "Feedbk 2", "Level 2"], "buttons": ["Rec 1", "Ear 1", "Rec 2", "Ear 2", "Screen"]},
        {"name": "Tape", "encoders": ["Wear", "Wow", "Hiss", "Sync", "Ebb Time", "Dry", "Loops", "Output"], "buttons": ["Ebb", "Screen"], "note": "**Screen** is the last button above the display (slot 8) in every bank: it switches between the device's own picture and Push's normal view."},
    ],
    "workflow": [
        {"title": "the display",
         "text": "Each row is one machine pair: reel spacing follows that "
                 "loop's Time, the spokes rotate at its speed and direction, "
                 "and the tape line between the reels darkens as the loop "
                 "fills. The REC and EAR dots are clickable."},
        {"title": "driving it like Fripp",
         "text": "It rewards restraint: long gaps between phrases, one loop "
                 "carrying a drone while the other takes melody, and "
                 "Feedback ridden like a fader rather than set and left. "
                 "Half speed on a loop of sustained playing is the classic "
                 "shimmering undertow."},
    ],
    "gotchas": [
        "Both switches off is a **freeze**, not a mute — the loop keeps its "
        "contents and stops decaying. If a loop seems to have vanished, "
        "check its EAR dot before assuming it's gone.",
        "Hiss builds on every circulating pass, not just while recording — "
        "at high settings an idling loop will eventually become pure tape "
        "noise. That's a feature, but mind it in quiet mixes.",
        "Wear dropouts above ~40 % are printed permanently onto the tape. "
        "There is no undo — reduce Wear **before** the pass you want to "
        "keep, not after.",
        "Loop buffers hold 30 s at 48 kHz; at 88.2/96 kHz the maximum Time "
        "shrinks proportionally.",
    ],
    "sections": [
        {"label": "push 3 screen", "type": "notes", "data": [
            {"title": "what it shows",
             "text": "Two **Revox-style tape rows**, one per loop. The gap between the reels is that loop's Time, the strand between them shows what's on the tape, and each row reads its length, direction and speed (for example `REV HALF`). On the right, a dusk sky with an evening star that brightens as the loops fill."},
            {"title": "the screen button",
             "text": "**Screen** is the last button above the display, in every bank. It switches between this picture and Push's normal view. Push still draws the encoder names and values on top of the picture, so turning an encoder works exactly as before."},
            {"title": "what it needs",
             "text": "Live 13 with Max 9.2 or later, and Push 3, tethered or standalone. Custom Push graphics are a Live 13 beta feature, so Ableton may still change how they work. The picture is drawn only while this device is the one showing on Push."},
            {"title": "confirmed on push",
             "text": "Simon has run this screen on Push 3 (23 Nov 2026). The picture above is the offline render from the Push Screen Kit simulator."},
        ]},
        {"label": "rebuilding", "type": "notes", "data": [
        "`python3 build_eveningstar_v03.py` builds v0.3 on top of the v0.2 Node build: it adds each loop's read position from gen~, the screen js and the Screen button, then writes a frozen `Evening Star v0.3.amxd` and `EveningStar.amxd`. The loop engine is unchanged. If you change the loop engine, run `node build_eveningstar.js` first (it writes the v0.2 `EveningStar.maxpat` this script reads), then this one.",
        "`node build_eveningstar.js` in `Evening Star Device/` regenerates "
        "the `.maxpat` and both `.amxd` files from scratch.",
        "`node tests/sim_eveningstar.js` runs the 53-check suite: a JS port "
        "of the gen~ loop engine (recirculation, decay, freeze/overdub "
        "semantics, head motion, ebb, NaN safety) plus structural checks.",
        "Everything is embedded — gen~ codebox, inline v8ui and v8.codebox "
        "— **no freeze needed**, ever.",
    ]}],
})

# --------------------------------------------------------------------------
# MOOD
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "mood",
    "name": "Mood",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "Awaiting test · v1.1 Push screen",
    "facts": {"version": "1.1", "push screen": "Live 13 / Max 9.2"},
    "folder": "Mood Device",
    "extra_images": [{"file": "mood-push", "caption": "Push 3 screen, Live 13 (rendered offline; Push's own font differs slightly)"}],
    "tagline": "Micro-looper into reverb, delay or slip sampler after the "
               "Chase Bliss MOOD MKII — with a shared sample-rate clock.",
    "blurb":
        "Two channels, exactly like the pedal: a **micro-looper** (Env / Tape "
        "/ Stretch) that is always listening and loops the last LENGTH of "
        "audio when you flip it to play, feeding a **wet channel** (Reverb / "
        "Delay / Slip) with Freeze. One CLOCK sets the sample rate of both, "
        "stepping through harmonized ratios so loops change length and pitch "
        "together with the delay times. The whole DSP is one gen~ codebox; "
        "four Push 3 banks cover the panel, the switches, the hidden options "
        "and the dips.",
    "quickstart": [
        "Drop `Mood.amxd` on an audio track.",
        "Play something, then flip **Loop** to play: the last **Length** of "
        "audio loops. **L.Modify** sets Tape speed in octaves.",
        "Set **Wet Mode** and **Routing** to Loop to send the loop through "
        "Reverb, Delay or Slip; **Freeze** holds it.",
        "Turn **Clock** down for longer, lower, crunchier loops and delays.",
    ],
    "controls": [
        {"title": "Mood", "rows": [
            ["Mix", "0 - 100%",
             "Equal-power balance between input and both channels. With both "
             "channels off the dry passes at unity regardless."],
            ["Clock", "0 - 100%",
             "Shared sample rate in harmonized steps (1, 4/3, 3/2, 2, 3, 4, "
             "6, 8); loop length/pitch and delay times follow. Changing it "
             "while a loop plays re-pitches the loop, like the pedal."],
            ["Time", "0 - 100%",
             "Reverb decay/size, delay time, slip refresh rate."],
            ["Modify", "0 - 100%",
             "Reverb smear, delay feedback, slip speed and direction (left "
             "half reverse, 75% = normal, 100% = double)."],
            ["Length", "0 - 100%",
             "Loop length (Tape) or slice size (Env, Stretch) — 21 ms to "
             "2.7 s at full clock, up to 22 s at clock 0."],
            ["L.Modify", "0 - 100%",
             "Env sensitivity; Tape speed in octave steps −4× to 4×, reverse "
             "on the left (70% = 1×); Stretch amount and direction (50% = "
             "frozen)."],
            ["Wet Mode", "Reverb / Delay / Slip", "Wet channel algorithm."],
            ["Loop Mode", "Env / Tape / Stretch", "Micro-looper algorithm."]]},
        {"title": "Switches", "rows": [
            ["Loop", "listen / play",
             "Always recording while listening (the wet channel's output "
             "when it is on); play loops what it just heard."],
            ["Overdub", "off / on",
             "Records the clean input on top of the playing loop (never the "
             "wet channel)."],
            ["Wet On", "off / on", "Wet channel footswitch."],
            ["Freeze", "off / on",
             "Infinitely repeats the current wet sound. Reverb/Delay: "
             "feedback to 1, input muted. Slip: the sampler stops "
             "refreshing."],
            ["Routing", "Input / In+Loop / Loop",
             "What the wet channel processes when both channels are on."],
            ["Spread", "off / on",
             "Stereo processing, per mode: offset read heads, separate L/R "
             "comb sets, right delay at 2/3 time."],
            ["MISO", "off / on", "Mono in, stereo out."],
            ["Dry Kill", "off / on", "Removes the dry signal."]]},
        {"title": "Hidden", "rows": [
            ["Tone", "0 - 100%",
             "Hi-cut on the wet channel — 0 open, 100% down to 1 kHz."],
            ["Width", "0 - 100%", "Wet stereo width when Spread is on."],
            ["Direct", "0 - 100%",
             "Clean micro-loop blend when routed through the wet channel."],
            ["Fade", "0 - 100%", "How fast loops fade while overdubbing."],
            ["Balance", "0 - 100%",
             "Relative level of the two channels; 50% = both unity."],
            ["Sync", "off / on",
             "Delay time / slip refresh follow the loop length."],
            ["Trails", "off / on",
             "Wet tail keeps fading after Wet On goes off."],
            ["No Dub", "off / on", "Overdub replaces instead of adds."]]},
        {"title": "Dips", "rows": [
            ["Half", "full / half", "Loop length half."],
            ["Smooth", "off / on",
             "Continuous Clock instead of harmonized steps."],
            ["Spr Solo", "Both / Looper / Wet",
             "Which channel Spread affects."]]},
    ],
    "banks": [
        {"name": "Mood", "encoders": ["Mix", "Clock", "Time", "Modify", "Length", "L.Modify", "Wet Mode", "Loop Mode"], "buttons": ["Screen"]},
        {"name": "Switches", "encoders": ["Loop", "Overdub", "Wet On", "Freeze", "Routing", "Spread", "MISO", "Dry Kill"], "buttons": ["Screen"]},
        {"name": "Hidden", "encoders": ["Tone", "Width", "Direct", "Fade", "Balance", "Sync", "Trails", "No Dub"], "buttons": ["Screen"]},
        {"name": "Dips", "encoders": ["Half", "Smooth", "Spr Solo"], "buttons": ["Screen"], "note": "**Screen** is the last button above the display (slot 8) in every bank: it switches between the device's own picture and Push's normal view."},
    ],
    "gotchas": [
        "The looper only records while **Loop** is on *listen*; flipping to "
        "*play* freezes the buffer. Nothing plays if you flip it before any "
        "audio has gone in.",
        "With **Routing** on Loop and **Wet On**, the loop is 100% wet — use "
        "**Direct** to hear it clean as well.",
        "**Mix** at 100% with both channels off still passes the dry at "
        "unity (pedal-style bypass).",
        "Hold functions (Overdub, Freeze) are toggles: map them to pads for "
        "momentary use.",
        "At Tape speeds other than 1×, overdubs do not land exactly where "
        "you hear the playback — the write follows the loop's own clock "
        "position.",
    ],
    "sections": [
        {"label": "push 3 screen", "type": "notes", "data": [
            {"title": "what it shows", "text": "**The flow, as in the manual: input, micro-looper, wet channel.** The Loop LED shows listening (red) or playing (green). While listening the looper strip rolls in the last Length of what the looper hears; flip Loop to play and it freezes into the loop with the real playhead (Tape: speed and direction; Env: the stuttered slice lights; Stretch: the grain crawling through). Overdub paints new layers on and Fade dims the old ones; the routing lines light when they carry sound. The wet channel is drawn per mode: Reverb a drifting cloud that lives as long as the real decay, Delay one ripple per repeat, Slip chunks thrown forwards or backwards; Freeze turns it to ice. Everything is tinted by the **mood ring**, which follows the Clock from calm violet-blue at full rate through green and amber to a stressed near-black. The right panel follows the bank (Mood, Switches, Hidden, Dips)."},
            {"title": "short loops", "text": "The loop picture is drawn from level readings 30 times a second, so loops shorter than about half a second show as a flat band."},
            {"title": "the screen button", "text": "**Screen** is the last button above the display, in every bank. It switches between this picture and Push's normal view. Push still draws the encoder names and values on top of the picture, so turning an encoder works exactly as before."},
            {"title": "what it needs", "text": "Live 13 with Max 9.2 or later, and Push 3. Custom Push graphics are a Live 13 beta feature, so Ableton may still change how they work. The picture is drawn only while this device is the one showing on Push."},
            {"title": "not yet tried on push", "text": "Built and checked in the offline Push Screen Kit simulator on 23 Nov 2026 (the picture above is its render); not yet run in Live or on Push. The old version is kept beside the new one."},
        ]},
        {"label": "rebuilding", "type": "notes", "data": [
            "`python3 \"Mood source/build_mood_v11.py\"` builds v1.1 from `Mood v1.0.amxd` with `Push Screen Kit/pushscreen_genfx.py`. The gen~ code only gains report outlets for the screen, so the sound is unchanged.",
        "`python3 build.py` in `Mood Device/Mood source/` regenerates the "
        "`.amxd` from `dsp.genexpr`; `python3 proto.py` runs the offline DSP "
        "checks (about 3 minutes)."
        ]},
    ],
})

# --------------------------------------------------------------------------
# BAD MOOD
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "bad-mood",
    "name": "Bad Mood",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "Awaiting test · v1.1 Push screen",
    "facts": {"version": "1.1", "push screen": "Live 13 / Max 9.2"},
    "folder": "Bad Mood Device",
    "extra_images": [{"file": "bad-mood-push", "caption": "Push 3 screen, Live 13 (rendered offline; Push's own font differs slightly)"}],
    "tagline": "Clocked micro-looper into a synthetic wet channel, after the "
               "Chase Bliss BAD MOOD — Burst/Radio/Mask loops, "
               "Soup/Relay/Flip, Cross and Glue.",
    "blurb":
        "A stereo audio effect that follows the pedal's signal flow: "
        "**Micro-looper channel → Wet channel → Glue → Output**. The looper "
        "is always listening; switch **Loop** on to play the last "
        "loop-length back as a step sequence (Burst), a five-station "
        "shortwave radio (Radio) or a threshold-masked loop (Mask). The wet "
        "channel is a modulated feedback reverb with shimmer (Soup), an "
        "equal-volume repeater with 1–8 repeats (Relay) or time-spread pitch "
        "harmonies (Flip). **Clock** sets the sample rate of both channels "
        "in harmonized steps. The whole DSP is one gen~ codebox, so the "
        "device has no dependencies. Four Push 3 banks mirror the front "
        "panel, the footswitches and dips, the character options and setup.",
    "quickstart": [
        "Drop `Bad Mood.amxd` on an audio track; map **Loop**, **Overdub**, "
        "**Wet On** and **Freeze** to pads.",
        "Play a phrase, switch **Loop** on: the last 0.68 s (Clock at 0) "
        "plays back. Pick a **Loop Mode**.",
        "Set **Wet Mode** to Soup and raise **Time**; **Modify** pushes it "
        "synthetic/metallic.",
        "Turn **Clock** to change sample rate, loop length and pitch in "
        "harmonized steps.",
    ],
    "controls": [
        {"title": "Bad Mood", "rows": [
            ["Mix", "0 - 100%", "Input vs BAD MOOD, both channels."],
            ["Clock", "8 steps",
             "Sample rate: loop length/resolution and wet quality/time. "
             "Steps 1, 4/3, 3/2, 2, 3, 4, 6, 8 unless **Smooth**."],
            ["Time", "0 - 100%",
             "Soup decay / Relay delay time / Flip lag between notes."],
            ["Modify", "0 - 100%",
             "Soup character / Relay repeats (1-8) / Flip harmony (8 sets)."],
            ["Length", "0 - 100%",
             "Burst step speed / Radio per-station parameter / Mask "
             "character."],
            ["L.Modify", "0 - 100%",
             "Burst sensitivity / Radio station scan / Mask threshold."],
            ["Wet Mode", "Soup / Relay / Flip",
             "Synthetic reverb, abstract repeater, chordcaster."],
            ["Loop Mode", "Burst / Radio / Mask",
             "Loop sequencer, shortwave looper, loop disguiser."]]},
        {"title": "Switches", "rows": [
            ["Loop", "listen / play",
             "Record (always listening) or play the micro-loop."],
            ["Overdub", "off / on",
             "Layer clean input onto the playing loop."],
            ["Wet On", "off / on", "Wet channel footswitch."],
            ["Freeze", "off / on", "Infinitely repeat the current sound."],
            ["Routing", "Input / In+Loop / Looper",
             "What feeds the wet channel when both are on."],
            ["Spread", "off / on",
             "Stereo spread: different L/R modulation, ping-pong repeats, "
             "detuned harmonies, offset loop read."],
            ["MISO", "off / on", "Mono in, stereo out."],
            ["Dry Kill", "off / on", "Remove the dry signal."]]},
        {"title": "Character", "rows": [
            ["Cross", "0 - 100%",
             "Pitch + loudness modulation from the other channel. Off by "
             "default."],
            ["Input Mod", "off / on", "Cross source becomes the input."],
            ["Glue", "0 - 100%",
             "End-of-chain saturator / destroyer — warming to bit-crushed "
             "above 50%."],
            ["Dry Glue", "off / on", "Glue on the dry signal too."],
            ["EQ", "0 - 100%",
             "Tilt: cw removes lows, ccw removes highs, noon = no effect."],
            ["Balance", "0 - 100%", "Looper vs wet loudness."],
            ["Blend", "0 - 100%",
             "Clean loop when routed through the wet channel."],
            ["Fade", "0 - 100%", "Old layers fade while overdubbing."]]},
        {"title": "Setup", "rows": [
            ["Sync", "off / on",
             "Wet times lock to loop-length divisions (÷1–8 set by Time)."],
            ["Trails", "off / on",
             "Wet tails continue after Wet On goes off."],
            ["Half", "off / on", "Loop length halved."],
            ["Smooth", "off / on", "Continuous Clock."],
            ["Spread Solo", "off / on", "Spread on the wet channel only."]]},
    ],
    "banks": [
        {"name": "Bad Mood", "encoders": ["Mix", "Clock", "Time", "Modify", "Length", "L.Modify", "Wet Mode", "Loop Mode"], "buttons": ["Screen"]},
        {"name": "Switches", "encoders": ["Loop", "Overdub", "Wet On", "Freeze", "Routing", "Spread", "MISO", "Dry Kill"], "buttons": ["Screen"]},
        {"name": "Character", "encoders": ["Cross", "Input Mod", "Glue", "Dry Glue", "EQ", "Balance", "Blend", "Fade"], "buttons": ["Screen"]},
        {"name": "Setup", "encoders": ["Sync", "Trails", "Half", "Smooth", "Spread Solo"], "buttons": ["Screen"], "note": "**Screen** is the last button above the display (slot 8) in every bank: it switches between the device's own picture and Push's normal view."},
    ],
    "workflow": [
        {"title": "the radio dial",
         "text": "In Radio mode, **L.Modify** scans five stations with "
                 "filtered static between them: Tape (Length = speed and "
                 "direction, ccw reverses), Ambient (slowdown, pitch kept), "
                 "Orchestral (octave and fifth voices drift in and out), "
                 "Shoegaze (frozen grains) and Dance (normal → half → "
                 "double speed)."},
    ],
    "gotchas": [
        "Soup is a modulated feedback network with shimmer, not a true "
        "spectral resynthesis (no FFT in gen~); high **Modify** shortens "
        "its tail a little.",
        "The loop is the last 0.68 s × Clock ratio (at 48 kHz) of what the "
        "looper heard — there is no separate record button.",
        "**Loop**, **Overdub**, **Wet On** and **Freeze** are toggles, not "
        "momentary switches: map them to pads.",
    ],
    "sections": [
        {"label": "push 3 screen", "type": "notes", "data": [
            {"title": "what it shows", "text": "**Loop, loop mode, wet, glue.** The micro-loop is wrapped into a ring with the real read heads; while listening it fills from what you play. **Burst** shows the eight steps as wedges starting where your onsets were caught, the playing step lit and a flash on each fill. **Radio** is a shortwave dial with the five stations, static filling the gaps from the real tuning amount. **Mask** marks the loud parts of the loop that get masked. The wet box draws **Soup** as four delay lines churning, **Relay** as its equal repeats (ping-pong with Spread) and **Flip** as the harmony voices on a stave. The output meter gets redder and coarser with Glue. Everything is coloured by the **bad mood ring**: a sulky violet at full clock rate, bruising through crimson to a furious near-black red as the clock drops, and the stone cracks. The right panel follows the bank (Bad Mood, Switches, Character, Setup)."},
            {"title": "short loops", "text": "The loop picture is drawn from level readings 30 times a second, so very short loops show as a flat band."},
            {"title": "the screen button", "text": "**Screen** is the last button above the display, in every bank. It switches between this picture and Push's normal view. Push still draws the encoder names and values on top of the picture, so turning an encoder works exactly as before."},
            {"title": "what it needs", "text": "Live 13 with Max 9.2 or later, and Push 3. Custom Push graphics are a Live 13 beta feature, so Ableton may still change how they work. The picture is drawn only while this device is the one showing on Push."},
            {"title": "not yet tried on push", "text": "Built and checked in the offline Push Screen Kit simulator on 23 Nov 2026 (the picture above is its render); not yet run in Live or on Push. The old version is kept beside the new one."},
        ]},
        {"label": "rebuilding", "type": "notes", "data": [
            "`python3 \"Bad Mood source/build_badmood_v11.py\"` builds v1.1 from `Bad Mood v1.0.amxd` with `Push Screen Kit/pushscreen_genfx.py`. The gen~ code only gains report outlets for the screen, so the sound is unchanged.",
        "`python3 build.py` in `Bad Mood Device/Bad Mood source/` "
        "regenerates the `.amxd` from `dsp.genexpr`; `python3 proto.py` "
        "runs the Python prototype checks."
        ]},
    ],
})

# --------------------------------------------------------------------------
# GEN LOSS
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "gen-loss",
    "name": "Gen Loss",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "Awaiting test · v1.1 Push screen",
    "facts": {"version": "1.1", "push screen": "Live 13 / Max 9.2"},
    "folder": "Generation Loss Device",
    "extra_images": [{"file": "gen-loss-push", "caption": "Push 3 screen, Live 13 (rendered offline; Push's own font differs slightly)"}],
    "tagline": "Tape degradation after the Chase Bliss Generation Loss MKII "
               "— wow, flutter, saturation, eleven tape models and a "
               "Failure knob.",
    "blurb":
        "A stereo audio effect that follows the pedal's signal flow: "
        "**Saturate → Model → Drops → Wow/Flutter → Dry blend**. The whole "
        "DSP is one gen~ codebox, so the device has no dependencies. Three "
        "Push 3 banks mirror the pedal's knobs, its toggles and dip "
        "switches, and its hidden options.",
    "quickstart": [
        "Drop `Gen Loss.amxd` on an audio track.",
        "Pick a **Model** (CPR-3300 G3 or Dictatron IN for the heaviest "
        "degradation).",
        "Raise **Wow** and **Flutter** to taste; add **Failure** for drops, "
        "snags and crackle.",
        "Set **Aux** to Stop and map **Aux On** to a pad for tape-stops.",
    ],
    "controls": [
        {"title": "Pedal", "rows": [
            ["Wow", "0 - 100%",
             "Slow random pitch drift. Sweet spot around 30–40%."],
            ["Flutter", "0 - 100%",
             "Fast random pitch and level modulation."],
            ["Saturate", "0 - 100%",
             "Tape saturation with a hysteresis \"memory\" term, so the "
             "shape depends on what came before."],
            ["Failure", "0 - 100%", "Drops, snags, crinkles and pops."],
            ["Model", "Off + 11",
             "Tape machine EQ profiles, VHS to reel-to-reel: CPR-3300 "
             "G1/G2/G3 (VHS, each generation worse), Portamax RT/HT "
             "(cassette), CAM-8, Dictatron EX/IN, Fishy 60, MS-Walker, "
             "AMU-2."],
            ["Volume", "0 - 2", "Wet level; 1 is unity, 2 is +6 dB."],
            ["Dry", "0 - 100%", "Clean blend; 50% is unity."],
            ["Noise", "off / on", "Hiss and mechanical noise."]]},
        {"title": "Aux & stereo", "rows": [
            ["Aux", "Stop / Filter / Fail",
             "What Aux On does: tape-stop to a halt, bypass the Model EQ, "
             "or max Failure."],
            ["Aux On", "off / on", "The footswitch."],
            ["Onset", "10 ms - 4 s", "Arrival time of the Aux effect."],
            ["Spread", "0 - 100%",
             "L/R wow offset; independent drops above 50%."],
            ["MISO", "off / on", "Mono in, stereo out."],
            ["Dry Type", "clean / tape",
             "With tape, the dry also passes Saturate, Model and Drops — "
             "just not Wow/Flutter."],
            ["Drop Byp / Snag Byp", "off / on",
             "Remove that component of Failure."]]},
        {"title": "Hidden", "rows": [
            ["Hiss", "0 - 100%", "Hiss level for the Noise toggle."],
            ["Hum", "0 - 100%", "Mechanical noise level."],
            ["Hum Type", "hum / VCR",
             "50 Hz buzz or 15.7 kHz whine + rumble."],
            ["Crinkle", "0 - 100%", "Audible crinkle/pop level."],
            ["Hum Byp", "off / on", "Remove mechanical noise."],
            ["In Gain", "0 - 100%", "Drive into the saturation."]]},
    ],
    "banks": [
        {"name": "Pedal", "encoders": ["Wow", "Flutter", "Saturate", "Failure", "Model", "Volume", "Dry", "Noise"], "buttons": ["Screen"]},
        {"name": "Aux & Stereo", "encoders": ["Aux", "Aux On", "Onset", "Spread", "MISO", "Dry Type", "Drop Byp", "Snag Byp"], "buttons": ["Screen"]},
        {"name": "Hidden", "encoders": ["Hiss", "Hum", "Hum Type", "Crinkle", "Hum Byp", "In Gain"], "buttons": ["Screen"], "note": "**Screen** is the last button above the display (slot 8) in every bank: it switches between the device's own picture and Push's normal view."},
    ],
    "gotchas": [
        "The wet path has a fixed 10 ms delay, so a high **Dry** setting "
        "combs against it — that is the chorus effect the manual describes, "
        "not a fault.",
        "**Aux On** is a parameter, not a momentary switch: map it to a pad "
        "for footswitch behaviour.",
    ],
    "sections": [
        {"label": "push 3 screen", "type": "notes", "data": [
            {"title": "what it shows", "text": "**A VHS monitor.** The output is drawn as a scan-line picture of the last ten seconds, newest on the right, and the gen~ code's real faults happen to it: Wow bends the top of the picture, Flutter jitters the lines, drops leave white streaks and dark gaps, snags tear a band sideways, crinkle pops are white flecks, and Noise adds snow plus a rolling hum bar (or the VCR head-switching tear with Hum Type VCR). A strip underneath marks every drop, snag and pop. Model sets the colour smear. Aux Stop slows the picture at the real tape speed, freezes it and shows the blue STOP screen; Aux Fail fills a TRACKING meter; the counter runs at tape speed. The right panel follows the bank: the machine with its EQ curve and a wow-and-flutter meter (Pedal), the footswitch, onset curve and the two tape heads (Aux & Stereo), the drive curve and noise floor (Hidden)."},
            {"title": "the screen button", "text": "**Screen** is the last button above the display, in every bank. It switches between this picture and Push's normal view. Push still draws the encoder names and values on top of the picture, so turning an encoder works exactly as before."},
            {"title": "what it needs", "text": "Live 13 with Max 9.2 or later, and Push 3. Custom Push graphics are a Live 13 beta feature, so Ableton may still change how they work. The picture is drawn only while this device is the one showing on Push."},
            {"title": "not yet tried on push", "text": "Built and checked in the offline Push Screen Kit simulator on 23 Nov 2026 (the picture above is its render); not yet run in Live or on Push. The old version is kept beside the new one."},
        ]},
        {"label": "rebuilding", "type": "notes", "data": [
            "`python3 \"Gen Loss source/build_genloss_v11.py\"` builds v1.1, starting from `Gen Loss v1.0.amxd` (the older `dsp.genexpr` in the source folder predates the working device's fix). The gen~ code only gains eight report outlets for the screen, so the sound is unchanged.",
        "`python3 build_amxd.py` in `Generation Loss Device/Gen Loss "
        "source/` regenerates the `.amxd` from `dsp.genexpr`; `proto.py` is "
        "the offline Python port of the DSP."
        ]},
    ],
})

ITEMS.append({
    "slug": "composite",
    "name": "Composite",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "Working",
    "folder": "Composite Device",
    "tagline": "Photoshop blend modes for two sample layers — Darken, "
               "Multiply, Difference and the rest, applied per frequency "
               "instead of per pixel.",
    "blurb":
        "Two sample players — **layer A on top, layer B beneath** — meet in "
        "an FFT where each frequency bin's energy is treated as a pixel's "
        "brightness, and all nine blend modes from the layers panel do what "
        "they do in Photoshop: Darken keeps only what both layers share, "
        "Multiply makes A mask B like a vocoder, Difference cancels the "
        "common material and leaves a ghost. Layers warp to Live's grid or "
        "free-run and drift; loudness self-calibrates to the material via an "
        "adaptive white point. Fully self-contained, performs from Push 3 in "
        "Session view.",
    "quickstart": [
        "Drop `Composite.amxd` on an audio track and drop a sample on each "
        "slot.",
        "Pick a **Mode** — start with Darken on two different loops, or "
        "Multiply with drums on A and a pad on B.",
        "**Opacity** is the layers-panel opacity: 100% = the blend, 0% = "
        "layer B alone.",
        "Turn **SYNC** off on one layer so the loops drift — the mask "
        "evolves instead of repeating.",
        "**Freeze** a sustained layer (FRZ) and play material through it: "
        "the held spectrum becomes a fixed stencil.",
    ],
    "controls": [
        {"title": "Blend", "rows": [
            ["Mode", "9 modes",
             "Normal, Darken (knockout), Multiply (cross-synthesis), "
             "Lighten (union), Screen, Overlay, Difference, Exclusion, "
             "Hard Mix."],
            ["Opacity", "0 - 100%",
             "Layers-panel opacity: blend down to layer B alone."],
            ["Phase", "A - B",
             "Whose phases the composite uses — same mask, different "
             "fabric."],
            ["Contrast", "0 - 100%",
             "S-curve on the brightnesses before the mode math; higher is "
             "more decisive, and drives how brutal Hard Mix is."],
            ["Resolution", "2048 - 32 bands",
             "Spectral pixelation: fine and vocal down to chunky "
             "vocoder-ish blocks."],
            ["Swap", "off / on",
             "Flips which layer is on top — Overlay and Normal change "
             "completely."],
            ["Dry", "0 - 100%", "Track input passthrough (default 0)."],
            ["Output", "-18 - +6 dB", "Device level."]]},
        {"title": "Per layer (A and B)", "rows": [
            ["Play", "off / on", "Layer gate. A stopped layer is "
             "*transparent* to the blend, not silent black."],
            ["Sync", "off / on",
             "On: loop locks to whole bars of the transport, pitch-neutral, "
             "Speed snaps to 0.25/0.5/1/2/4. Off: free-runs and drifts."],
            ["Reverse", "off / on", "Read direction."],
            ["Freeze", "off / on",
             "Holds the playback position as a static texture; unfreeze in "
             "Sync snaps back onto the grid."],
            ["Gain", "0 - 100%", "Layer level into the blend."],
            ["Pitch", "-12 - +12 st", "Independent of speed."],
            ["Speed", "0.25 - 4x", "Independent of pitch."],
            ["Start / Length", "% of file", "Loop brackets."]]},
    ],
    "banks": [
        {"name": "Blend",
         "encoders": ["Mode", "Opacity", "Phase", "Contrast", "Resolution",
                      "Dry", "Output", None],
         "buttons": ["Play A", "Play B", "Freeze A", "Freeze B", "Swap",
                     "Sync A", "Sync B"]},
        {"name": "Layer A",
         "encoders": ["Gain A", "Pitch A", "Speed A", "Start A", "Length A",
                      "Opacity", "Mode", None],
         "buttons": ["Play A", "Sync A", "Reverse A", "Freeze A"]},
        {"name": "Layer B",
         "encoders": ["Gain B", "Pitch B", "Speed B", "Start B", "Length B",
                      "Opacity", "Mode", None],
         "buttons": ["Play B", "Sync B", "Reverse B", "Freeze B"]},
    ],
    "workflow": [
        {"title": "the frozen stencil",
         "text": "Freeze a pad mid-chord, switch to Darken, and run a busy "
                 "loop on the other layer — only the frequencies of the "
                 "held chord pass through. Multiply does the same but "
                 "shaped by the moving layer's dynamics."},
        {"title": "drifting knockouts",
         "text": "Two loops of different lengths with SYNC off phase "
                 "against each other, so Darken's overlap — and the mask — "
                 "never repeats. Resolution down and Contrast up makes the "
                 "movement bold."},
        {"title": "difference as a lens",
         "text": "Two takes or two mixes of the *same* material in "
                 "Difference: everything they share cancels and you hear "
                 "only what changed."},
    ],
    "gotchas": [
        "The spectral chain adds **85 ms of latency**. Synced layers "
        "pre-read by exactly that and land on the grid; knob changes and "
        "free-running layers arrive 85 ms late — normal for FFT devices.",
        "Bar maths assume **4/4**; odd meters lock to the beat count only.",
        "Multiply is the geometric mean sqrt(a·b), not the raw "
        "product — the true Photoshop product doubles the darkness in dB "
        "and buries the output. Raise **Contrast** for the darker "
        "character.",
        "Loop Length has a floor of about 50 ms.",
    ],
    "rebuild": [
        "`node build_composite.js` in `Composite Device/` regenerates the "
        "patcher and `.amxd` from scratch; `node tests/sim_composite.js` "
        "runs the 546-check suite (structural asserts plus a real-FFT port "
        "of the whole spectral chain). No external js — never needs "
        "freezing.",
    ],
})

ITEMS.append({
    "slug": "regatta",
    "name": "Regatta",
    "kind": "MIDI Effect",
    "author": "Claude",
    "status": "v1.2c",
    "facts": {"version": "1.2c", "push screen": "Live 13 / Max 9.2"},
    "folder": "Regatta Device",
    "extra_images": [{"file": "regatta-push", "caption": "Push 3 screen, Live 13 (rendered offline; Push's own font differs slightly)"}],
    "tagline": "A drum sequencer where the grid is a seed, not the score — "
               "a restless Copeland-style drummer performs your beat in an "
               "endless, never-repeating MIDI stream.",
    "blurb":
        "You program a small base beat; Regatta plays it the way a "
        "restless, easily-bored drummer would. A **gesture engine** — "
        "coherent musical units, never per-step dice — adds ghosts, drags, "
        "doublings, drops and hat flourishes, all role-aware and anchored "
        "to your seed; **fills** build into phrase ends and land on the "
        "one; the **pattern itself modulates** for a phrase or two (hats "
        "go offbeat or onto the ride, accents migrate, kicks push late) "
        "before coming home; lanes occasionally **slip off-grid and get "
        "pulled back in**; and a slow ~30-bar contour breathes the whole "
        "performance between near-straight and busy. Sits before a Drum "
        "Rack, generates for ever, and **PRINT** nets the last N bars — "
        "exactly as played — into a Session clip. Since v1.2 the seed can also come from a **MIDI clip** on the same track, so Regatta can be programmed and played entirely from Push 3, standalone included.",
    "quickstart": [
        "Drop `Regatta.amxd` on a MIDI track **before a Drum Rack**. Regatta only sends MIDI, so it needs an instrument after it to make any sound.",
        "**Seed** (Drummer bank, encoder 6) starts on **Clip**. Make a MIDI clip on the same track, step-sequence a beat in it on Push, and launch it.",
        "Regatta takes the pads your clip uses as its lanes, sets each lane's Note and guesses its Role, then plays the beat with the drummer's feel. Your clip's own notes are not doubled.",
        "Raise **Restless** and **Depth** until the drummer feels right. Add **Loose** for human timing.",
        "Rather draw on the face? Set **Seed** to Grid: click cells (off → ON → ACCENT), drag to paint, alt-click sets a lane's length (lanes loop at their own length, so polymetre is free). A starter kick/snare/hat beat ships in.",
        "Heard a keeper? **PRINT** drops the last N bars into this track's first empty Session slot, unquantised, as played.",
    ],
    "controls": [
        {"title": "Per lane (grid rows 1-8)", "rows": [
            ["Note", "0 - 127",
             "MIDI note the lane fires; defaults 36-43, the Drum Rack's "
             "bottom two rows. In Clip mode it is set for you from the pads "
             "the clip uses."],
            ["Role", "Kick / Snare / Hat / Ride / Tom / Perc",
             "What kind of drum this lane is. Steers every gesture, fill "
             "and modulation — set it honestly. In Clip mode it is guessed "
             "from the General MIDI drum map (36 kick, 38 snare, 42 hat ...) "
             "whenever a lane gets a new pad; change it if your kit differs."],
            ["Feel", "-100 - +100 ms",
             "Push/drag against the grid: negative plays ahead (eager "
             "hats), positive behind (lazy backbeat)."],
            ["Level", "0 - 1",
             "Velocity trim. 0 is silent (since v1.2c; earlier versions "
             "floored velocity at 1)."]]},
        {"title": "Seed", "rows": [["Seed", "Grid / Clip", "Where the beat comes from. **Clip** (the default): the MIDI clip *playing* on this track. Its pads become lanes 1-8, lowest note first; velocity 101 and up is an ACCENT; the clip's loop length sets every lane's length (up to 4 bars); muted notes are ignored. The face grid mirrors the clip and can't be clicked. Stop or delete the clip and Regatta goes quiet. **Grid**: the face grid, as in v1.1. Switching back to Grid keeps the clip's beat as a starting point."]]},
        {"title": "Gestures", "rows": [
            ["Restless", "0 - 1",
             "How often the drummer intervenes. 0 = plays the seed dead "
             "straight; past ~0.55 a second ornament stream opens; 1 is "
             "properly busy."],
            ["Depth", "0 - 1",
             "How far interventions go: ghosts and doublings at low "
             "settings, then drags and drops, then flourishes with 64th "
             "flavours. Also scales gesture velocities and fill length."],
            ["Phrase", "Off / 2 / 4 / 8 / 16 bars",
             "Where fills land. **Off = no fills at all**; phrase "
             "weighting and pattern modulation carry on regardless."],
            ["Loose", "0 - 1",
             "Timing master: human jitter on every hit (±6 ms at full, "
             "one sample per lane-step so a hand moves as a unit) and the "
             "licence for phase excursions. 0 = machine-tight."],
            ["Print Bars + PRINT", "1 - 32",
             "Captures the last N complete bars of the performance into "
             "a fresh Session clip on this track (new scene if the "
             "column's full). Refuses politely when stopped."]]},
    ],
    "banks": [
        {"name": "Lanes12", "encoders": ["Note 1", "Role 1", "Feel 1", "Level 1", "Note 2", "Role 2", "Feel 2", "Level 2"], "buttons": ["Screen"], "note": "lanes never straddle banks — two lanes per bank, in order, through Lanes34, Lanes56 and Lanes78"},
        {"name": "Drummer", "encoders": ["Restless", "Depth", "Phrase", "Loose", "Bars", "Seed"], "buttons": ["Print", "Screen"], "note": "Print is momentary — fires a print and resets itself **Screen** is the last button above the display (slot 8) in every bank: it switches between the device's own picture and Push's normal view."},
    ],
    "workflow": [
        {"title": "programming it on push 3", "text": "Put Regatta and a Drum Rack on a track, leave Seed on Clip, and step-sequence a simple beat into a clip with Push's sequencer. Launch it: Regatta plays it with the drummer on top. Edits to the clip are picked up as it plays, so you can build the beat while listening. Use the lane banks to adjust each Role, Feel and Level, and the Drummer bank for Restless, Depth, Phrase and Loose. This works the same standalone and on the Mac."},
        {"title": "the long take",
         "text": "Restless ~0.4, Depth ~0.5, Loose ~0.3, Phrase 4 bars — "
                 "then record 8+ minutes into Arrangement, or just play. "
                 "The contour gives near-straight stretches and busy "
                 "patches on its own; harvest the best bars with PRINT "
                 "afterwards."},
        {"title": "the drummer, not the machine",
         "text": "Keep the seed simple — kick, backbeat, 8th hats. The "
                 "interest comes from what Regatta does to it, and simple "
                 "seeds give the gestures the most room to read the beat."},
        {"title": "printing keepers",
         "text": "Leave it running while you work on other tracks. When "
                 "a fill or a modulated stretch grabs you, PRINT 8 bars, "
                 "mute the device and keep the clip — it is exactly what "
                 "you heard, off-grid timing included. Live's Capture "
                 "MIDI works too."},
    ],
    "gotchas": [
        "In Clip mode Regatta follows only the clip that is **playing**. If nothing sounds, check the clip is running; stopping or deleting it silences Regatta on purpose.",
        "Clip mode uses the clip's first eight pads (lowest first). A ninth pad passes through untouched, played straight by the Drum Rack.",
        "In Clip mode, notes on the lane pads are held back (Regatta plays them) and other notes pass through, but the clip's CC, pitch bend and pressure are dropped. Switch to Grid if you need those.",
        "Restless 0 really is off: no gestures, fills, modulations or "
        "excursions. If the device seems inert, look there first.",
        "PRINT needs the transport running and at least one complete "
        "bar played; it prints *complete* bars only.",
        "Mute the device (or the clip) after printing if both would "
        "play — otherwise everything doubles.",
        "The drop gate means a hat lane can go quiet during fills and "
        "thin-8s episodes by design — that's the drummer making room, "
        "not a bug.",
        "MIDI timing is vector-quantised like every M4L MIDI device "
        "(~1.5 ms at a 64-sample buffer).",
    ],
    "sections": [
        {"label": "push 3 screen", "type": "notes", "data": [
            {"title": "what it shows",
             "text": "A **scrolling score** of what the drummer actually played against your seed: seed hits, extra ghosts and flourishes, drops (crossed boxes), fills and pattern changes bracketed and named along the top, and lanes slipping off the grid. On the right, a small **sailing race** over the phrase: the boat reaches the flag where the fill lands, and the waves rise with Restless."},
            {"title": "the screen button",
             "text": "**Screen** is the last button above the display, in every bank. It switches between this picture and Push's normal view. Push still draws the encoder names and values on top of the picture, so turning an encoder works exactly as before."},
            {"title": "what it needs",
             "text": "Live 13 with Max 9.2 or later, and Push 3, tethered or standalone. Custom Push graphics are a Live 13 beta feature, so Ableton may still change how they work. The picture is drawn only while this device is the one showing on Push."},
            {"title": "confirmed on push",
             "text": "Simon has run Regatta's screen on Push 3 (23 Nov 2026)."},
        ]},
        {"label": "rebuilding", "type": "notes", "data": [
        "`python3 build_regatta_v12.py` builds the current version (v1.2c): the clip seed and the Push screen, frozen with five js files (grid, brain, clip reader `regatta_clipseed.js`, print, screen). `node test_clipseed_node.js` tests the clip reader against a stubbed Live API; `node tests/preview_screen.js` renders the screen offline. v1.0, v1.1 and v1.2 are kept beside it. The older build scripts beside it rebuild earlier versions and overwrite `Regatta.amxd`, so run this one last.",
        "`python3 build_regatta.py` in `Regatta Device/` regenerates the "
        "`.amxd` (with full wiring validation) — **frozen at build**, all "
        "three js files embedded and byte-verified, so there is no Max "
        "freeze step. Offline suites: `sim_engine.py`, `sim_sched.py` "
        "(clock + scheduler maths) and `test_grid_node.js`, "
        "`test_brain_node.js`, `test_print_node.js` (the REAL js under "
        "node, LiveAPI stubbed).",
        "All taste numbers — gesture rates, fill shapes, episode "
        "probabilities — live in `regatta_brain.js`.",
    ]}],
})

ITEMS.append({
    "slug": "remainder",
    "name": "Remainder",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "v1.2",
    "facts": {"version": "1.2", "push screen": "Live 13 / Max 9.2"},
    "folder": "Remainder Device",
    "extra_images": [{"file": "remainder-push", "caption": "Push 3 screen, Live 13 (rendered offline; Push's own font differs slightly)"}],
    "tagline": "Gives any sound a disintegrating tail: captures the moment "
               "before it dies, then plays it back stretched, grainy and "
               "rotting — by tape, by bits, by fragmentation, by spectral "
               "erosion, by rust — until nothing is left.",
    "blurb": "A rolling buffer records everything. When the input falls "
             "below **Thresh** (or you press **Fire**) the last **Cap** "
             "window before the crossing is latched, normalised, and played "
             "back as a granular tail for **Len**. A progress value runs "
             "0 → 1 over the tail and every destruction process reads it, so "
             "they all arrive at silence together. Five processes mix by "
             "amount — **Tape**, **Bits**, **Shatter**, **Erode**, **Rust** — "
             "and **Chaos** rerolls their balance on every trigger. The dry "
             "signal passes untouched (optionally ducked); the tail is added "
             "on top. Cut on retrigger; **Freeze** suspends a tail mid-rot.",
    "quickstart": [
        "Drop `Remainder.amxd` on a track with clear note endings — a "
        "plucked synth, piano, a vocal phrase.",
        "Play a note and let it stop. The light goes green while the note "
        "plays (armed), then red-orange as the tail runs and the bar fills.",
        "Set **Stretch** 0 for a looping tape-loop tail or 100 to smear the "
        "capture once across the whole tail; **Len** 8–10 s shows the rot "
        "best.",
        "Raise one ROT dial at a time to learn its flavour, then stack them. "
        "Add **Chaos** so no two tails come out alike.",
        "**Fire** grabs a capture on demand (any mode); **Freeze** holds the "
        "tail where it is — grains keep spawning, so it becomes a frozen "
        "texture.",
    ],
    "controls": [
        {"title": "Trigger",
         "rows": [
             ["Mode", "Auto / Manual",
              "Auto fires from the level; Manual only from Fire (Fire also "
              "works in Auto)."],
             ["Thresh", "-70 - 0 dB",
              "Level the input must fall below. Re-arms only once the input "
              "rises 6 dB above it, so decaying notes and tremolo don't "
              "re-fire."],
             ["Hold", "5 - 500 ms",
              "How long the level must stay below Thresh before firing. The "
              "capture ends at the crossing, not the fire, so Hold never "
              "eats the capture."],
             ["Fire", "button",
              "Momentary: capture and start a tail now. Cuts a running tail "
              "(7 ms fade)."],
         ]},
        {"title": "Capture + tail",
         "rows": [
             ["Sync", "ms / Beats",
              "Which pair of lengths is used: Cap ms + Len ms, or Cap Beats "
              "+ Len Beats (bar = 4 beats)."],
             ["Cap ms / Cap Beats", "10 ms - 8 s · 1/16 - 4 bars",
              "How much audio before the crossing is captured. It is "
              "peak-normalised to -3 dB (up to +40 dB makeup), so the quiet "
              "tail-end of a note comes back at full level."],
             ["Len ms / Len Beats", "100 ms - 60 s · 1/4 - 32 bars",
              "How long the tail runs. Everything reaches silence exactly "
              "here."],
             ["Curve", "0 - 100",
              "Collapse shape: 0 falls away fast, 50 is an S-curve, 100 "
              "holds then falls."],
         ]},
        {"title": "Read",
         "rows": [
             ["Stretch", "0 - 100",
              "0 loops the capture at pitch; 100 scans it exactly once over "
              "the tail. Pitch never changes with Stretch."],
             ["Grain", "5 - 500 ms",
              "Grain length (50 % overlap, ±half a grain of position "
              "jitter)."],
             ["Width", "0 - 100",
              "Random per-grain stereo spread."],
         ]},
        {"title": "Rot — each dial is an amount, scaled by progress so it "
                  "starts subtle and ends total",
         "rows": [
             ["Tape", "0 - 100",
              "Analogue: hiss swells, wow and flutter deepen, a low-pass "
              "closes 18 kHz → 250 Hz, saturation drives to 8×, dropouts "
              "appear and are printed back into the capture (each loop pass "
              "more gutted than the last), and from 35 % of the tail the "
              "speed droops towards a tape-stop (a full stop at 100)."],
             ["Bits", "0 - 100",
              "Digital: sample rate falls to 1/48 of the session rate, bit "
              "depth from 16 bits to about 1.5, random bit-flip spikes, and "
              "stutter loops that seize 5–40 ms and repeat it 2–8 times."],
             ["Shatter", "0 - 100",
              "Fragmentation: grains shrink to 2 % of Grain, gaps grow to "
              "~300 ms and go irregular, fragments come from anywhere in "
              "the capture at random level and up to half play backwards, "
              "until only sparse shards remain."],
             ["Erode", "0 - 100",
              "Spectral: each frequency bin has a fixed threshold; once the "
              "erosion passes it the bin is gone for good, so holes open "
              "and never heal; a flickering share drops per frame and "
              "survivors smear across frames — a thin whistle, then "
              "nothing. Adds 85 ms of latency to the tail only."],
             ["Rust", "0 - 100",
              "Resonance: four inharmonic bar-like resonators (base pitch "
              "random per trigger) ring the tail, Q rising 2 → 40 and "
              "tunings drifting up to ±30 %, while the plain tail recedes."],
             ["Chaos", "0 - 100",
              "Every trigger rolls new random numbers; Chaos sets how far "
              "they bend things: each Rot amount ±80 %, processes left at 0 "
              "can sneak in (up to 50 %, about half the time), Curve and "
              "Stretch ±40, Grain up to 4× either way. Dials stay live; 0 "
              "is exactly the dials."],
         ]},
        {"title": "Out",
         "rows": [
             ["Tail", "-60 - +12 dB", "Tail level."],
             ["Duck", "0 - 24 dB",
              "Dips the dry by up to this much while a tail plays."],
             ["Dry", "-60 - 0 dB",
              "Dry level outright. -60 dB is a true mute — tails only."],
             ["Freeze", "button",
              "Holds progress and the playhead; grains keep spawning at the "
              "frozen position."],
         ]},
    ],
    "banks": [
        {"name": "Trigger", "encoders": ["Mode", "Thresh", "Hold", "Sync", "Cap ms", "Cap Bt", "Len ms", "Len Bt"], "buttons": ["Fire", "Freeze", "Screen"]},
        {"name": "Tail", "encoders": ["Curve", "Stretch", "Grain", "Width", "Tail", "Duck", "Dry"], "buttons": ["Fire", "Freeze", "Screen"]},
        {"name": "Rot", "encoders": ["Tape", "Bits", "Shatter", "Erode", "Rust", "Chaos"], "buttons": ["Fire", "Freeze", "Screen"], "note": "Banks are baked into the device, so they are right on a fresh add, a set load and a reconnect alike. **Screen** is the last button above the display (slot 8) in every bank: it switches between the device's own picture and Push's normal view."},
    ],
    "workflow": [
        {"title": "Learn one process at a time",
         "text": "Tape 0 and everything else 0 is the plain granular tail — "
                 "you should clearly hear the note's pitch. Then one Rot "
                 "dial at 100, Len 8–10 s, Stretch 0, and listen to it fall "
                 "apart pass by pass."},
        {"title": "Chaos on a single process",
         "text": "Tape 40, Chaos 100, then play the same note five times: "
                 "every tail is different, and other processes creep in "
                 "uninvited. That is the 'interesting, random, unpredictable' "
                 "release the device was built for."},
        {"title": "Beats mode",
         "text": "Sync = Beats with Cap 1 bar and Len 8 bars turns the last "
                 "bar of a phrase into a tail that dies exactly on the "
                 "downbeat two phrases later."},
    ],
    "gotchas": [
        "Nothing happens until the input has risen 6 dB **above** Thresh "
        "and then fallen below it — the device arms on loud, fires on quiet. "
        "On sustained pads use Fire.",
        "The capture is normalised: a near-silent tail-end comes back at "
        "full level, noise floor and all. Lower Tail or raise Thresh if a "
        "quiet room is being amplified.",
        "Erode adds 85 ms of latency to the tail (not the dry). The tail is "
        "a free-running effect, so this is inaudible as latency, but a tail "
        "arrives fractionally later than it did before stage 4.",
        "Bars assume 4 beats. Capture is clamped to ~10.9 s at 48 kHz.",
        "Retrigger cuts: a new capture always replaces the running tail. "
        "There is no layering by design.",
    ],
    "sections": [
        {"label": "push 3 screen", "type": "notes", "data": [
            {"title": "what it shows",
             "text": "The capture drawn as a **strip of tape that visibly rots**: Tape, Bits, Shatter, Erode and Rust each leave their own mark, and printed dropouts stay in the strip on later passes. Under Freeze the playhead turns ice blue. On the left: the trigger meter and state (armed, ROTTING, how far through and how long is left). The right-hand panel follows the bank: the input scope with each Fire (Trigger), the collapse curve (Tail), or five small rot pictures with their amounts (Rot)."},
            {"title": "the screen button",
             "text": "**Screen** is the last button above the display, in every bank. It switches between this picture and Push's normal view. Push still draws the encoder names and values on top of the picture, so turning an encoder works exactly as before."},
            {"title": "what it needs",
             "text": "Live 13 with Max 9.2 or later, and Push 3, tethered or standalone. Custom Push graphics are a Live 13 beta feature, so Ableton may still change how they work. The picture is drawn only while this device is the one showing on Push."},
            {"title": "confirmed on push",
             "text": "Simon has run this screen on Push 3 (23 Nov 2026). The picture above is the offline render from the Push Screen Kit simulator."},
        ]},
        {"label": "rebuilding", "type": "notes", "data": [
        "`python3 build_remainder_v12.py` builds v1.2: v1.1's DSP unchanged plus a 320-slot display frame from gen~ and the screen js (`remainder_screen.js`), frozen at build. v1.1 is kept as `Remainder v1.1.amxd`. The older build scripts beside it rebuild earlier versions and overwrite `Remainder.amxd`, so run this one last.",
        "`python3 build_remainder.py` in the device folder regenerates "
        "`Remainder.amxd` (and `.maxpat` / `.genexpr` mirrors); "
        "`python3 sim_remainder.py` runs the 13-suite engine model.",
        "No external files, so no freeze step ever. gen~ Data ≈ 14.7 MB.",
        "Engine: capture ring → 64-samples/sample copy into a latched "
        "segment → 8-voice grain pool (Shatter) → normalise → Bits → Rust → "
        "Tape → collapse envelope → out 5/6 → patcher-level fft~/ifft~ WOLA "
        "chain (Erode, per-bin gen~) → summed with the dry.",
        "Lessons: `e` is Euler's constant in genexpr (silent no-op on "
        "assignment) — never use single-letter names; anything that "
        "captures 'just before it went quiet' must normalise the capture.",
    ]}],
})

ITEMS.append({
    "slug": "reverie",
    "name": "Reverie",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "v0.3 — Push screen",
    "facts": {"version": "0.3", "push screen": "Live 13 / Max 9.2"},
    "folder": "Reverie Device",
    "image_aliases": ["reverie-00"],
    "extra_images": [
        {"file": "reverie-push", "caption": "Push 3 screen, Live 13 (rendered offline; Push's own font differs slightly)"},
        {"file": "reverie-01", "caption": "Face — Grain tab, with the grain window shape"},
        {"file": "reverie-02", "caption": "Face — Play tab"},
        {"file": "reverie-03", "caption": "Face — Pitch tab"},
        {"file": "reverie-04", "caption": "Face — Filter tab, with the per-grain filter response"},
        {"file": "reverie-05", "caption": "Face — Image / Out tab, with the stereo field"},
        {"file": "reverie-06", "caption": "Face — Delay tab, with the tap ladder"},
        {"file": "reverie-07", "caption": "Face — Mod tab"},
        {"file": "reverie-08", "caption": "Face — Scope / Key tab: live LFOs, envelope, mini waveform, keyboard"},
    ],
    "tagline": "A Lucid-style granular playground: grains that stay in key "
               "(pitch tracking, scale retune, chords and arps, tuned "
               "filters, scale-locked grain delays) and in time (grid "
               "retriggers, synced rates, timeline-locked scrub and LFOs), "
               "with a wireframe face and a pop-out panel.",
    "blurb": "Built overnight from the Minimal Audio Lucid manual. A 43-second "
             "capture ring records everything; a playhead moves through it "
             "(**Stretch** — slowed, reversed or frozen from each Grid, "
             "Transient or Manual retrigger — or **Scrub**, placed by hand or "
             "by an LFO); a scheduler fires grains at a free, note-synced or "
             "scale-note rate. Every grain gets its own pitch (detected, "
             "retuned to the scale, transposed in degrees, chorded or "
             "arpeggiated), its own filter (SVF, tuned comb or reducer), its "
             "own pan position from a pattern, and up to eight delayed copies "
             "shifted by a pattern that stays in key. Two LFOs and an "
             "envelope follower reach sixteen engine targets. The **face** in "
             "Live's device row is a tabbed window onto one **panel** of "
             "controls; **VIEW** opens that panel as a floating window with "
             "the waveform, the grains, the scopes and the keyboard. Working "
             "title.",
    "quickstart": [
        "Drop `Reverie.amxd` on a monophonic source. At defaults it is the "
        "input with a granular shimmer, ~30 ms late; the panel header reads "
        "LIVE and the waveform's red playhead sits at the right edge.",
        "Press **VIEW** for the panel. The waveform strip shows the current "
        "Loop Length: red playhead, pale red spray range, and every grain as "
        "a bar at its read position — green forward, red reverse, cyan delay "
        "taps — fading with its window.",
        "Play tab: **Trigger** Manual and **Stretch** 100 freezes the last "
        "moment. Raise **Blur** to soften the ring; flick **Activate** off and "
        "on to grab a new moment; **Reverse** walks it backwards.",
        "Pitch tab: **Pitch Mode** Scale, choose **Root** and **Scale**, then "
        "turn **Pitch** — it counts in scale degrees, so +2 is a third and +4 "
        "a fifth, always in tune. Watch the Scope tab's keyboard: red dot = "
        "the note being heard, green dot = the note the grains land on. "
        "**Chord** = Chord stacks Int 1–3; Arp cycles them one grain at a "
        "time (use a Sync rate for tempo-locked arps).",
        "Delay tab: **Taps** 4, **Pattern** Ramp, **Shift** 7 in Scale mode, "
        "**Space** 60: an in-key shimmer delay; the tap ladder shows the "
        "pitch of each tap and the fading feedback repeats. Feedback repeats "
        "the last tap without re-pitching, as the Lucid manual describes.",
        "Play tab: **Play Mode** Scrub, **Loop Len** 1 bar, **Scrub Mode** "
        "1/16; Mod tab: LFO 1 → Scrub with Sync 1 bar and Shape S&H: the "
        "last bar resequences itself in time.",
    ],
    "controls": [
        {"title": "Face and panel",
         "intro": "One set of controls, two views. The face's tab row scrolls a "
                  "612 px window across the panel; VIEW opens the whole panel "
                  "as a floating window (it stays floating in full-screen "
                  "Live). Dials are real Live parameters repainted as "
                  "wireframe — automation, MIDI mapping, Push and undo are "
                  "untouched.",
         "rows": [
             ["Header", "",
              "Key (Root + Scale), IN = the note the tracker hears, GRAIN = "
              "the note the last grain was retuned and transposed to, state "
              "(LIVE / STRETCH xN / FROZEN), Loop Length and tempo, HOLD "
              "flag, in/out meters."],
             ["Waveform strip", "",
              "The current Loop Length, oldest on the left, live on the "
              "right, with a beat/bar grid. Red line = playhead; pale red band "
              "= Spray reach; bars = grains at their read positions (green "
              "forward, red reverse, cyan delay taps), height and opacity = "
              "the grain's window at that instant."],
             ["Mini displays", "",
              "Grain: the current window shape (Shape/Skew). Filter: the "
              "per-grain filter's response (SVF magnitude, comb peaks, "
              "reducer brick wall; the tuned note when F Scale is on). "
              "Image: the stereo field — every grain at its pan, the "
              "Pan/Spread band, Width. Delay: the tap ladder — each tap's "
              "pitch offset from the pattern, feedback repeats fading."],
             ["Scope / Key", "",
              "LFO 1 (green) and LFO 2 (cyan) live outputs with shape, rate "
              "and target; envelope follower bar; mini waveform; a two-octave "
              "keyboard with the scale's notes shaded, the root dotted, the "
              "tracked note (red) and the grain target note (green). The "
              "octave shifts to keep the tracked note in view."],
         ]},
        {"title": "Grain",
         "rows": [
             ["Rate Mode / Rate ms / Rate Div / Rate Note",
              "Free · Sync · Scale",
              "Free = ms between grains (audio rate below ~20 ms); Sync = a "
              "note division from Live's tempo (straight, triplet, dotted); "
              "Scale = the frequency of a scale note, degrees up from C1, so "
              "the engine is a tuned oscillator with the input as waveform."],
             ["Size / Link", "1–2000 ms · ms/Ratio",
              "Grain length. Link makes Size a ratio of the rate (120 = 1.2× "
              "overlap) so density holds while Rate moves."],
             ["Shape / Skew", "-100…100",
              "Window: sharp (−) to plateau (+); fast attack (−) to slow swell "
              "(+). The Grain tab draws the result."],
             ["Jitter", "0–100", "Random grain timing."],
         ]},
        {"title": "Playback",
         "rows": [
             ["Play Mode", "Stretch / Scrub",
              "Stretch moves the playhead at 1/Stretch speed from each "
              "retrigger; Scrub places it inside Loop Len."],
             ["Trigger / Retrig / Sens", "Grid · Transient · Manual",
              "What restarts a stretch: the beat grid (song position, or an "
              "internal clock when stopped), a detected transient, or the "
              "Activate edge (and Reverse) in Manual."],
             ["Stretch", "1–100", "1 = live, 100 = frozen."],
             ["Activate / Reverse / Rev Prob", "buttons · 0–100",
              "Activate off = live passthrough of the granulator; on-edge = "
              "new stretch. Reverse flips playhead and grains; Rev Prob "
              "reverses individual grains."],
             ["Scrub / Scrub Mode / Loop Len / Hold", "0–100 · Free…1 bar · 1 beat…8 bars",
              "Position (100 = newest), optional note quantise, the range, "
              "and a capture freeze so a fixed section can be scrubbed."],
             ["Spray / Blur / Level", "0–100 · 0–100 · −60…+6 dB",
              "Random start within ±half of Loop Len; small ±half-grain "
              "randomisation that de-rings freezes; grain level captured per "
              "grain."],
         ]},
        {"title": "Pitch",
         "rows": [
             ["Pitch / Pitch Mode", "−24…24 · Repitch / Free / Scale",
              "Repitch also scales playhead speed (tape); Free is pitch only; "
              "Scale tracks the input pitch (zero-crossing tracker, stored "
              "per block of the capture), retunes each grain to the nearest "
              "scale note and transposes in degrees. No pitch → degrees from "
              "the Root, as in Lucid."],
             ["Detune / Retune", "0–100 · Off / Smooth / Hard",
              "Random ±1 st per grain; correction strength in Scale mode."],
             ["Root / Scale", "C…B · 15 scales",
              "Shared by pitch, Rate Note, F Scale and Shift."],
             ["Chord / Voices / Int 1–3 / Arp Rand / Chord Spread",
              "Off · Arp · Chord",
              "Root + up to three intervals (degrees in Scale mode). Arp "
              "cycles one voice per grain; Chord stacks them (÷√voices). "
              "Spread alternates voices L/R."],
         ]},
        {"title": "Grain filter — one per grain, reset on every grain",
         "rows": [
             ["Filter", "Off · LP · HP · BP · Notch · Morph · Comb · Reducer",
              "ZDF SVF modes, Morph sweeps LP→BP→HP→Notch, Comb is a "
              "resonator at Cutoff (tuned with F Scale; Morph = damping), "
              "Reducer decimates at Cutoff (Morph = bits)."],
             ["Cutoff / F Scale", "20 Hz–20 kHz · button",
              "Base cutoff, optionally snapped to the scale."],
             ["Mod Depth / Mod Rate", "±100 · 0–16",
              "Cutoff sweep of ±3 octaves per grain, Rate cycles per grain; "
              "Rate 0 = a random offset per grain instead (the manual's "
              "Random button)."],
             ["Reso / Drive / Morph / F Mix", "0–100",
              "Resonance (comb feedback), per-grain soft clip, morph "
              "position, filtered/dry per grain."],
         ]},
        {"title": "Imager / Out",
         "rows": [
             ["Image", "Alternate · Pendulum · Helix · Bloom · Scatter · Drift",
              "Pan pattern for successive grains."],
             ["Spread / Pan / Smooth", "0–100 · ±100 · button",
              "Pattern width, centre (per grain), and glide to the next "
              "position over the grain's life."],
             ["Width / Dimension", "0–200 · 0–100",
              "Mid/side width of the wet signal; modulated short-delay stereo "
              "expander."],
             ["Dry/Wet / Gain / Limiter", "0–100 · ±dB · button",
              "Equal-power mix, output trim, fast peak limiter."],
         ]},
        {"title": "Grain delay — every tap is a grain",
         "rows": [
             ["Taps / Dly Sync / Dly ms / Dly Div", "0–8 · button · 1–2000 ms · 1/32…1 bar",
              "Delayed copies of every grain from the same source position, "
              "so Time can sweep without pitch artefacts. Taps 0 = off."],
             ["Pattern / Shift", "8 patterns · ±24",
              "How Shift spreads over the taps (Hold, Alternate, Ramp, Pulse, "
              "Triangle, Diverge, Random, Chaos); degrees in Scale mode."],
             ["Feedback / Dly LP / Dly HP", "0–100 · Hz",
              "The last tap feeds an audio delay line — repeats are not "
              "re-pitched — with both filters in the loop."],
             ["Space / Dly Mix / Stereo", "0–100 · 0–100 · Normal / Ping Pong / Swap",
              "Diffuse tank on the delay; grains vs delay; tap panning and "
              "cross-fed feedback, or L/R swap on odd taps."],
         ]},
        {"title": "Modulation",
         "rows": [
             ["LFO 1 / LFO 2", "Target · Rate · Sync · Shape · Depth",
              "Sixteen targets (Pitch, Cutoff, Scrub, Spray, Size, Rate, Pan, "
              "Stretch, Morph, Dly Time, Level, Reso, Detune, Spread, Shift). "
              "Sync locks the phase to the song position (8 bars…1/16); "
              "shapes Sine, Tri, Ramp, Square, S&H, Drift. Targets that need "
              "a section on (Cutoff/Reso/Morph need a Filter mode, Scrub "
              "needs Scrub mode, Dly Time/Shift need Taps) are silent "
              "otherwise; bipolar LFOs clamp at a dial's floor."],
             ["Env", "Target · Attack · Release · Depth",
              "Envelope follower of the input, 0 at −48 dB to 1 at 0 dB."],
         ]},
    ],
    "banks": [
        {"name": "Grain", "encoders": ["Rate Mode", "Rate ms", "Rate Div", "Rate Note", "Size", "Shape", "Skew", "Jitter"], "buttons": ["Link", "Screen"]},
        {"name": "Play 1", "encoders": ["Play", "Trigger", "Retrig", "Stretch", "Sens", "Rev Prob", "Spray", "Blur"], "buttons": ["Activate", "Reverse", "Hold", "Screen"]},
        {"name": "Play 2", "encoders": ["Scrub", "Scrub Q", "Loop Len", "Level"], "buttons": ["Activate", "Reverse", "Hold", "Screen"]},
        {"name": "Pitch", "encoders": ["Pitch", "Pitch Mode", "Detune", "Retune", "Root", "Scale", "Chord", "Voices"], "buttons": ["Screen"]},
        {"name": "Chord", "encoders": ["Int 1", "Int 2", "Int 3", "Arp Rand", "Ch Sprd"], "buttons": ["Screen"]},
        {"name": "Filter", "encoders": ["Filter", "Cutoff", "Mod Depth", "Mod Rate", "Reso", "Drive", "Morph", "F Mix"], "buttons": ["F Scale", "Screen"]},
        {"name": "Image+Out", "encoders": ["Image", "Spread", "Pan", "Width", "Dimension", "Dry/Wet", "Gain"], "buttons": ["Smooth", "Limiter", "Screen"]},
        {"name": "Delay 1", "encoders": ["Taps", "Dly ms", "Dly Div", "Pattern", "Shift", "Feedback", "Space", "Dly Mix"], "buttons": ["Dly Sync", "Screen"]},
        {"name": "Delay 2", "encoders": ["Dly LP", "Dly HP", "Stereo"], "buttons": ["Dly Sync", "Screen"]},
        {"name": "LFO 1", "encoders": ["L1 Target", "L1 Rate", "L1 Sync", "L1 Shape", "L1 Depth", "Env Target", "Env Att", "Env Rel"], "buttons": ["Screen"]},
        {"name": "LFO 2", "encoders": ["L2 Target", "L2 Rate", "L2 Sync", "L2 Shape", "L2 Depth", "Env Depth"], "buttons": ["Screen"], "note": "Static banks baked into the device (right on a fresh add); toggles are the top-row buttons from slot 2. **Screen** is the last button above the display (slot 8) in every bank: it switches between the device's own picture and Push's normal view."},
    ],
    "workflow": [
        {"title": "Freeze pad",
         "text": "Trigger Manual, Stretch 100, Size 300, Blur 60, Spray 20, "
                 "Chord = Chord with Voices 3. Each Activate off/on grabs a "
                 "new moment; Reverse in Manual also regrabs. Watch the "
                 "waveform: the playhead stops and the grains cluster on it."},
        {"title": "Tuned oscillator",
         "text": "Rate Mode Scale, Rate Note 14, Link on, Size 200, Pitch "
                 "Mode Scale. A single line in comes out as the scale note, "
                 "with the input's timbre."},
        {"title": "Rhythmic gate",
         "text": "Rate Mode Sync 1/16, Size ms 40, Shape −60, Trigger Grid, "
                 "Retrig 1 bar, Stretch 4: the bar plays back at quarter "
                 "speed as a 16th-note gate, restarting every bar."},
        {"title": "Grain delay only",
         "text": "Dly Mix 100 and Dry/Wet 50 turns the device into a "
                 "dedicated in-key grain delay, per the manual's tip."},
    ],
    "gotchas": [
        "Grains are read ~32 ms behind the live input, plus the grain length "
        "when a grain is longer than that (a forward grain can never read "
        "the future). Treat it like Lucid's own 28 ms.",
        "Pitch tracking is monophonic. Chords and noise report no pitch (no "
        "red dot on the keyboard), so Scale mode then transposes in degrees "
        "from the Root — musical, but no retune.",
        "A freeze is protected: if the capture ring is about to overwrite a "
        "frozen region (≈ 37 s of new input at 48 kHz), recording pauses "
        "until the playhead returns towards live.",
        "The voice pool is 40 grains; at audio-rate Rates with long Sizes "
        "(or many taps) extra spawns are dropped rather than stolen — turn "
        "Link on to keep density sane.",
        "The panel's header status line is a diagnostic: it reads 'engine "
        "running, display buffer not connected' or 'no signal from the "
        "engine' if the displays ever go blank — say which.",
        "Working title.",
    ],
    "sections": [
        {"label": "push 3 screen", "type": "notes", "data": [
            {"title": "what it shows",
             "text": "A violet **memory ribbon**: the captured sound drawn as a waveform with the playhead across it. Grains appear as glowing seeds at the point they read from: lilac plays forward, rose plays in reverse, cyan seeds are delay taps. The panel on the right changes with the bank you're on: in the picture, the Filter bank shows the filter curve with its cutoff."},
            {"title": "the screen button",
             "text": "**Screen** is the last button above the display, in every bank. It switches between this picture and Push's normal view. Push still draws the encoder names and values on top of the picture, so turning an encoder works exactly as before."},
            {"title": "what it needs",
             "text": "Live 13 with Max 9.2 or later, and Push 3, tethered or standalone. Custom Push graphics are a Live 13 beta feature, so Ableton may still change how they work. The picture is drawn only while this device is the one showing on Push."},
            {"title": "if push struggles",
             "text": "Reverie's picture is the busiest of the set. If Push feels sluggish, especially standalone, switch **Screen** off: the sound doesn't change."},
            {"title": "confirmed on push",
             "text": "Simon has run this screen on Push 3 (23 Nov 2026). The picture above is the offline render from the Push Screen Kit simulator."},
        ]},
        {"label": "rebuilding", "type": "notes", "data": [
        "`python3 build_reverie_v03.py` builds v0.3: the v0.2b device unchanged plus the Push screen (`reverie_screen.js` + the Push Screen Kit), frozen at build. v0.2b is kept as `Reverie v0.2b.amxd`. The older build scripts beside it rebuild earlier versions and overwrite `Reverie.amxd`, so run this one last.",
        "`python3 build_reverie.py` in the device folder regenerates "
        "`Reverie.amxd` (+ `.maxpat` / `.genexpr`, and the two JavaScript "
        "files from `js_templates.py`) with static genexpr checks and "
        "patcher/bank asserts; the device is frozen at build with the "
        "painter and canvas scripts embedded — no Max freeze step.",
        "`python3 sim_reverie.py` transpiles the real engine to Python and "
        "runs 13 suites / 151 checks; `node test_ui_node.js` runs the "
        "painter and canvases under mocks; `node render_mock.js` draws the "
        "panel to an SVG for a look before Live does.",
        "UI architecture: one embedded bpatcher panel holds every control; "
        "the face is a viewport (tab → bpatcher offset — the offset is the "
        "translation applied to the content, so tile (x, y) needs (−x, −y)); "
        "VIEW → `thispatcher front` with floating window flags. `live.dial` "
        "/ `live.toggle` keep native behaviour and are repainted with "
        "`jspainterfile` (JS Painter). gen~ streams a 1024-slot display "
        "frame through `poke~` into a `buffer~` whose name the head canvas "
        "coins at load; a 33 ms metro drives the v8ui canvases.",
        "Lessons: a genexpr→Python transpiler tests the shipped code; store "
        "positions as ring indices so float32 Data keeps them exact; a "
        "playhead clamp must sit deeper than the recording backstop; never "
        "read parameter metadata via getattr in a painter — inject a table "
        "keyed by scripting name at build time.",
    ]}],
})

ITEMS.append({
    "slug": "divisor",
    "name": "Divisor",
    "kind": "Audio Effect",
    "author": "Claude",
    "status": "v1.0",
    "folder": "Divisor Device",
    "tagline": "Remainder's rot as a free-running processor for ongoing "
               "audio: nothing dies — Rot sets how ruined the sound is, "
               "and Chaos rerolls the balance on the bar, the clock, or "
               "every hit.",
    "blurb": "The same five destruction processes as Remainder — **Tape**, "
             "**Bits**, **Shatter**, **Erode**, **Rust** — but working on "
             "the live signal instead of a dying tail. A master **Rot** "
             "scales them all; each has its own amount. **Chaos** rerolls "
             "the balance on a clock you choose (bars, seconds, transients, "
             "or the Roll button), **Glide** slides each new balance into "
             "place, **Drift** keeps everything slowly wandering. Latency-"
             "free until you use Erode. Two rows, one small box.",
    "quickstart": [
        "Drop `Divisor.amxd` on a track with something continuous. Tape "
        "starts at 30 so there is mild wear straight away; Rot 0 is clean.",
        "Raise one process at a time to learn it: Bits crunches and "
        "stutters, Rust rings it through drifting inharmonic resonators, "
        "Shatter breaks it into grains, Erode hollows the spectrum.",
        "Set Chaos ~80, Reroll = Bar, Glide ~300 ms on a playing loop and "
        "listen to it reorganise itself every bar. Reroll = Transient on "
        "drums rerolls on every hit.",
        "Mix 0 is bit-exact dry; Output trims the result.",
    ],
    "controls": [
        {"title": "Rot",
         "rows": [
             ["Rot", "0 - 100",
              "Master: scales every process. 100 = the dials as set, 0 = "
              "clean whatever else is up."],
             ["Tape", "0 - 100",
              "Hiss, wow and flutter, a low-pass closing from 18 kHz to "
              "250 Hz, saturation to 8×, random dropouts. No tape-stop and "
              "no printing — there is nothing to print into on live audio."],
             ["Bits", "0 - 100",
              "Sample rate down to 1/48 of the session rate by "
              "sample-and-hold, bit depth from 16 to about 1.5 bits, "
              "bit-flip spikes, stutter loops seizing 5–40 ms for 2–8 "
              "repeats."],
             ["Shatter", "0 - 100",
              "Grains read from a rolling buffer of the input. At 0 it is "
              "bypassed exactly; above ~5 % the granular layer takes over "
              "the wet path, sitting about 1.5 grains behind the dry. "
              "Density falls evenly across the dial (roughly 100/65/16/3 % "
              "at 25/50/75/100) as grains shrink, gaps widen, fragments "
              "come from up to a second back and some play backwards."],
             ["Erode", "0 - 100",
              "1024-point spectral chain: each bin has a fixed threshold, "
              "so holes open as the level rises and close as it falls; a "
              "flickering share drops per frame; survivors smear across "
              "frames. Squared dial curve with level make-up so it hollows "
              "out rather than just getting quieter. Switched out entirely "
              "while the dial is at 0."],
             ["Rust", "0 - 100",
              "Four inharmonic resonators (base pitch re-picked on every "
              "roll), Q rising 2 → 40, tunings random-walking up to ±30 %. "
              "The ringing layer is level-matched to the input so it never "
              "just gets quieter; the dry recedes underneath."],
             ["Grain", "5 ms - 2 s",
              "Shatter's base grain length. Long grains push the wet path "
              "further behind the dry (about 1.5 grains)."],
         ]},
        {"title": "Chaos",
         "rows": [
             ["Chaos", "0 - 100",
              "How far each roll bends the amounts: each process ±80 %, "
              "processes left at 0 can sneak in (up to 50 %, about half the "
              "time), Grain up to 4× either way. 0 = exactly the dials."],
             ["Reroll", "Bar / 2 / 4 / 8 Bars / Seconds / Transient / Manual",
              "The clock. Bar modes follow the host beat count and land on "
              "the barline (Live must be playing); Seconds runs free; "
              "Transient fires on an onset in the input with a 120 ms "
              "refractory; Manual waits for Roll."],
             ["Seconds", "0.1 - 30 s", "Interval for the Seconds clock."],
             ["Glide", "0 - 5 s",
              "Slides bent amounts into place after a roll instead of "
              "jumping."],
             ["Drift", "0 - 100",
              "Slow random wander on every amount (±50 at full) at any "
              "Chaos setting."],
             ["Roll", "button",
              "Rolls now, in every mode; flashes the light."],
         ]},
        {"title": "Out",
         "rows": [
             ["Mix", "0 - 100", "Dry/wet, equal power. 0 is bit-exact dry."],
             ["Output", "-24 - +12 dB", "Output trim."],
         ]},
    ],
    "banks": [
        {"name": "Rot",
         "encoders": ["Rot", "Tape", "Bits", "Shatter", "Erode", "Rust",
                      "Grain", None],
         "buttons": ["Roll"]},
        {"name": "Chaos",
         "encoders": ["Chaos", "Reroll", "Seconds", "Glide", "Drift", "Mix",
                      "Output", None],
         "buttons": ["Roll"]},
    ],
    "workflow": [
        {"title": "Bar-locked decay",
         "text": "Tape 30, Bits 20, Rust 20, Chaos 80, Reroll = Bar, Glide "
                 "300 ms: a loop that is never quite the same twice but "
                 "always changes on the one."},
        {"title": "Hit-driven",
         "text": "Reroll = Transient with Glide 0 on drums: every hit "
                 "lands in a fresh flavour of ruin. Raise Glide to make the "
                 "changes bloom after each hit instead."},
        {"title": "Rot as a performance knob",
         "text": "Set the process balance you like, then map Rot to a "
                 "macro or a Push encoder: one knob from clean to ruin."},
    ],
    "gotchas": [
        "Erode adds 43 ms of latency to the whole device while its dial is "
        "above 0 (the dry is delayed to match the FFT chain). Leaving it "
        "at 0 keeps the device latency-free; turning it up from 0 causes a "
        "one-off time jump.",
        "Shatter's wet path sits about 1.5 grains behind the dry — with "
        "Grain at 2 s that is ~3 s. Fine for textures, odd on rhythm.",
        "Bar clocks only roll while Live is playing; use Seconds or Roll "
        "when it isn't.",
        "Erode and Shatter never sneak in under Chaos while their dials "
        "are at 0 — those circuits are switched by the dial.",
    ],
    "rebuild": [
        "`python3 build_divisor.py` in the device folder regenerates "
        "`Divisor.amxd`; `python3 sim_divisor.py` runs the engine model "
        "(37 checks incl. the clock logic).",
        "Engine: one main gen~ (Shatter ring → Bits → Rust → Tape, Chaos "
        "clocks, Glide, Drift) → patcher-level 1024-point fft~/ifft~ "
        "WOLA chain (Erode) → mixer gen~ (dry delay when Erode is on, "
        "equal-power Mix, Output). No external files.",
        "Lessons: a unity-peak narrow resonator passes almost no "
        "broadband energy — level-match resonator layers; curves tuned "
        "for a dying tail collapse early on a free-running dial.",
    ],
})

# --------------------------------------------------------------------------
# TELEGRAPH
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "telegraph",
    "name": "Telegraph",
    "kind": "MIDI Effect",
    "author": "Claude",
    "status": "v0.3",
    "folder": "Telegraph Device",
    "tagline": "Morse-code MIDI sequencer — type words, and their dits and "
               "dahs become notes; slashes stack words as parallel voices.",
    "blurb": "Type a phrase and press Return: it is translated to Morse and "
             "every dit (1 unit) and dah (3 units) becomes a MIDI note, "
             "locked to Live's transport. `/` ends one voice and starts the "
             "next, so `dresden/mitosis/formert` is three lanes playing at "
             "once, each on its own random note drawn between **Low** and "
             "**High**. `*` is one unit of rest, and the **Rest** menu "
             "respaces every hit. The idea comes from Audio Spices' "
             "*Ginger* (an audio gate); this is a MIDI reworking, so the "
             "audio-only controls are gone and the pitch scheme is its own.",
    "quickstart": [
        "Drop `Telegraph.amxd` on a MIDI track in front of an instrument.",
        "Click the text field, type a word, press **Return**. Marks appear "
        "on the canvas, one lane per voice, with each lane's note name at "
        "the left.",
        "Start Live's transport — it only runs while Live is playing.",
        "Add voices with slashes: `STELLAR/**EARTH` plays both words from "
        "the start, EARTH two units late.",
        "Don't like the notes? **Reroll**. Want it as a clip? Select a "
        "Session slot and press **Write Clip**.",
    ],
    "controls": [
        {"title": "Message",
         "intro": "Up to 64 characters and 8 voices. Case doesn't matter.",
         "rows": [
             ["Text field", "A-Z 0-9 . ? = - + @ ! ' :",
              "The phrase. Press Return to compile it. Anything without a "
              "Morse code is skipped. Retyping a phrase resets its per-hit "
              "edits and loop region."],
             ["/", "",
              "Ends the text for this voice and moves to the next. Every "
              "voice starts at the beginning; they play in parallel. The "
              "pattern loops at the length of the longest voice and "
              "shorter voices rest until it comes round."],
             ["*", "",
              "One unit of rest (one 1/16 if Rate is 1/16). At the start "
              "of a section it delays that voice; it also works "
              "mid-section."],
         ]},
        {"title": "Pitch",
         "rows": [
             ["Low / High", "MIDI note",
              "The range the random notes are drawn from. Defaults C2 and "
              "C4."],
             ["Voices", "1 - 16",
              "How many different notes are drawn. Voice k plays note k; "
              "with more `/` sections than Voices the notes wrap round."],
             ["Reroll", "button",
              "New random notes, and new gaps when Rest is Random. The "
              "seed is saved with the Set, so a Set recalls the same "
              "pattern."],
         ]},
        {"title": "Time",
         "rows": [
             ["Rate", "1/4 / 1/8 / 1/16 / 1/32", "The length of one unit."],
             ["Feel", "Note / Trip / Dot",
              "Straight, triplet or dotted units."],
             ["Rest", "Morse / 0 - 16 / Random",
              "**Morse** = standard gaps: 1 unit inside a letter, 3 "
              "between letters, 7 between words. A number puts that many "
              "units between *every* hit, inside letters and between them "
              "alike — AM at 2 plays dit, 2 rests, dah, 2 rests, dah, 2 "
              "rests, dah. A space adds one more rest. **Random** gives "
              "each gap its own length from 0 to 16; the gaps are fixed "
              "per roll, not re-drawn on every pass."],
             ["Length", "5 - 100 %",
              "Note length as a fraction of the dit or dah."],
             ["Velocity", "1 - 127",
              "Base velocity; each hit's level scales it."],
             ["PLAY / PAUSED", "toggle",
              "Automatable. Pausing stops the notes; position comes from "
              "the song position, so resuming is already on the grid."],
         ]},
        {"title": "Canvas",
         "rows": [
             ["LOOP", "toggle",
              "On: drag across the canvas to set the region that repeats "
              "(all voices at once). Double-click = whole phrase."],
             ["MOTION", "toggle",
              "On: drag a mark up or down to set its level (relative drag, "
              "about two levels per pixel); shift-click mutes it. Muted "
              "marks draw as outlines."],
             ["CHARS", "toggle",
              "Shows each letter under its group of marks."],
             ["Write Clip", "button",
              "Writes the phrase — or the loop region when LOOP is on — "
              "into the highlighted Session slot, with levels and mutes. "
              "The status line reports the note count and length."],
         ]},
    ],
    "workflow": [
        {"title": "Hocketed words",
         "text": "Give each voice a word of a different length and set Rest "
                 "to Random: long, sparse, interlocking lines. Turn LOOP on "
                 "and drag out a bar or two that works, then Write Clip."},
        {"title": "Keep it in key",
         "text": "The random notes are chromatic. Put Live's Scale device "
                 "after Telegraph, or narrow Low/High and Reroll until it "
                 "lands."},
        {"title": "Drums",
         "text": "Set Low/High across a Drum Rack's pads and use one short "
                 "word per voice; Rest 0 - 2 gives tight patterns, Morse "
                 "gives the classic lopsided ones."},
    ],
    "gotchas": [
        "Nothing plays unless Live's transport is running.",
        "Press Return after typing — clicking away does not compile the "
        "phrase.",
        "Reroll changes the notes *and* the Random gaps together.",
        "Rest = Random with a long phrase gets very long (up to 16 units "
        "between every hit); use LOOP to pick out a usable stretch.",
        "`/` and `*` are control characters here, so the Morse slash is "
        "not available. Commas and semicolons can't be typed into a Max "
        "text field.",
        "After replacing the .amxd, delete the device from the track and "
        "drag it on again.",
    ],
    "rebuild": [
        "`python3 build_telegraph.py` in the device folder regenerates "
        "`Telegraph.maxpat` and a frozen `Telegraph.amxd` (the script is "
        "embedded at build time — no Max freeze step). `node "
        "test_telegraph_node.js` tests the compiler, voices, Rest modes, "
        "seeding and save/restore.",
        "`telegraph.js` is one v8ui: canvas plus pattern compiler, never "
        "in the timing path. It writes `unit -> pitch level length` "
        "triples into a coll; the clock is plain Max — plugsync~ beats → "
        "floor(beats × units per beat) → change → start + (g % length) → "
        "coll → zl iter 3 → makenote.",
        "State (text, seed, loop region, per-hit level and mute) is saved "
        "in the v8ui's blob parameter and restored into the text field.",
    ],
})


# --------------------------------------------------------------------------
# LENS  (appended to Guides/max-for-live/site_data.py by the Lens session,
#        21 Sep 2026; this file is the source copy kept with the device)
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "lens",
    "name": "Lens",
    "kind": "Instrument",
    "author": "Claude",
    "status": "v0.7.1 - working in Live",
    "folder": "Lens Device",
    "tagline": "Spectral-selection sampler after iZotope Iris — paint the "
               "part of a sample you want, in time and frequency, and play "
               "only that. Four layers.",
    "blurb": "Drop up to four samples. Each appears as a spectrogram in a "
             "pop-out editor, where you select regions of time *and* "
             "frequency; only what is selected is heard. The selection is "
             "rendered offline into a second buffer (an STFT with the "
             "unselected cells zeroed), so the 16-note engine just plays "
             "audio: no real-time FFT, edges as sharp as you like, cheap "
             "polyphony. One note plays every layer at once, so a sound can "
             "be the attack of one sample over the body of another. Two "
             "engines: **Classic** (pitch and speed tied, like any sampler) "
             "and **Stretch** (granular: the key sets pitch, SPEED sets "
             "time, 0 freezes). Borrowed from Dillon Bastan's *Iota II*: "
             "drawn playback paths, a band filter that follows the path's "
             "height, self-triggering Emit, and a drifting playhead.",
    "image_aliases": ["lens01"],
    "extra_images": [{"file": "lens02",
                      "caption": "The pop-out spectral editor (EDIT)"}],
    "quickstart": [
        "Put `Lens.amxd` on a MIDI track. Drop a WAV/AIFF on **DROP SAMPLE "
        "1**. Play: C3 is the original pitch.",
        "Press **EDIT** (or click the overview). Drag a box with **RECT** "
        "over something bright: it turns orange, the rest dims, and notes "
        "now play only that.",
        "Shift-drag adds, Alt-drag removes — for RECT, LASSO, TIME and FREQ "
        "alike. **WAND** with **HARM** on pulls one pitched note, with its "
        "harmonics, out of a texture.",
        "Drop another sample on slot 2, pick **L2** in the editor, select "
        "something from it, and balance the two in the layer table.",
        "Set **ENGINE** to Stretch to make every key the same length; "
        "**SPEED** 0 freezes, **SPRAY** brings the freeze alive.",
    ],
    "controls": [
        {"title": "Main",
         "rows": [
             ["Root", "C-2 - G8", "The key that plays original pitch (C3)."],
             ["Transpose / Fine", "±24 st / ±50 ct", "Tuning of the whole instrument."],
             ["Gain", "-36 - +12 dB", "Output level."],
             ["Vel Sens", "0 - 100 %", "How much velocity affects level."],
             ["Attack Decay Sustain Release", "", "Amplitude envelope, shared by a note's layers."],
             ["Mode", "One-shot / Loop / Ping-pong / Reverse",
              "What happens at the end of the selection (or of the path)."],
             ["Trim", "toggle",
              "On: each layer starts at its own first selected moment and "
              "ends at its last. Off: the whole sample length plays, silent "
              "where nothing is selected."],
         ]},
        {"title": "Layers",
         "intro": "Four slots, each a sample plus a selection. The table on "
                  "the device mixes them.",
         "rows": [
             ["ON", "toggle", "Layer sounds or not. Takes effect from the next note."],
             ["LEVEL / PAN", "-36 - +12 dB / ±50", "Mix. Pan is a balance control."],
             ["TUNE / FINE", "±24 st / ±50 ct", "Detune a layer against the others."],
         ]},
        {"title": "Engine",
         "rows": [
             ["ENGINE", "Classic / Stretch",
              "Classic: pitch and speed tied. Stretch: granular; the key "
              "sets pitch, SPEED sets time."],
             ["SPEED", "-400 - 400 %", "Stretch only. 0 = frozen, negative = backwards."],
             ["GRAIN", "10 - 500 ms", "Small = grainy, large = smooth but smeary; 60-120 is neutral."],
             ["SPRAY", "0 - 500 ms", "Random scatter of where each grain reads."],
             ["SCRUB / POSITION / GLIDE", "",
              "Scrub on: the playhead parks at Position (% of the "
              "selection), moving there at the Glide rate."],
             ["WANDER / FRICTION", "0 - 100 %",
              "Stretch only. A tethered random drift of the read point; "
              "Friction high = jittery, low = long lazy swings."],
         ]},
        {"title": "Filter and path",
         "rows": [
             ["FILTER", "toggle", "A band-pass per note per layer."],
             ["FREQ / WIDTH", "30 Hz - 18 kHz / 0.1 - 6 oct",
              "Centre and width. With a path, the path's height replaces FREQ."],
             ["PATH", "toggle",
              "Playheads follow the line drawn with the editor's PATH tool: "
              "left-right = where in the sample, up-down = filter centre."],
             ["PATH TIME", "20 ms - 60 s", "One trip along the path."],
         ]},
        {"title": "LFO",
         "intro": "One per note, restarting with the note.",
         "rows": [
             ["LFO TO", "Off / Pitch / Position / Filter / Level / Pan / Speed", "Target."],
             ["RATE / DEPTH / SHAPE", "", "Depth 100 = ±1 octave, ±half the selection, "
              "±4 octaves, full tremolo, hard left-right, 0-200 % speed."],
         ]},
        {"title": "Emit",
         "rows": [
             ["EMIT", "toggle", "Lens plays itself, no MIDI needed."],
             ["INTERVAL / VARY", "20 ms - 20 s / 0 - 100 %", "Time between notes and its scatter."],
             ["GATE / PITCH", "1 - 400 % / note", "Note length as % of the interval; the note played."],
         ]},
        {"title": "Editor",
         "rows": [
             ["L1 - L4", "tabs", "Which layer you see and edit. Greyed = empty slot."],
             ["RECT LASSO TIME FREQ", "tools", "Drag = only this, Shift = add, Alt = remove."],
             ["BRUSH ERASE", "SIZE -/+", "Paint and rub out."],
             ["WAND", "TOL -/+, HARM", "Select a streak and what joins it; HARM adds its harmonics."],
             ["ALL NONE INVERT", "", "Whole-layer actions."],
             ["EDGE", "hard / soft / softer", "Feathers the selection edges in the render."],
             ["UNDO REDO", "24 steps", "Selections only (not paths)."],
             ["ZOOM -/+ FIT", "", "Time zoom; drag the grey bar under the ruler to scroll."],
             ["PATH / NO PATH", "", "Draw a playback path (Shift-drag extends it); clear it."],
             ["LISTEN", "hold", "This layer alone, original pitch."],
         ]},
    ],
    "sections": [
        {"label": "how-to 1: first sound", "type": "steps", "data": [
            "Drop a sample on **DROP SAMPLE 1**. The status line under the "
            "overview reads *reading... analysing...* and then the length, "
            "sample rate and what is selected. Until you edit, everything "
            "is selected and Lens is an ordinary sampler.",
            "Play **C3**: original pitch. **Root** moves that reference key; "
            "**Transp** and **Fine** tune the whole instrument on top.",
            "**Mode**: *One-shot* plays to the end of the selection even if "
            "you let go late; *Loop* and *Ping-pong* repeat while the key is "
            "held; *Reverse* plays once backwards. Release always goes "
            "through the **Release** time.",
            "**Attack / Decay / Sustain / Release** shape every note. For "
            "one-shots of percussive material leave Sustain at 100 %; for "
            "pads in Loop mode, lengthen Attack and Release.",
            "**VelSens** 0 % = every note full level; 100 % = level follows "
            "velocity completely. **Gain** is the output trim — turn it "
            "down when several layers stack up.",
        ]},
        {"label": "how-to 2: selecting", "type": "steps", "data": [
            "Press **EDIT**. Time runs left to right, frequency bottom "
            "(30 Hz) to top on a log scale. Bright orange = selected = "
            "audible; dim blue-grey = removed. The read-out bottom right "
            "shows the time, frequency and note name under the mouse.",
            "Every shape tool obeys the same three gestures: **drag** = "
            "keep *only* this, **Shift-drag** = add this, **Alt-drag** = "
            "remove this. The commonest slip is forgetting Shift and "
            "losing the previous selection — **UNDO** brings it back.",
            "**RECT** a box; **LASSO** a freehand outline (it closes "
            "itself); **TIME** a full-height slice (pick a moment); "
            "**FREQ** a band across the whole sample (pick a register, e.g. "
            "everything under 200 Hz).",
            "**BRUSH** paints selection, **ERASE** rubs it out; **SIZE -/+** "
            "sets the width (shown under the tools).",
            "**WAND**: click a bright streak. It takes that streak and all "
            "that is joined to it and no more than **TOL** dB quieter than "
            "the spot you clicked. Too little selected: **TOL +**. It "
            "spreads into the neighbours: **TOL -**, or click a brighter "
            "part. **HARM** on: click the *lowest* streak of a pitched note "
            "and its harmonics are taken too.",
            "**ALL / NONE / INVERT** act on the whole layer. A quick way to "
            "remove something: select it, then INVERT.",
            "**EDGE** cycles hard / soft / softer. The picture does not "
            "change; the sound is re-rendered with feathered edges. Hard "
            "edges can ring or sound 'cut out'; soft is usually the more "
            "natural.",
            "**ZOOM +/-** zooms in time about the middle of the view; drag the grey bar "
            "under the ruler to scroll; **FIT** shows everything. Zoom in "
            "before fine brush work — the grid really is finer, not just "
            "bigger.",
            "Hold **LISTEN** to hear this layer's selection alone at "
            "original pitch without touching the keyboard. While a red bar "
            "shows bottom right, the change is still being rendered.",
            "On the device, **TRIM** on makes a note start at the first "
            "selected moment (no silence before it) and end at the last. "
            "Turn it off if the timing inside the original sample matters.",
        ]},
        {"label": "how-to 3: layers", "type": "steps", "data": [
            "Drop further samples on slots 2-4. In the editor the **L1-L4** "
            "tabs choose which layer you see and edit; a greyed tab is an "
            "empty slot. The overview on the device follows the tab.",
            "Each layer has its own selection, EDGE setting, zoom, undo "
            "history and path. Nothing you do on L2 touches L1.",
            "One key plays every layer whose **ON** is lit. **LEVEL** and "
            "**PAN** mix them; **TUNE** (semitones) and **FINE** (cents) "
            "detune one against the others — +12 or +7 for a built-in "
            "interval, a few cents of FINE for width.",
            "ON takes effect from the *next* note; LEVEL, PAN, TUNE and "
            "FINE act at once, on held notes too.",
            "With TRIM on, each layer starts at *its own* first selected "
            "moment, so an attack taken from one sample and a body taken "
            "from another line up. In Loop mode each layer loops its own "
            "selection, so different lengths drift against each other.",
            "A one-shot note lasts as long as its longest layer.",
        ]},
        {"label": "how-to 4: stretch, freeze, scrub", "type": "steps", "data": [
            "**ENGINE = Classic**: a normal sampler — higher keys are "
            "shorter. SPEED, GRAIN, SPRAY, SCRUB, POSITION, GLIDE, WANDER "
            "and FRICTION do nothing in Classic.",
            "**ENGINE = Stretch**: the key sets pitch only; **SPEED** sets "
            "how fast time passes. 100 % = original length on every key, "
            "50 % = twice as long, 200 % = half, negative = backwards, "
            "**0 % = frozen** on the spot.",
            "**GRAIN** is the size of the overlapping slices: 60-120 ms is "
            "neutral; below ~30 ms it turns grainy and pitched; above "
            "~250 ms it smears and echoes. Long grains suit slow pads, short "
            "ones suit rhythmic material.",
            "**SPRAY** scatters where each grain reads. 0 = faithful; "
            "20-60 ms removes the static buzz of a frozen or very slow "
            "sound; hundreds of ms = a cloud.",
            "**SCRUB** on: the playhead stops running and sits at "
            "**POSITION** (0-100 % of the selection), travelling there at "
            "the **GLIDE** time. Hold a note and move POSITION, automate "
            "it, or map it to a Push encoder. SCRUB overrides SPEED.",
            "Frozen (SPEED 0) and scrubbed notes never reach the end, so "
            "they last until you release the key — in every Mode.",
            "**WANDER** adds a slow random drift around the playhead "
            "(Stretch only); **FRICTION** high = small nervous movements, "
            "low = long lazy swings. Lovely on a frozen note.",
        ]},
        {"label": "how-to 5: paths and the filter", "type": "steps", "data": [
            "**FILTER** on puts a band-pass on every note of every layer. "
            "**FREQ** is its centre, **WIDTH** its size in octaves (0.3 = "
            "a narrow whistle, 2-3 = gentle focus, 6 = nearly open). It "
            "works in both engines.",
            "In the editor choose **PATH** and draw a line across the "
            "spectrogram (green, with a dot at its start). Shift-drag "
            "carries on from the end; **NO PATH** clears it. Under the "
            "tools it says *path drawn*. Each layer has its own path.",
            "On the device switch **PATH** on and use **ENGINE = Stretch**. "
            "Hold a note: the playhead travels along your line, once per "
            "**PATH TIME**. Left-right on the line = where in the sample; "
            "it may double back, stand still (a vertical stroke) or jump.",
            "With FILTER also on, the line's *height* becomes the filter "
            "centre and FREQ is ignored — so drawing upwards opens the "
            "sound towards the top. Without FILTER the height does nothing.",
            "**Mode** decides the end of the trip: One-shot = the note "
            "ends; Loop = start again; Ping-pong = back along the line; "
            "Reverse = travelled from its end to its start.",
            "**GLIDE** also smooths path movement: 0 ms follows the line "
            "exactly, a few hundred ms rounds off jumps.",
            "In **Classic** a path is a tape-scrub: pitch comes from how "
            "fast the line moves through the sample and the key is "
            "ignored. Useful as an effect, wrong if you wanted tuned notes.",
            "A layer with no path drawn ignores the PATH switch and plays "
            "normally.",
        ]},
        {"label": "how-to 6: lfo, emit", "type": "steps", "data": [
            "**LFO TO** picks one target; *Off* disables it. There is one "
            "LFO per note and it restarts with each note. **RATE** in Hz, "
            "**DEPTH** in %, **SHAPE** Sine / Triangle / Saw (falling) / "
            "Square / S&H (a new random value each cycle).",
            "Depth 100 % means: **Pitch** ±1 octave (2-5 % is vibrato); "
            "**Position** ±half the selection (Stretch only); **Filter** "
            "±4 octaves around the centre (FILTER must be on); **Level** "
            "full tremolo; **Pan** hard left-right; **Speed** 0-200 % of "
            "SPEED (Stretch only) and of the path's travel.",
            "**EMIT** on: Lens plays **PITCH** by itself every **INTERVAL** "
            "ms — no MIDI clip needed, and it runs whether or not Live is "
            "playing. **VARY** scatters the timing (0 = metronomic). "
            "**GATE** is how long each note is held, as % of the interval: "
            "under 100 = gaps, over 100 = overlaps (up to 16 notes).",
            "Emitted notes use all the normal settings (Mode, envelope, "
            "engine, path, LFO). Keys you play sound alongside them. "
            "Remember to switch EMIT off — it is saved with the Set.",
        ]},
        {"label": "what needs what", "type": "reference", "data": [
            {"title": "If a control seems to do nothing",
             "rows": [
                 ["SPEED GRAIN SPRAY", "need", "ENGINE = Stretch."],
                 ["POSITION GLIDE", "need", "ENGINE = Stretch and SCRUB on (GLIDE also smooths paths)."],
                 ["WANDER FRICTION", "need", "ENGINE = Stretch, WANDER above 0."],
                 ["FREQ WIDTH", "need", "FILTER on. FREQ is ignored while a path is active."],
                 ["PATH TIME", "needs", "PATH on, a path drawn on that layer, its sample loaded."],
                 ["Path height", "needs", "FILTER on."],
                 ["RATE DEPTH SHAPE", "need", "LFO TO not Off. Position/Speed targets need Stretch; Filter target needs FILTER on."],
                 ["INTERVAL VARY GATE PITCH", "need", "EMIT on."],
                 ["Layer LEVEL PAN TUNE FINE", "need", "a sample in that slot and its ON lit."],
                 ["TOL / HARM", "affect", "the WAND only. SIZE affects BRUSH and ERASE only."],
                 ["Release", "note", "is also what ends a frozen, scrubbed or looping note after key-up."],
             ]},
        ]},
    ],
    "banks": [
        {"name": "Lens", "encoders": ["Root", "Transpose", "Fine", "Gain", "Vel Sens", "Mode"],
         "buttons": ["Trim"]},
        {"name": "Envelope", "encoders": ["Attack", "Decay", "Sustain", "Release"],
         "buttons": ["Trim"]},
        {"name": "Stretch", "encoders": ["Engine", "Speed", "Grain", "Spray", "Position",
                                         "Glide", "Wander", "Friction"], "buttons": ["Scrub"]},
        {"name": "Filter+Path", "encoders": ["Filter Freq", "Filter Width", "Path Time"],
         "buttons": ["Filter", "Path"]},
        {"name": "LFO", "encoders": ["LFO Target", "LFO Rate", "LFO Depth", "LFO Shape"]},
        {"name": "Emit", "encoders": ["Emit Interval", "Emit Vary", "Emit Gate", "Emit Pitch"],
         "buttons": ["Emit"]},
        {"name": "Layer 1 - 4 (one bank each)",
         "encoders": ["Level", "Pan", "Tune", "Fine"], "buttons": ["On"],
         "note": "Selecting is a mouse job by nature; Push covers the playing controls."},
    ],
    "workflow": [
        {"title": "One note out of a chord",
         "text": "WAND with HARM on, click the lowest streak of the note you "
                 "want. Raise TOL until the whole note lights up, lower it if "
                 "neighbours join in. EDGE soft takes the 'cut-out' ring off."},
        {"title": "Hybrid sounds",
         "text": "Layer 1: TIME-select just the attack of a percussive "
                 "sample. Layer 2: FREQ-select the sustained body of "
                 "something pitched. Trim on, so both start together."},
        {"title": "Frozen pads",
         "text": "Stretch, SPEED 0, SPRAY 30-60 ms, WANDER 40 %. Or SCRUB on "
                 "and automate POSITION."},
        {"title": "Iota-style gestures",
         "text": "Stretch, FILTER on, draw a PATH that wanders up and down "
                 "through the bright parts, Mode = Ping-pong, PATH TIME a "
                 "bar or two. EMIT on with some VARY makes it play itself."},
    ],
    "gotchas": [
        "Only the first 60 s of each sample is used.",
        "In the Classic engine a PATH is a tape-scrub: the key no longer "
        "sets the pitch. Use Stretch for pitched paths.",
        "WANDER and LFO -> Position only act in the Stretch engine.",
        "Frozen (SPEED 0), scrubbed and path-less looping notes last until "
        "the key is released; a one-shot note lasts as long as its longest "
        "layer.",
        "Layer ON applies from the next note, not to notes already held.",
        "Paths are not in the undo history.",
        "Stretch is granular, not a phase vocoder: it sounds like a good "
        "granular stretch, not a transparent studio one.",
        "After replacing the .amxd, delete the device from the track and "
        "drag it on again.",
    ],
    "rebuild": [
        "`python3 build_lens.py` in the device folder regenerates the "
        "engine (`make_engine.py` unrolls the per-layer gen~ code from one "
        "template — edit that, never `lens_engine.genexpr`), then "
        "`Lens.maxpat` and a frozen `Lens.amxd` with `lens_ui.js` embedded.",
        "`python3 sim_lens.py` transpiles the shipped genexpr to Python "
        "(88 checks); `node test_lens_node.js` runs the shipped editor "
        "script under a mocked Max (8734 checks).",
        "Architecture: live.drop -> two buffers per layer (pristine + "
        "rendered); the editor v8ui renders selections offline in ~18 ms "
        "Task slices; notes reach gen~ through a ring in a buffer written "
        "by peek~ (nothing lost inside a signal vector); paths travel in "
        "`buffer~ ---lnpath`; the face overview is a second v8ui fed a "
        "thumbnail through a buffer. Lessons: never `bang` a live.text "
        "(it toggles — use `outputvalue`); keep gen~ literals small.",
    ],
})


# --------------------------------------------------------------------------
# TRACKING LINES
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "tracking-lines",
    "name": "Tracking Lines",
    "kind": "Audio Effect",
    "author": "ChatGPT",
    "status": "v1.0",
    "folder": "TrackingLines",
    "tagline": "Worn tape transport, VHS head switching and CRT whine, "
               "finished through a library of 288 lo-fi impulse responses.",
    "blurb":
        "A stereo lo-fi colour box modelled on the signal flow of a "
        "commercial VHS-style plug-in, without its code, artwork or presets. "
        "Nine processing blocks (wow and flutter, tape drive, compander "
        "breathing, bandwidth loss, hiss, dropouts, head switching, CRT "
        "flyback and stereo width) feed a full-length stereo convolution "
        "stage that can put the result inside a radio, telephone, speaker, "
        "toy or resonator. Every block has its own orange on/off square, so "
        "you can hear what each one is adding without moving the dial. Use "
        "it gently for movement and softened top end, or push the upper "
        "ranges for unstable tracking and damaged-transmission effects.",
    "facts": {"needs": "HISSTools (HIRT)"},
    "quickstart": [
        "Drag `Tracking Lines.amxd` onto an audio track.",
        "Start playback and leave **Mix** at 100 % while learning the "
        "controls.",
        "Choose an **IR Folder**, then an **Impulse Response** from the "
        "second menu.",
        "Set **Wobble**, **Saturate**, **Breathe** and **Tone** first, then "
        "add **Noise**, **Dropout**, **Headswitch** and **Flyback** to taste.",
        "Blend with **Mix**, then level-match with **Output**.",
    ],
    "controls": [
        {"title": "Tape",
         "rows": [
             ["Wobble", "0 - 100 %",
              "Randomly clocked wow and flutter. Low values drift gently; the "
              "upper half is deliberately unstable, into bad-tracking and "
              "sound-design territory."],
             ["Saturate", "0 - 24 dB",
              "Pre-emphasised tape-style drive. Adds density and edge ahead "
              "of the later colour stages."],
             ["Breathe", "0 - 100 %",
              "Transient-sensitive compander mismatch: levels pump and move "
              "the way a noise-reduced tape does."],
             ["Tone", "0 - 100 %",
              "Linked bandwidth loss and low-frequency head bump, from wide "
              "hi-fi to severely limited linear-track colour."],
             ["Noise", "0 - 100 %",
              "Programme-gated hiss. The menu beside it picks **A - bright** "
              "or **B - dark**."],
             ["Dropout", "0 - 100 %",
              "Irregular, clustered level losses rather than evenly clocked "
              "gaps. High values give frequent, deep interruptions."],
             ["Width", "0 - 100 %",
              "Stereo crosstalk. 100 % keeps full width; 0 % collapses the "
              "processed signal to mono."],
         ]},
        {"title": "Video",
         "intro": "Headswitch and Flyback each have their own **Rate** menu. "
                  "NTSC: 59.94 Hz field rate, 15.734 kHz line, 60 Hz hum. "
                  "PAL: 50 Hz field rate, 15.625 kHz line, 50 Hz hum.",
         "rows": [
             ["Headswitch", "0 - 100 %",
              "Alternates between a brighter and a duller virtual head at "
              "the field rate, with a short switching burst at each change."],
             ["Rate (Headswitch)", "NTSC / PAL", "Field rate for Headswitch."],
             ["Flyback", "0 - 100 %",
              "Programme-gated CRT line-transformer whine, audible lower "
              "subharmonics and mains hum."],
             ["Rate (Flyback)", "NTSC / PAL",
              "Line and hum frequencies for Flyback."],
         ]},
        {"title": "Impulse response",
         "rows": [
             ["IR Folder", "21 folders",
              "The source collection: stereo systems, radios, telephones, "
              "megaphones, two-way radios, televisions, vehicles, boombox, "
              "record player, resonators, toys and more, plus "
              "Noisecollector IRs."],
             ["Impulse Response", "288 files",
              "Lists only the files in the chosen folder (up to 41, in "
              "Noisecollector) and loads one as a full-length stereo "
              "filter. Its orange square bypasses the convolution."],
         ]},
        {"title": "Output",
         "rows": [
             ["Mix", "0 - 100 %",
              "Blends the whole processed chain with the dry input. Its "
              "orange square bypasses the wet signal."],
             ["Output", "-24 to +12 dB",
              "Final trim after the blend."],
         ]},
    ],
    "banks": [
        {"name": "Tape",
         "encoders": ["Wobble", "Saturate", "Breathe", "Tone", "Noise",
                      "Noise Type", "Dropout", "Width"]},
        {"name": "Video / IR",
         "encoders": ["Headswitch", "Head Rate", "Flyback", "Flyback Rate",
                      "IR Folder", "IR", "Mix", "Output"],
         "note": "Slot 6 follows **IR Folder**: changing the folder swaps in "
                 "that folder's complete list, named by file, so every "
                 "response is reachable from Push, including all 41 "
                 "Noisecollector IRs."},
        {"name": "Tape switches",
         "encoders": ["Wobble On", "Saturate On", "Breathe On", "Tone On",
                      "Noise On", "Dropout On", "Width On", "Mix On"]},
        {"name": "Video switches",
         "encoders": ["Headswitch On", "Flyback On", "IR On"]},
    ],
    "workflow": [
        {"title": "Gentle worn tape",
         "text": "Wobble 8-15, Saturate 3-6 dB, Breathe 8-18, Tone 10-25, "
                 "Noise 2-8, Dropout 0-4, Mix 50-80 %."},
        {"title": "Damaged VHS",
         "text": "Wobble 35-65, Saturate 8-14 dB, Breathe 25-50, Tone 45-75, "
                 "Noise 15-35, Dropout 25-60, Headswitch 20-50, Mix 100 %."},
        {"title": "Narrow transmission",
         "text": "A Radios, Telephones or Two-Way Radios IR, Tone 50-85, "
                 "Width 0-40, Saturate 6-12 dB, then Noise to taste."},
        {"title": "CRT atmosphere",
         "text": "Keep the tape controls modest. Raise Flyback slowly, compare "
                 "NTSC and PAL, then add a little Headswitch and dark Noise."},
        {"title": "Gain",
         "text": "Each IR is compensated by its measured convolution energy "
                 "(not its peak), a 20 Hz high-pass clears subsonic build-up, "
                 "and a safety ceiling holds peaks at about -0.17 dBFS. "
                 "Saturate and Breathe change level as well as tone, so "
                 "judge them with their orange squares. For parallel colour, "
                 "lower Mix rather than pulling Output right down."},
    ],
    "gotchas": [
        "Needs the free **HISSTools Impulse Response Toolbox** installed: its "
        "`multiconvolve~` does the convolution. If Max reports it missing, "
        "install it and restart Max and Live.",
        "The IR paths point at the `IRs` folder inside `TrackingLines`. Keep "
        "the project folder where it is; if it moves, rebuild the device so "
        "the paths update. A copy in the User Library still reads the IRs "
        "from the project folder.",
        "If Push still shows an older layout after updating, delete the "
        "device from the track, drag v1.0 on again and reselect it on Push.",
        "Behind the Push IR slot sit 21 folder-specific list parameters "
        "(IR_01 to IR_21), so they also appear in Live's automation chooser.",
        "No factory presets. Save your own with Live's device presets.",
        "Flyback sits near or above the top of hearing (15.6-15.7 kHz) and "
        "some speakers won't reproduce it. Raise it carefully.",
        "Long resonator IRs cost noticeably more CPU than short speaker or "
        "telephone ones.",
        "The LoFi IR pack came with no licence file. Check its "
        "redistribution terms before sharing or selling the device with the "
        "IRs.",
    ],
    "rebuild": [
        "`source/Tracking Lines.maxpat` is the readable patch. "
        "`node scripts/build_device.mjs` rebuilds the `.amxd`; "
        "`scripts/analyze_ir_gains.py` regenerates the per-IR compensation "
        "table (`source/ir-gains.json`); `scripts/build_manual.py` builds "
        "the Word manual.",
        "Built with ChatGPT over ten revisions: v0.5 swapped ten "
        "algorithmic machine colours for the IR library, v0.6 split the IR "
        "picker into Folder and Impulse Response menus, v0.7 added the "
        "energy compensation and safety ceiling, v0.8 to v1.0 added the "
        "Push 3 banks. v1.0 saves the four banks in the device, which stops "
        "Live adding extra automatic ones. Older manuals are kept in "
        "`Manual/`.",
    ],
})


# --------------------------------------------------------------------------
# LUCKY DIP  (added 6 Oct 2026)
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "lucky-dip",
    "name": "Lucky Dip",
    "kind": "MIDI Effect",
    "author": "Claude",
    "status": "v0.1",
    "folder": "Lucky Dip Device",
    "facts": {"needs": "Live 12.4 or later"},
    "tagline": "Random kit maker: one press fills 16 Drum Rack pads with "
               "samples drawn from the whole sample library.",
    "blurb": "Press **DIP** and 16 pads of a Drum Rack get random samples "
             "from Remote Samples and Splice-1-Org (320,800 files at the "
             "first scan). **FILL PADS WITH** chooses how. `Simpler` fills "
             "the pads in place, one Simpler per pad. `Drum Sampler` writes "
             "a Drum Rack preset called `Lucky Dip Kit`, made from the "
             "`_Drum Sampler Drum Rack v2` template with 16 samples loaded, "
             "which you then load from the browser with a double-click. A "
             "length filter and a tickbox per top-level folder decide what "
             "is in play. MIDI passes straight through.",
    "quickstart": [
        "Drop Lucky Dip on a MIDI track (User Library > Presets > MIDI "
        "Effects > Max MIDI Effect, or search the browser for it). An "
        "empty track is fine.",
        "The first time it ever runs it scans the sample folders, about 40 "
        "seconds. After that the saved index loads in a fraction of a "
        "second. Wait for the status line to show the number of samples in "
        "play.",
        "Press **DIP**. In Simpler mode the track gets a Drum Rack with 16 "
        "pads from C1. Press again for a new kit.",
        "For Drum Samplers: set **FILL PADS WITH** to `Drum Sampler`, "
        "press **DIP**, then double-click `Lucky Dip Kit` in the browser "
        "with Lucky Dip's track selected.",
        "Narrow it down: untick folders, or alt-click one folder to draw "
        "from that folder alone.",
    ],
    "controls": [
        {"title": "Dip",
         "rows": [
             ["DIP", "button",
              "Picks 16 samples and fills the pads (Simpler) or writes the "
              "kit preset (Drum Sampler)."],
             ["FILL PADS WITH", "Simpler / Drum Sampler",
              "**Simpler**: the pads are filled on the track straight "
              "away. An empty track gets a new Drum Rack; an existing "
              "Drum Rack is reused. A pad that already holds a Simpler "
              "just gets a new sample, so the rest of its chain stays; "
              "any other instrument on the pad is swapped for a Simpler. "
              "**Drum Sampler**: writes `Lucky Dip Kit` to User Library > "
              "Presets > Instruments > Drum Rack. Double-click it, or "
              "select it and press Enter, to load it."],
             ["SIMPLER MODE", "DEFAULT / 1-SHOT",
              "Simpler mode only. DEFAULT leaves each Simpler as the "
              "default Simpler preset has it; 1-SHOT switches every "
              "loaded Simpler to 1-Shot playback."],
             ["FIRST PAD", "note, default C1",
              "The note of the first of the 16 pads. C1 is the bottom-left "
              "pad of a new Drum Rack. Applies to both modes."],
         ]},
        {"title": "Length",
         "rows": [
             ["LENGTH FILTER", "ON / OFF",
              "On: only samples whose length is between SHORTEST and "
              "LONGEST are in play. Lengths are read from the file "
              "headers during the scan, so the filter costs nothing at "
              "DIP time."],
             ["SHORTEST", "0 ms - 10 s", "Lower limit. Default 0."],
             ["LONGEST", "50 ms - 120 s", "Upper limit. Default 5 s."],
         ]},
        {"title": "Folders",
         "rows": [
             ["Folder panel", "tickboxes",
              "One box per top-level folder in Remote Samples, plus one "
              "for the whole of Splice-1-Org. The number is how many "
              "samples in that folder are in play with the current length "
              "filter. Click to tick or untick, drag to paint, alt-click "
              "to tick only that folder."],
             ["ALL / NONE", "buttons", "Tick or untick every folder."],
             ["CHANCES", "Every file equal / Every folder equal",
              "**Every file equal** draws from the whole pool, so the big "
              "folders dominate. **Every folder equal** picks a ticked "
              "folder first, then a file inside it, so small folders turn "
              "up as often as large ones."],
         ]},
        {"title": "Housekeeping",
         "rows": [
             ["RESCAN", "button",
              "Walks the sample folders again, about 12 seconds. Press it "
              "after adding samples; new files are not in play until "
              "then."],
             ["PROBE", "button",
              "Writes what Live reports about this track's Drum Rack to "
              "the log. For diagnosis only."],
             ["Status line", "",
              "The gold text under the folder panel: samples in play, "
              "scan progress, and the result of each DIP."],
         ]},
    ],
    "workflow": [
        {"title": "Drum Sampler kits, quickly",
         "text": "Leave the browser on a search for `Lucky Dip Kit`. Each "
                 "new kit is then DIP, double-click. Loading it replaces "
                 "the Drum Rack on the selected track."},
        {"title": "Keeping a kit",
         "text": "A kit that is on a track lives in the Set and is not "
                 "changed by later DIPs. To keep one as a preset, save the "
                 "rack from the track under another name, because `Lucky "
                 "Dip Kit` is overwritten every time."},
        {"title": "One-folder kits",
         "text": "Alt-click a folder (BBC Radiophonic Workshop, NASA "
                 "Sounds, Radio Recordings) and every pad comes from it. "
                 "Turn the length filter off for longer material."},
        {"title": "Changing the Drum Sampler defaults",
         "text": "The kit is a copy of `_Drum Sampler Drum Rack v2`, read "
                 "fresh on every DIP and never changed. Re-save that rack "
                 "under the same name with different Drum Sampler settings "
                 "or effects on the pads and the next kit follows. It has "
                 "64 pads from C1; Lucky Dip fills 16 from FIRST PAD and "
                 "leaves the rest empty."},
        {"title": "Adding a sample location",
         "text": "Add an entry to `roots` in `~/LuckyDip/settings.json` "
                 "and press RESCAN. `\"split\": true` gives every "
                 "top-level folder inside it a tickbox; `false` makes the "
                 "whole location one tickbox."},
    ],
    "gotchas": [
        "Needs Live 12.4 or later.",
        "Loading `Lucky Dip Kit` replaces the whole Drum Rack on the "
        "**selected** track, including anything you changed on it. Check "
        "the right track is selected before double-clicking.",
        "Each Drum Sampler DIP overwrites `Lucky Dip Kit`. Save a rack "
        "under another name to keep it as a preset.",
        "Drum Sampler mode needs `_Drum Sampler Drum Rack v2.adg` in User "
        "Library > Presets > Instruments > Drum Rack. Don't rename or move "
        "it.",
        "Samples are used where they sit on the Crucial X9, in both modes. "
        "Use Collect All and Save if a Set needs to travel.",
        "A Simpler-mode DIP is many undo steps, not one.",
        "Simpler mode on a rack loaded from a Drum Sampler kit is slow "
        "(15 seconds for the 16 pads), because every Drum Sampler has to "
        "be swapped out.",
        "If Hot-Swap is on when you press DIP in Drum Sampler mode, Lucky "
        "Dip switches it off.",
        "Folder ticks are saved globally, not with the Set. The other "
        "controls are saved with the Set.",
        "Not yet tried: Push, a FIRST PAD other than C1, `Every folder "
        "equal`, and running with the drive unplugged.",
    ],
    "rebuild": [
        "`python3 build_lucky_dip.py` in the device folder writes `Lucky "
        "Dip.maxpat` and a frozen `Lucky Dip.amxd` (scripts embedded at "
        "build time, no Max freeze step). Copy the `.amxd` over the one in "
        "User Library > Presets > MIDI Effects > Max MIDI Effect. `node "
        "test_node.js` and `node test_lom.js` are the offline tests.",
        "Three scripts: `luckydip_node.js` (node.script) scans, indexes, "
        "picks and writes the kit preset; `luckydip_lom.js` (js) fills "
        "Simpler pads through the Live API; `luckydip_ui.js` (v8ui) draws "
        "the folder panel.",
        "The index, settings and log are in `~/LuckyDip/`. The log lists "
        "every kit pad by pad with full paths.",
        "Live's API cannot load a sample into a Drum Sampler or load a "
        "preset, which is why that mode writes a preset file instead. The "
        "README in the device folder has the file-format notes.",
    ],
})


# --------------------------------------------------------------------------
# HARVEST  (added 13 Oct 2026)
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "harvest",
    "name": "Harvest",
    "kind": "MIDI Effect",
    "author": "Claude",
    "status": "v0.1 — awaiting test",
    "folder": "Harvest Device",
    "tagline": "Sample-driven MIDI sequencer: drop in a sample and its "
               "loudness, pitch and brightness, read step by step, become "
               "a MIDI loop.",
    "blurb": "Drop a WAV or AIFF in and Harvest slices it into **Bars** x "
             "**Note** steps, takes a reading at the start of each step, "
             "and turns those readings into a MIDI loop, sample-and-hold "
             "style. Each target (Pitch, Velocity, Length, Gate) picks its "
             "own source, so loudness can drive pitch and brightness can "
             "drive note length. The loop plays through whatever instrument "
             "follows on the track, in time with Live, and **Write clip** "
             "puts it in a Session clip.",
    "quickstart": [
        "Drop `Harvest.amxd` on a MIDI track in front of an instrument "
        "(User Library > Presets > MIDI Effects > Max MIDI Effect).",
        "Drop a sample on the drop zone. Harvest analyses it as soon as the "
        "buffer has loaded and the status line reports how many notes it "
        "made.",
        "Set **Bars** and **Note** for the grid, then turn **Play** on and "
        "start Live's transport.",
        "Change a target's **src** menu to remap it. Every change rebuilds "
        "the notes straight away.",
        "To keep the result: highlight a Session clip slot on a MIDI track "
        "and press **Write clip**.",
    ],
    "controls": [
        {
            "title": "Sample and grid",
            "rows": [
                ["Drop zone", "WAV / AIFF",
                 "The sample to harvest. Analysis runs automatically when it "
                 "has loaded."],
                ["Harvest", "button", "Runs the analysis again."],
                ["Bars", "1 / 2 / 4 / 8 / 16",
                 "Loop length. Steps = Bars x 4, 8, 16 or 32 per bar, "
                 "according to Note."],
                ["Note", "1/4 / 1/8 / 1/16 / 1/32",
                 "Step length. Default 1/16."],
                ["Window", "1 - 500 ms",
                 "How much of each step is analysed, from the step boundary. "
                 "Short = sample-and-hold; long = averaged. Default 20 ms. "
                 "Changing it re-analyses."],
            ],
        },
        {
            "title": "Targets",
            "intro": "Pitch, Velocity and Length % each have a **src** menu, "
                     "**min** and **max**, and **Invert**. Gate has a source "
                     "and Invert only.",
            "rows": [
                ["Pitch", "0 - 127, default 48 - 72",
                 "Note number, quantised to Root and Scale. Default source "
                 "Pitch."],
                ["Velocity", "1 - 127, default 40 - 127",
                 "Default source Loud."],
                ["Length %", "2 - 400, default 10 - 100",
                 "Note length as a percentage of one step; over 100 "
                 "overlaps the next step. Default source Loud."],
                ["Gate", "source + Gate thr",
                 "A step whose gate source is below **Gate thr** becomes a "
                 "rest. Default source Loud."],
                ["Invert", "toggle", "Flips that target's source."],
            ],
        },
        {
            "title": "Sources",
            "intro": "All sources are normalised 0 - 1 across the sequence, "
                     "so min and max always map the full range.",
            "rows": [
                ["Loud", "", "RMS level."],
                ["Pitch", "", "Autocorrelation pitch, on a log scale."],
                ["Bright", "", "Zero-crossing rate."],
                ["Trans", "",
                 "Attack: level just after the step boundary minus level "
                 "just before."],
                ["Noise", "", "1 minus pitch clarity."],
                ["Ramp", "", "Step position, rising through the loop."],
                ["Random", "", "A random value per step."],
            ],
        },
        {
            "title": "Pitch, playback and output",
            "rows": [
                ["Gate thr", "0 - 1", "Gate threshold. Default 0.1."],
                ["Root", "C - B", "Key for the Pitch quantiser."],
                ["Scale", "Major ... Chrom",
                 "Major, Minor, Dorian, Mixolydian, Pentatonic major and "
                 "minor, Blues, Harmonic minor, Whole tone, Chromatic."],
                ["Play", "toggle",
                 "Plays the loop through the next device on the track. It "
                 "only advances while Live's transport runs."],
                ["Write clip", "button",
                 "Writes the notes into the highlighted Session slot: makes "
                 "a clip if the slot is empty, otherwise replaces its "
                 "notes."],
            ],
        },
    ],
    "workflow": [
        {
            "title": "Drum loops into melodies",
            "text": "Harvest a drum loop with Pitch on **Loud** and Gate on "
                    "**Trans**: the hits become the rhythm and their "
                    "weight becomes the line. Narrow the Pitch min and max "
                    "to keep it in a usable register.",
        },
        {
            "title": "Speech and field recordings",
            "text": "Spoken word gives lopsided, human phrasing. Try Pitch "
                    "on **Pitch**, Length on **Noise** so the consonants "
                    "come out short, and a longer Window to smooth it.",
        },
    ],
    "gotchas": [
        "Built in a cloud session and not yet checked in Live, so treat it "
        "as untested.",
        "Write clip needs a Session slot highlighted on a MIDI track. It "
        "does not work in Arrangement view; the status line says so.",
        "If the Max window prints `harvest.js: can't find file`, the copy "
        "in `~/Documents/Max 9/Library/` is missing.",
        "If note lengths look wrong at tempos other than 120 bpm, the "
        "`plugsync~` tempo outlet may be wired to the wrong outlet (the "
        "patch assumes outlet 5).",
        "If Harvest or Write clip do nothing when pressed, the `live.text` "
        "buttons may not be sending 1; wiring them straight to `t b` fixes "
        "it.",
    ],
    "rebuild": [
        "`python3 build_patch.py` in the device folder regenerates "
        "`Harvest.amxd` and `Harvest.maxpat`. The engine is `harvest.js` "
        "(v8): analysis, mapping, scale quantiser, synced playback and "
        "Write to Clip.",
        "Version 2 ideas, not built: a Probability target, a chroma pitch "
        "source for chords, ratchets, micro-timing, and Save as .mid.",
    ],
})

# --------------------------------------------------------------------------
# PLATTER
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "platter",
    "name": "Platter",
    "kind": "Instrument",
    "author": "Claude",
    "status": "v1.0 — complete",
    "folder": "Platter Device",
    "tagline": "Push 3's pads as a turntable: scratch a sample round a ring of "
               "pads, with a cut fader, pitch, motor, vinyl surface noise and "
               "a cheat mode.",
    "blurb": "Drop a sample on Platter and it becomes a record on a motorised "
             "deck. Push 3's pads show the record as a 24-pad ring with a red "
             "dot going round at 33, 45 or 78 rpm. Drag a finger round the "
             "ring to scratch, forwards or backwards at any speed; press "
             "harder to drag the record or stop it; let go and the motor "
             "brings it back up to speed. The left column is a cut fader and "
             "the right column holds speed, Start/Stop and pitch. Surface "
             "noise lives on the record itself, so it slows, stops and "
             "scratches with it. **Cheat** mode swaps scratching for instant "
             "jumps back to where the dot crossed a pad.",
    "quickstart": [
        "On Push: Setup > Expression = **MPE**. Scale > **Sequential** "
        "(leftmost encoder) and **Chromatic** (leftmost lower button). Use "
        "Octave so the bottom-left pad plays **C1 (note 36)**.",
        "Put `Platter.amxd` on an empty MIDI track and drop a sample on "
        "**DROP SAMPLE**.",
        "Select the track so Push is in Note mode: the ring lights, with "
        "the red dot going round.",
        "Drag round the ring to scratch. Press harder to drag or stop the "
        "record; let go and it spins back up.",
        "Optional: drop a vinyl crackle recording on **DROP VINYL** for "
        "real surface noise.",
        "To keep what you play, record Platter's output onto another audio "
        "track.",
    ],
    "controls": [
        {
            "title": "On the pads",
            "intro": "See the pad map below. The device only lights the "
                     "pads while its track is selected and Push is in Note "
                     "mode.",
            "rows": [
                ["Ring", "24 pads, middle 6 columns",
                 "The record. Drag round it to scratch; one lap = one turn "
                 "of the record at Sensitivity 1. Finger position within "
                 "each pad is tracked, so movement is smooth."],
                ["Pressure on the ring", "light - firm",
                 "A still finger drags the record: a light touch slows it a "
                 "little, firm pressure (Stop Press) stops it, with a short "
                 "wind-down. A moving finger always grips."],
                ["Left column", "cut fader",
                 "Bottom pad = closed, top pad = open; slide within a pad "
                 "to fine-tune. The lit bar shows the level."],
                ["Right column, top three", "33 / 45 / 78",
                 "Record speed. The selected speed is lit white."],
                ["Right column, 4th pad", "Start / Stop",
                 "Motor on or off. Green running, red stopped."],
                ["Right column, bottom four", "pitch fader",
                 "Top = faster, bottom = slower, within Pitch Range. Small "
                 "catch at zero; both middle pads lit = zero. Holds where "
                 "you leave it."],
            ],
        },
        {
            "title": "Deck",
            "rows": [
                ["DROP SAMPLE", "WAV / AIFF",
                 "The record. Plays at its own pitch at full speed and wraps "
                 "round at either end."],
                ["Speed", "33 / 45 / 78",
                 "How much audio passes per turn (1.8 s / 1.33 s / 0.77 s) "
                 "and how fast the dot goes round. Pitch is unaffected."],
                ["Motor", "Stop / Start", "Stop lets the record coast down."],
                ["Spin Up", "10 - 5000 ms, default 400",
                 "Time from standstill to full speed."],
                ["Spin Down", "50 - 15000 ms, default 1800",
                 "Time to coast to a stop with the motor off."],
                ["Stop Press", "10 - 100 %, default 80",
                 "Pressure needed to stop the record dead."],
                ["Sensitivity", "0.25 - 4, default 2",
                 "How far the record moves per finger movement. 1 = a real "
                 "deck."],
                ["Pitch", "-50 - +50 %", "Motor speed, like a pitch slider."],
                ["Pitch Range", "8 / 16 / 50", "Span of the pitch pads, +/- %."],
                ["Volume", "-70 - +12 dB", "Output level."],
            ],
        },
        {
            "title": "Fader",
            "rows": [
                ["Fader Rest", "Open / Closed / Hold",
                 "Where the fader goes when you let go. Open: tap low to "
                 "cut. Closed: tap up to open, for chirps and "
                 "transformers. Hold: stays put."],
                ["Cut Curve", "0 - 98 %, default 85",
                 "How early the sound is fully in. 85 = a sharp scratch-"
                 "mixer cut-in; lower it for a gradual fade."],
            ],
        },
        {
            "title": "Vinyl and cheat",
            "intro": "All surface noise is addressed by the record's own "
                     "position, so it slows, stops, rewinds and scratches "
                     "with it.",
            "rows": [
                ["Crackle", "0 - 100 %, default 30",
                 "Generated ticks and pops."],
                ["Hiss", "0 - 100 %, default 15", "Generated surface hiss."],
                ["Rumble", "0 - 100 %, default 30",
                 "Motor rumble, 33 Hz hum plus low noise; fades with "
                 "Start/Stop. Needs headphones or monitors to hear."],
                ["DROP VINYL", "any length",
                 "Your own crackle recording. Locked to the record and "
                 "looped at its own length."],
                ["Surface", "0 - 100 %, default 50",
                 "Level of the DROP VINYL recording. Set Crackle and Hiss "
                 "to 0 to hear only your recording."],
                ["Cheat", "Off / On",
                 "Scratching is switched off and the ring turns lime green. "
                 "Tap a ring pad and playback restarts instantly from where "
                 "the audio was when the dot last crossed that pad (always "
                 "within the last turn), with no rewind sound."],
            ],
        },
    ],
    "banks": [
        {"name": "Platter",
         "encoders": ["Speed", "Sensitivity", "Stop Press", "Spin Up",
                      "Spin Down", "Pitch", "Pitch Range", "Volume"],
         "buttons": ["Motor", "Cheat"]},
        {"name": "Fader + Vinyl",
         "encoders": ["Fader Rest", "Cut Curve", "Crackle", "Hiss",
                      "Rumble", "Surface", None, None],
         "buttons": ["Cheat"]},
    ],
    "workflow": [
        {"title": "Start with Sensitivity 2",
         "text": "A real deck (1) asks for long drags; 2 makes scratches "
                 "and rewinds easy while keeping fine control."},
        {"title": "Cuts and chirps",
         "text": "Set Fader Rest to **Closed** and tap the upper fader pads "
                 "in time with a scratch for chirps; leave it **Open** and "
                 "tap the bottom pad for transformer-style cuts."},
        {"title": "Cheat mode as a sampler",
         "text": "With Cheat on, tapping just behind the dot re-triggers "
                 "the last fraction of a second. Chasing the dot round the "
                 "ring makes stutters and repeats a real deck can't."},
    ],
    "gotchas": [
        "Push must be set to MPE, Sequential + Chromatic, with the "
        "bottom-left pad on C1 (36). In any other layout the pads map to "
        "the wrong places; the device shows a layout warning on its face.",
        "The pads only light while Platter's track is selected and Push is "
        "in Note mode, so other tracks' pads are left alone.",
        "Cheat jumps land on where the dot crossed the CENTRE of a pad: 24 "
        "points per turn, about 75 ms apart at 33.",
        "The generated vinyl noise is written when the device loads; Live "
        "may hitch briefly. The Max window then says \"vinyl noise table "
        "ready\".",
    ],
    "rebuild": [
        "`python3 build_platter.py` in the device folder rebuilds "
        "`Platter.amxd`, frozen, with both js files embedded. Engine: "
        "`platter_engine.genexpr` (gen~). Pads, touch and lights: "
        "`platter_ctl.js`. Face: `platter_face.js`.",
        "`Platter Probe.amxd` is the test device that found the route: "
        "paint the pads via the control surface without grabbing them, and "
        "read the fingers as MPE notes. The README in the folder records "
        "every finding and version.",
    ],
    "extra_images": [{"file": "platter-pads", "caption": "Pad map on Push 3"}],
})

# ==========================================================================
# Devices built 24 Nov - 5 Dec 2026 (added 5 Dec 2026). Push banks from the .amxd;
# pictures are offline renders of the custom Push 3 screen.
# ==========================================================================

ITEMS.append({'slug': 'hornet',
 'name': 'Hornet',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.6 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.6', 'based on': 'EDP Wasp (1978)', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Hornet Device',
 'tagline': 'A Wasp-style mono synth: gritty digital oscillators, a multimode filter that never screams, and '
            'envelopes that repeat on their own.',
 'blurb': 'A mono synth in the spirit of the 1978 EDP Wasp, built on gen~ so it needs no samples and runs on '
          'Push standalone. v0.4 follows the Wasp service manual: a self-cycling **Repeat** that re-attacks '
          'at about a quarter of full level, a linear control (filter) envelope, 1-bit digital noise, uneven '
          "CMOS-style drive and an optional **Wasp** tuning table with the original's divider errors.",
 'quickstart': ['Drop `Hornet v0.6.amxd` on a **fresh** MIDI track (Push reads the banks only when a device '
                'is added).',
                'Play the pads: highest note wins, and a new note after silence restarts both envelopes.',
                'Try **Repeat** with Attack 1 ms and Decay 20-50 ms for an audio-rate buzz (preset 17 Repeat '
                'Buzz).'],
 'banks': [{'name': 'Oscillators',
            'encoders': ['O1 Range',
                         'O1 Wave',
                         'O1 Width',
                         'O2 Range',
                         'O2 Wave',
                         'O2 Pitch',
                         'Osc Mix',
                         'Noise'],
            'buttons': ['Screen']},
           {'name': 'Filter',
            'encoders': ['Mode', 'Cutoff', 'Reso', 'Env Amt', 'LFO Amt', 'Key Trk', 'Drive', 'Volume'],
            'buttons': ['Screen']},
           {'name': 'Envelopes',
            'encoders': ['Attack', 'Decay', 'Sustain', 'Repeat', 'Delay', 'C Attack', 'C Decay', 'C Repeat'],
            'buttons': ['Screen']},
           {'name': 'LFO + Keys',
            'encoders': ['LFO Rate', 'LFO Wave', 'Vibrato', 'Glide', 'Bend', 'Tune', 'LFO Sync', 'Tuning'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'sustain and repeat',
               'text': '**Sustain** is a level: 0 % behaves like the old Decay mode, 100 % like Sustain. '
                       '**Repeat** cycles at the speed set by Attack + Decay; **C Repeat** does the same for '
                       'the control envelope, which also restarts every time the VCA repeats.'},
              {'title': 'lfo',
               'text': 'Six shapes (Sine, Saw Up, Saw Dn, Square, Noise, Random). **LFO Amt** to the filter '
                       "goes both ways (-100 to +100). LFO Sync locks it to Live's tempo."},
              {'title': 'tuning',
               'text': '**Tuning** Wasp uses the original divider table, so A# is about 15 cents flat and '
                       'the other notes a few cents off. Equal is normal tuning.'}],
 'gotchas': ['Notes played while another is held only change pitch (legato), so Glide slides between them.',
             'Push shows stale bank names if Hornet replaces another device on a track: use a fresh track.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['EDP Wasp service manual (comparison in `WASP MANUAL vs HORNET.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'alloy',
 'name': 'Alloy',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.6 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.6',
           'based on': 'Roland SH-09 (1979-81)',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Alloy Device',
 'tagline': 'An SH-09-style mono synth: one oscillator with a sub, a 24 dB OTA-style low-pass and a delayed '
            'LFO.',
 'blurb': "A cousin of the Roland SH-09 for Push standalone. v0.4 follows Roland's SH-09 service notes (27 "
          'Mar 1980): a triangle-core LFO, a four-stage OTA-style filter that saturates gently and whistles '
          'at full Resonance, Key Follow at 100 % by default, audio-taper levels where Roland used log pots, '
          'and a 3-way Sub Osc switch (-1 Sq, -2 Sq, -2 Pulse).',
 'quickstart': ['Drop `Alloy v0.6.amxd` on a fresh MIDI track.',
                'Play: mono, highest note wins; Porta slides every note change.',
                "Push the VCF bank's Reso up to 100 to hear the filter whistle, even with a low cutoff."],
 'banks': [{'name': 'VCO + Mixer',
            'encoders': ['Range', 'Wave', 'PW', 'PWM Src', 'Sub Osc', None, 'VCO Lvl', 'Sub Lvl'],
            'buttons': ['Screen']},
           {'name': 'VCF',
            'encoders': ['Cutoff', 'Reso', 'Env Mod', 'Env Pol', 'LFO Mod', 'Key Fol', 'Bend VCF', 'Volume'],
            'buttons': ['Screen']},
           {'name': 'Envelope',
            'encoders': ['Attack', 'Decay', 'Sustain', 'Release', 'Env Trig', 'VCA'],
            'buttons': ['Screen']},
           {'name': 'LFO + Pitch',
            'encoders': ['LFO Rate', 'LFO Wave', 'Delay', 'VCO Mod', 'Porta', 'Bend', 'Tune', 'LFO Sync'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'env trig',
               'text': '**Gate+Trig** restarts the envelope on every new key, **Gate** lets legato keys pass '
                       'without restarting it, **LFO** re-fires it on every LFO cycle while a key is held.'},
              {'title': 'bend vcf',
               'text': "**Bend VCF** sets how far Push's pitch bend also moves the filter, like the SH-09 "
                       "bender's VCF slider: at 100 % a full bend moves the cutoff 3 octaves."}],
 'gotchas': ["The SH-09's external input and envelope follower are left out: a Max instrument gets no audio "
             'input.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Roland SH-09 service notes (comparison in `SH-09 MANUAL vs ALLOY.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'updraft',
 'name': 'Updraft',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.6 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.6',
           'based on': 'Powertran Transcendent 2000 (1978)',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Updraft Device',
 'tagline': 'A Transcendent 2000-style mono synth: shapeable oscillator, pitch control section, 2-pole LP/BP '
            'filter and a repeating envelope.',
 'blurb': "Built from Tim Orr's two 1978 ETI articles, the Transcendent 2000's circuit description. One "
          'oscillator whose **Shape** leans a ramp into a triangle or narrows a square into a pulse, noise, '
          'a pitch-control section (S&H, ADSR, LFO sine and square), a 2-pole LP/BP filter that whistles at '
          'the top of Resonance, a separate VCF AD envelope, and an ADSR with Repeat and Bypass.',
 'quickstart': ['Drop `Updraft v0.6.amxd` on a fresh MIDI track.',
                'Play: highest note wins, as on the original keyboard.',
                'Open the **KB** bank: Pitch NPD (default) re-triggers the envelopes on every pitch change, '
                'Norm only from silence.'],
 'banks': [{'name': 'VCO + Noise',
            'encoders': ['Wave', 'Shape', 'Shp LFO', 'VCO Lvl', 'Noise', 'Transp', 'Tune', 'Volume'],
            'buttons': ['Screen']},
           {'name': 'Pitch Control',
            'encoders': ['S&H', 'Control', 'ADSR', 'Sine', 'Square', 'Speed', 'LFO Sync', 'Porta'],
            'buttons': ['Screen']},
           {'name': 'Filter VCF',
            'encoders': ['Freq', 'Reso', 'LFO Swp', 'Control', 'AD Swp', 'Shape', 'AD Att', 'AD Dec'],
            'buttons': ['Screen']},
           {'name': 'Envelope',
            'encoders': ['Attack', 'Decay', 'Sustain', 'Release', 'Repeat', 'Bypass', 'AD Mode'],
            'buttons': ['Screen']},
           {'name': 'KB', 'encoders': ['Pitch', 'Noise Clk', 'Pedal VCF', 'Bend'], 'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'control kb / osc',
               'text': '**Control** works the keyboard sample-and-hold. KB: the pitch follows the keys. Osc: '
                       "the pitch only moves while the slow oscillator's square is high, so new notes wait "
                       'for the next LFO beat (with Portamento it climbs in steps; preset 17 Step Glide).'},
              {'title': 'pedal vcf',
               'text': 'Pad pressure or CC 11 raises the cutoff by up to 2.5 octaves at 100 %. 0 (default) '
                       'does nothing.'}],
 'gotchas': ['Ranges follow the circuit: LFO 0.06-20 Hz, Sine Pitch ±3.5 st, Square Pitch ±6.5 st, LFO Sweep '
             '±1 octave.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Tim Orr, ETI 1978 (comparison in `TRANSCENDENT 2000 MANUAL vs UPDRAFT.md`); panel '
                        'photo, matrixsynth.com.',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'gossamer',
 'name': 'Gossamer',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.6 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.6',
           'based on': 'Solina String Ensemble (1974)',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Gossamer Device',
 'tagline': 'A Solina-style string machine: six voice tabs, Crescendo and Sustain, and the swirling triple '
            'ensemble.',
 'blurb': 'A string machine for Push standalone. v0.4 follows the Solina service sheets: the real '
          'differentiated-and-clipped waveform, keys that fade on their own, Trumpet and Horn from the '
          'formant circuit, a round dark Cello/Contrabass section with its own fixed envelope, and an '
          'ensemble modelled on the three TCA350 boards (about 3 ms centre delay).',
 'quickstart': ['Drop `Gossamer v0.6.amxd` on a fresh MIDI track.',
                'Hold a chord; turn up Violin, Viola, Trumpet or Horn in the Voices bank.',
                'Keys below the **Split** play the Cello and Contrabass section.'],
 'banks': [{'name': 'Voices',
            'encoders': ['Violin', 'Viola', 'Trumpet', 'Horn', 'Cello', 'C.Bass', 'Strings', 'Bass'],
            'buttons': ['Screen']},
           {'name': 'Envelope + Ensemble',
            'encoders': ['Cresc', 'Sustain', 'Env Mode', 'Ensemble', 'Depth', 'Speed', 'Tone', 'Volume'],
            'buttons': ['Screen']},
           {'name': 'Keys',
            'encoders': ['Split', 'Tune', 'Bend', 'Width', 'Suppress', 'Express'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'ensemble',
               'text': '**Ensemble** is the chorus that makes the sound. Depth, Speed and Width are extras; '
                       "Width 0 gives the original's mono sound."},
              {'title': 'extras',
               'text': '**Suppress** lets a new key cut the tails of keys still fading. **Express** sets how '
                       'much pad pressure or CC 11 controls the volume (100 %: no pressure = silence). A '
                       'sustain pedal holds notes.'}],
 'gotchas': ["The Solina's separate Low and High outputs and its gate and trigger outputs can't be done."],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Solina service sheets (comparison in `SOLINA MANUAL vs GOSSAMER.md`); Sound On '
                        'Sound, May 2007.',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'triptych',
 'name': 'Triptych',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.6 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.6', 'based on': 'ARP Omni-2 (1977)', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Triptych Device',
 'tagline': 'An Omni-2-style three-section keyboard: Strings, Synth and Bass Voice, all playable at once.',
 'blurb': "Strings (Violin, Viola, Cello, Bass), a synth with 8' and 4' footages, a 24 dB low-pass, ADSR and "
          'LFO, and a monophonic Bass Voice below the split. v0.4 follows the Omni-2 service manual: one '
          'differentiated-square waveform for everything, a per-key release, Hollow acting on the whole '
          'instrument, and a three-line chorus phaser.',
 'quickstart': ['Drop `Triptych v0.6.amxd` on a fresh MIDI track.',
                'Play chords: the strings and synth are fully polyphonic.',
                "Turn on **Bass 16'** or **Bass 8'** (Bass Voice + Keys bank) for the bass below the "
                "**Split**; it's off by default."],
 'banks': [{'name': 'Strings',
            'encoders': ['Violin', 'Viola', 'Cello', 'Bass', 'Attack', 'Release', 'Mix', 'Volume'],
            'buttons': ['Screen']},
           {'name': 'Synth',
            'encoders': ["8'", "4'", 'Hollow', 'Freq', 'Reso', 'LFO', 'ADSR', 'LFO Spd'],
            'buttons': ['Screen']},
           {'name': 'Synth ADSR',
            'encoders': ['Attack', 'Decay', 'Sustain', 'Release', 'Trigger', 'Chorus', 'LFO Sync'],
            'buttons': ['Screen']},
           {'name': 'Bass Voice + Keys',
            'encoders': ["Bass 16'", "Bass 8'", 'Staccato', 'Bass Vol', 'Split', 'Tune', 'Bend', 'Width'],
            'buttons': ['Screen']},
           {'name': 'Play', 'encoders': ['Re-atk', 'Pressure'], 'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'play bank',
               'text': '**Re-atk** restarts the string attack on every new key, so held notes swell again. '
                       '**Pressure** lets pad pressure open the synth filter by up to 4 octaves.'},
              {'title': 'mix',
               'text': '**Mix** balances synth against strings; **Chorus** adds the synth to the chorus '
                       'phaser and slows it down.'}],
 'gotchas': ["With a bass footage on, the synth stays silent below the split and those keys don't trigger "
             'its ADSR.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['ARP Omni-2 service manual (comparison in `OMNI-2 MANUAL vs TRIPTYCH.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'snarl',
 'name': 'Snarl',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.6 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.6', 'based on': 'Korg MS-20 (1978)', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Snarl Device',
 'tagline': 'A simplified MS-20: two VCOs, KORG35-style high-pass and low-pass in series, two envelopes and '
            'the MG, with the usual patches fixed in place.',
 'blurb': "The MS-20's patch cords are replaced by fixed routings, with one **T.EXT** switch standing in for "
          "the most common patches. v0.4 follows Korg's service manual: KORG35-style filters that stay mild "
          'up to about 7 then scream into bounded self-oscillation at Peak 10, cutoffs 50 Hz-15 kHz, '
          'log-taper amounts, and longer envelopes.',
 'quickstart': ['Drop `Snarl v0.6.amxd` on a fresh MIDI track.',
                'Sweep **LP Cutoff** and push **LP Peak** past 7 to hear the scream.',
                'Use **Pitch MG** and **Pitch EG1** in the MG + Pitch bank for vibrato and pitch sweeps.'],
 'banks': [{'name': 'VCO',
            'encoders': ['1 Wave', '1 PW', '1 Scale', '2 Wave', '2 Pitch', '2 Scale', '1 Level', '2 Level'],
            'buttons': ['Screen']},
           {'name': 'Filters',
            'encoders': ['HP Cutoff',
                         'HP Peak',
                         'HP MG',
                         'HP EG2',
                         'LP Cutoff',
                         'LP Peak',
                         'LP MG',
                         'LP EG2'],
            'buttons': ['Screen']},
           {'name': 'Envelopes',
            'encoders': ['1 Delay',
                         '1 Attack',
                         '1 Release',
                         '2 Hold',
                         '2 Attack',
                         '2 Decay',
                         '2 Sustain',
                         '2 Release'],
            'buttons': ['Screen']},
           {'name': 'MG + Pitch',
            'encoders': ['MG Wave', 'MG Freq', 'MG Sync', 'T.EXT', 'Pitch MG', 'Pitch EG1', 'Porta', 'Tune'],
            'buttons': ['Screen']},
           {'name': 'Keys', 'encoders': ['Trigger', 'Bend', 'Volume'], 'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'filters',
               'text': '6 dB/oct high-pass into 12 dB/oct low-pass. Each has its own MG and EG2 amount. With '
                       "Peak 10 and cutoff 500 Hz both whistle at 500 Hz, as in the manual's calibration "
                       'check.'}],
 'gotchas': ['Sets saved with v0.2/v0.3 keep their old knob numbers, so amounts sound weaker under the new '
             'taper: re-pick the preset or turn the amounts up.',
             "Peak wasn't converted: presets at 7-8 ring less, 9-10 scream more."],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ["Korg MS-20 owner's and service manuals (comparison in `MS-20 MANUALS vs SNARL.md`); "
                        'Sound On Sound, May 2013.',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'undertow',
 'name': 'Undertow',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.6 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.6',
           'based on': 'Make Noise 0-Coast (2016)',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Undertow Device',
 'tagline': 'A 0-Coast-style west coast mono synth: Overtone, Multiply, Slope, Contour and Balance, with a '
            'Source and CV encoder for each patch point.',
 'blurb': "Patch cords become a **Source** menu and a **CV** amount for each patch point, and the 0-Coast's "
          'normals are already wired in, so it sounds straight away. v0.4 follows the 0-Coast manual: '
          'AC-coupled Lin FM, Balance CV that works the original way, clock-synced glide, and the 0-Coast '
          'arpeggiator (Order and Latch).',
 'quickstart': ['Drop `Undertow v0.6.amxd` on a fresh MIDI track.',
                'Play: preset 17 Default Sound is the plain triangle; turn **Overtone** and **Multiply** to '
                'add harmonics.',
                'Set **Cycle** on in the Slope bank to make the Slope an LFO.'],
 'banks': [{'name': 'Oscillator',
            'encoders': ['Pitch', 'Fine', 'Overtone', 'Ovt Src', 'Ovt CV', 'Multiply', 'Mult Src', 'Mult CV'],
            'buttons': ['Screen']},
           {'name': 'Slope',
            'encoders': ['Rise', 'Fall', 'Response', 'Cycle', 'Trigger', 'Time Src', 'Time CV', 'Sync'],
            'buttons': ['Screen']},
           {'name': 'Contour',
            'encoders': ['Onset', 'Sustain', 'Decay', 'Response', 'Gate', 'Dec Src', 'Dec CV'],
            'buttons': ['Screen']},
           {'name': 'Balance + Dynamics',
            'encoders': ['Balance', 'Bal Src', 'Fund', 'Dynamics', 'Dyn Src'],
            'buttons': ['Screen']},
           {'name': 'FM + Math',
            'encoders': ['FM Src',
                         'FM Index',
                         'Ptch Src',
                         'Pitch CV',
                         'Math 1',
                         'Math 2',
                         'Math Lvl',
                         'Clock'],
            'buttons': ['Screen']},
           {'name': 'Keys',
            'encoders': ['Glide',
                         'Glide Md',
                         'Glide Clk',
                         'Legato',
                         'Bend',
                         'Aftertch',
                         'Vel Floor',
                         'Volume'],
            'buttons': ['Screen']},
           {'name': 'Arp + LFO', 'encoders': ['Arp', 'LFO Rate'], 'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'arp + lfo',
               'text': 'The arpeggiator runs at the **Clock** rate (FM + Math bank) and gates the Contour '
                       'for each note. Latch keeps notes playing after you let go; play a note again to '
                       'remove it. **LFO Tri** and **LFO Sq** are extra patch sources at **LFO Rate**.'},
              {'title': 'keys',
               'text': '**Glide Md** Time or Clock (Glide Clock in 64ths of the Clock). **Aftertch** bends '
                       'up to 12 st with pad pressure; **Vel Floor** sets the lowest velocity.'}],
 'gotchas': ['Above 80 % FM Index the FM bus overdrives and the pitch stops tracking, as the manual says.',
             'Choosing a preset turns the Arp off and resets LFO Rate to 1/4.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Make Noise 0-Coast manual (comparison in `0-COAST MANUAL vs UNDERTOW.md`); Sound On '
                        'Sound, October 2016.',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'lodestone',
 'name': 'Lodestone',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.4c · confirmed in Live and on Push 3 standalone (22 Dec 2026)',
 'facts': {'version': '0.4c',
           'based on': 'Moog Minimoog Model D',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Lodestone Device',
 'tagline': "A Minimoog Model D-style synth, mono or up to 8-voice poly, from Moog's own service manual.",
 'blurb': 'Three oscillators, the mixer with noise and feedback, the ladder-style filter and two contours, '
          "laid out in the Model D's sections. Every figure comes from Moog's 204D service manual (specs, "
          'circuit descriptions, calibration, schematics); which are my readings is in `MINIMOOG MANUAL vs '
          'LODESTONE.md`. v0.2 adds **Poly** with up to 8 voices.',
 'quickstart': ['Drop `Lodestone v0.4c.amxd` on a MIDI track.',
                'Voices bank: **Mode** Mono or Poly, **Voices** 1-8 (default 6).',
                'Filter Whistle preset: Emphasis above 8 with KB Ctrl Full plays the filter in tune as a '
                'sine.'],
 'banks': [{'name': 'Oscillators',
            'encoders': ['1 Range', '1 Wave', '2 Range', '2 Wave', '2 Freq', '3 Range', '3 Wave', '3 Freq'],
            'buttons': ['Screen']},
           {'name': 'Mixer',
            'encoders': ['Osc 1', 'Osc 2', 'Osc 3', 'Feedback', 'Noise', 'Noise Col', 'Volume', 'A-440'],
            'buttons': ['Screen']},
           {'name': 'Filter',
            'encoders': ['Cutoff',
                         'Emphasis',
                         'Contour',
                         'KB Ctrl',
                         'Attack',
                         'Decay',
                         'Sustain',
                         'Filt Mod'],
            'buttons': ['Screen']},
           {'name': 'Loudness',
            'encoders': ['Attack',
                         'Decay',
                         'Sustain',
                         'Decay Sw',
                         'Trigger',
                         'Vel Loud',
                         'Vel Filt',
                         'Pressure'],
            'buttons': ['Screen']},
           {'name': 'Controllers',
            'encoders': ['Tune', 'Glide', 'Mod Mix', 'Mod Amt', 'Osc Mod', 'Osc3 Ctrl', 'Osc3 Sync', 'Bend'],
            'buttons': ['Screen']},
           {'name': 'Voices', 'encoders': ['Mode', 'Voices'], 'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'osc 3 as an lfo',
               'text': 'Turn **Osc3 Ctrl** off and set its Range to LO; Osc 3 Freq then sweeps ±3 octaves '
                       '(about +76 % gives a 5 Hz vibrato). Or set **Osc3 Sync** to a tempo division.'},
              {'title': 'mixer drive',
               'text': 'Levels above about 5 on several oscillators drive the filter input harder.'}],
 'gotchas': ['Mono is lowest-note priority with single trigger, as on the original.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Moog Minimoog Model 204D service manual (Norlin era), incl. Section 9 schematics.',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'junction',
 'name': 'Junction',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3', 'based on': 'ARP 2600', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Junction Device',
 'tagline': 'An ARP 2600-style semi-modular synth: every module and prewired normal, plus eight patch cords '
            'on Push banks.',
 'blurb': "Every module and normalled connection follows the 2600's panel, and patch cords break the normals "
          "just as a plug does on the real jacks. Out of the box it plays the 2600's own prewired patch: "
          'VCO-1 square, VCO-2 pulse and VCO-3 saw into the filter, the ADSR on the filter and VCA, then '
          'mixer, pan and spring-style reverb.',
 'quickstart': ['Drop `Junction v0.3.amxd` on a MIDI track.',
                'Play: mono like the 3604 keyboard, the pitch follows the **lowest** key held.',
                'Open **Cables 1-4** and pick a From and a To to patch a cord; try the Lag Melody preset '
                '(S/H > Lag > both VCOs).'],
 'banks': [{'name': 'VCO 1',
            'encoders': ['1 Range', '1 Freq', '1 Fine', 'FM S/H', 'FM ADSR', 'FM VCO2', 'Porta', 'Bend'],
            'buttons': ['Screen']},
           {'name': 'VCO 2',
            'encoders': ['2 Range', '2 Freq', '2 Fine', '2 PW', 'FM S/H', 'FM ADSR', 'FM VCO1', 'PWM'],
            'buttons': ['Screen']},
           {'name': 'VCO 3',
            'encoders': ['3 Range',
                         '3 Freq',
                         '3 Fine',
                         '3 PW',
                         'FM Noise',
                         'FM ADSR',
                         'FM VCO2',
                         'Noise Lev'],
            'buttons': ['Screen']},
           {'name': 'Filter',
            'encoders': ['Cutoff',
                         'VCF Fine',
                         'Resonance',
                         'CV ADSR',
                         'CV VCO2',
                         'In Ring',
                         'In VCO1',
                         'In VCO2'],
            'buttons': ['Screen']},
           {'name': 'Sources',
            'encoders': ['In VCO3',
                         'In Noise',
                         'Noise Col',
                         'Ring A',
                         'Ring B',
                         'Ring Mode',
                         'S/H Lev',
                         'Clock'],
            'buttons': ['Screen']},
           {'name': 'Envelopes',
            'encoders': ['Attack', 'Decay', 'Sustain', 'Release', 'AR Att', 'AR Rel', 'EG Gate', 'Lag'],
            'buttons': ['Screen']},
           {'name': 'VCA & Mixer',
            'encoders': ['Init Gain', 'In VCF', 'In Ring', 'Lin AR', 'Exp ADSR', 'Mix VCF', 'Mix VCA', 'Pan'],
            'buttons': ['Screen']},
           {'name': 'Processors',
            'encoders': ['Inv1 A', 'Inv1 B', 'Inv2 A', 'Tune', 'Rev L', 'Rev R', 'Retrig', 'Volume'],
            'buttons': ['Screen']},
           {'name': 'Cables 1-4',
            'encoders': ['1 From', '1 To', '2 From', '2 To', '3 From', '3 To', '4 From', '4 To'],
            'buttons': ['Screen']},
           {'name': 'Cables 5-8',
            'encoders': ['5 From', '5 To', '6 From', '6 To', '7 From', '7 To', '8 From', '8 To'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'cords',
               'text': 'Eight cords, each a From and a To encoder. The screen draws them as coloured curves '
                       'between modules and shows the full names on the cable banks.'}],
 'gotchas': ['The mic preamp, envelope follower and external input are left out (no audio in on an '
             'instrument); Left In and Right In are there as patch points.',
             'Mono only, like the 2600.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ["ARP 2600 owner's manual, Models 2600-2606 service manual, normals chart (comparison "
                        'in `ARP 2600 MANUAL vs JUNCTION.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'niagara',
 'name': 'Niagara',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3',
           'based on': 'Moog Memorymoog (1982)',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Niagara Device',
 'tagline': 'A Memorymoog-style 6-voice synth: three oscillators per voice, mono unison, chord hold and the '
            'arpeggiator.',
 'blurb': "Built from Moog's Memorymoog owners manual (1982): the control reference, keyboard modes and "
          'examples. There were no schematics, so the circuit values are mine; `MEMORYMOOG MANUAL vs '
          'NIAGARA.md` lists every control and which figures are my own.',
 'quickstart': ['Drop `Niagara v0.3.amxd` on a MIDI track.',
                'Keyboard bank: **Mono** On with Voices 6 puts all 18 oscillators on one key; **Detune** '
                '(Perform) spreads them.',
                'Try the Sync Sweep preset.'],
 'banks': [{'name': 'Osc 1+2',
            'encoders': ['1 Octave', '1 Wave', '1 PW', 'Sync 2>1', '2 Octave', '2 Wave', '2 PW', '2 Freq'],
            'buttons': ['Screen']},
           {'name': 'Osc 3',
            'encoders': ['3 Octave', '3 Wave', '3 PW', '3 Freq', 'Low', 'KB Ctrl'],
            'buttons': ['Screen']},
           {'name': 'Mixer',
            'encoders': ['Osc 1', 'Osc 2', 'Osc 3', 'Noise', 'Prog Vol', 'Volume', 'Tune', 'Octave'],
            'buttons': ['Screen']},
           {'name': 'Filter',
            'encoders': ['Cutoff',
                         'Emphasis',
                         'Contour',
                         'KB Track',
                         'Attack',
                         'Decay',
                         'Sustain',
                         'Release'],
            'buttons': ['Screen']},
           {'name': 'Loudness',
            'encoders': ['Attack',
                         'Decay',
                         'Sustain',
                         'Release',
                         'Rtn Zero',
                         'Uncond',
                         'KB Follow',
                         'Release'],
            'buttons': ['Screen']},
           {'name': 'LFO',
            'encoders': ['Rate', 'Wave', 'Sync', 'Mod Amt', 'To Osc', 'To PW', 'To Filter'],
            'buttons': ['Screen']},
           {'name': 'Voice Mod',
            'encoders': ['Osc 3 Amt',
                         'Cont Amt',
                         'Contoured',
                         'Invert',
                         'Osc 1 Frq',
                         'Osc 2 Frq',
                         'To PW',
                         'To Filter'],
            'buttons': ['Screen']},
           {'name': 'Keyboard',
            'encoders': ['Mono',
                         'Poly Mode',
                         'Mono Mode',
                         'Voices',
                         'Multi Trig',
                         'Glide',
                         'Glide On',
                         'Bend'],
            'buttons': ['Screen']},
           {'name': 'Perform',
            'encoders': ['Arp', 'Hold', 'Detune', 'Vel Loud', 'Vel Filt'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'hold (chord memory)',
               'text': 'Hold a chord, then turn **Hold** On: each key plays that chord, transposed from the '
                       'last note of the chord.'},
              {'title': 'arpeggiator',
               'text': 'Steps on every LFO cycle, so LFO Rate (or LFO Sync) sets its speed. Latched modes '
                       'keep going after you let go.'},
              {'title': 'release footswitch',
               'text': 'CC 64 works as the Release footswitch: once used, pedal down turns the release on '
                       'and up turns it off.'}],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Moog Memorymoog owners manual (1982).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'conero',
 'name': 'Conero',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3', 'based on': 'Elka Synthex', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Conero Device',
 'tagline': 'A Synthex-style 8-voice synth: digital oscillators with ring mod and cross-PWM, a multimode '
            'filter, two LFOs and the chorus.',
 'blurb': "Built from the Elka Synthex owner's manual (29 pp) and service manual (25 pp). Each oscillator "
          'plays one wave: Triangle, Sawtooth, Square, Pulse, cross-PWM from the other oscillator at audio '
          'rate, or the digital **Ring Mod**. Volumes work in 16 steps, as the service manual shows.',
 'quickstart': ['Drop `Conero v0.3.amxd` on a MIDI track.',
                'Play chords (8 voices).',
                "Glide/Joy bank: the mod wheel (CC 1) is the joystick's sideways push into LFO 2."],
 'banks': [{'name': 'Osc 1',
            'encoders': ['1 Octave',
                         '1 Transp',
                         '1 Wave',
                         '1 PW',
                         '1 Volume',
                         'Noise',
                         'Noise Col',
                         'Glide 1'],
            'buttons': ['Screen']},
           {'name': 'Osc 2',
            'encoders': ['2 Octave', '2 Transp', '2 Wave', '2 PW', '2 Volume', 'De-Tune', 'Sync', 'Glide 2'],
            'buttons': ['Screen']},
           {'name': 'Filter',
            'encoders': ['Cutoff',
                         'Resonance',
                         'Env Amt',
                         'KB Track',
                         'Mode',
                         'Env +/-',
                         'Vel Filt',
                         'Vel Loud'],
            'buttons': ['Screen']},
           {'name': 'Envelopes',
            'encoders': ['F Attack',
                         'F Decay',
                         'F Sustain',
                         'F Release',
                         'A Attack',
                         'A Decay',
                         'A Sustain',
                         'A Release'],
            'buttons': ['Screen']},
           {'name': 'LFO 1',
            'encoders': ['Rate', 'Wave', 'Delay', 'Depth A', 'A Pitch', 'A PW', 'Depth B', 'B to'],
            'buttons': ['Screen']},
           {'name': 'Glide/Joy',
            'encoders': ['Glide',
                         'Speed',
                         'Amount',
                         'LFO2 Rate',
                         'LFO2 Osc',
                         'LFO2 Filt',
                         'Bend',
                         'LFO Sync'],
            'buttons': ['Screen']},
           {'name': 'Perform',
            'encoders': ['Hold', 'Release', 'Chorus', 'Output', 'Voices', 'Tune', 'Octave', 'Volume'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'glide and portamento',
               'text': '**Glide** starts each note from a fixed interval set by Amount (try -12 or +24); '
                       '**Portamento** slides from the last note. Both are polyphonic and per oscillator.'},
              {'title': 'output',
               'text': '**Output Stereo** sends odd voices left and even right, so a single note comes from '
                       'one side; Mono is the default. The chorus is stereo either way.'}],
 'gotchas': ['Split/Double, the 4-track sequencer and the cassette interface are left out.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ["Elka Synthex owner's and service manuals (comparison in `SYNTHEX MANUAL vs "
                        'CONERO.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'tenryu',
 'name': 'Tenryu',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3',
           'based on': 'Roland Jupiter-4 (1978)',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Tenryu Device',
 'tagline': "A Jupiter-4-style 4-voice synth: key assign modes, Hold, the arpeggio and the Trigger section's "
            'S&H.',
 'blurb': "Built mainly from Roland's JP-4 Service Notes (2nd edition), with Dave Crombie's *Sound "
          'International* review (Feb 1979) and the 2022 PLUG-OUT manual for the assign modes. As on the '
          'original, a fifth key does not sound and nothing is stolen.',
 'quickstart': ['Drop `Tenryu v0.3.amxd` on a MIDI track.',
                'Trigger/Arp bank: **Assign** Poly 2 (default), Poly 1, Unison 1 or Unison 2.',
                'Turn **Arpeggio** on and hold a chord; the Trigger clock (or a tempo division) steps it.'],
 'banks': [{'name': 'VCO',
            'encoders': ['Range', 'Wave', 'PW', 'PW/PWM', 'Sub', 'Noise', 'VCO Mod'],
            'buttons': ['Screen']},
           {'name': 'VCF',
            'encoders': ['HPF',
                         'LPF',
                         'Resonance',
                         'Env Mod',
                         'Key Follow',
                         'Polarity',
                         'VCF Mod',
                         'VCA Level'],
            'buttons': ['Screen']},
           {'name': 'Envelopes',
            'encoders': ['F Attack',
                         'F Decay',
                         'F Sustain',
                         'F Release',
                         'A Attack',
                         'A Decay',
                         'A Sustain',
                         'A Release'],
            'buttons': ['Screen']},
           {'name': 'LFO/Delay',
            'encoders': ['Rate', 'Wave', 'Delay', 'LFO Bend', 'Bend Rng', 'LFO Sync'],
            'buttons': ['Screen']},
           {'name': 'Trigger/Arp',
            'encoders': ['Trig Rate',
                         'Clock',
                         'S&H VCF',
                         'Arpeggio',
                         'Arp Mode',
                         'Arp Range',
                         'Assign',
                         'Hold'],
            'buttons': ['Screen']},
           {'name': 'Bender',
            'encoders': ['VCO',
                         'VCF',
                         'VCA',
                         'Bend Sens',
                         'LFO Sens',
                         'Portamento',
                         'Port Time',
                         'Transpose'],
            'buttons': ['Screen']},
           {'name': 'Output', 'encoders': ['Ensemble', 'Tuning', 'Volume'], 'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 's&h vcf',
               'text': 'Moves the filter to a new random point on every Trigger clock, arpeggio or not.'},
              {'title': 'bender',
               'text': "Push's touch strip is the lever. VCO, VCF and VCA can each bend or take the LFO; in "
                       'LFO the mod wheel brings it in by LFO Sens.'}],
 'gotchas': ["Compu-Memory, the factory presets and the CV/clock jacks are left out; Live's tempo stands in "
             'for the external clock.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Roland JP-4 Service Notes, Sound International review Feb 1979 (comparison in '
                        '`JUPITER 4 MANUAL vs TENRYU.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'guadalupe',
 'name': 'Guadalupe',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3',
           'based on': 'Sequential Prophet-5 (Rev 3)',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Guadalupe Device',
 'tagline': 'A Prophet-5-style 5-voice synth: two oscillators with sync, Poly-Mod, Wheel-Mod, unison and '
            'glide.',
 'blurb': 'Built from the Prophet-5 Technical Manual (Revs 3.0-3.2) and Operation Manual Rev 3.3. Voices are '
          "taken in order, then the earliest-used voice takes each new note. As on the original, the LFO's "
          'saw and square only go upwards from zero.',
 'quickstart': ['Drop `Guadalupe v0.3.amxd` on a MIDI track.',
                'For sync sweeps: **Sync** on, Osc A higher than Osc B, and Poly-Mod **PM Env** to Freq A.',
                '**Mod Wheel** dial (or CC 1) sets the Wheel-Mod amount.'],
 'banks': [{'name': 'Osc A/Mixer',
            'encoders': ['A Freq', 'A Saw', 'A Pulse', 'A PW', 'Sync', 'Mix A', 'Mix B', 'Noise'],
            'buttons': ['Screen']},
           {'name': 'Osc B',
            'encoders': ['B Freq', 'B Fine', 'B Saw', 'B Tri', 'B Pulse', 'B PW', 'Lo Freq', 'B Kbd'],
            'buttons': ['Screen']},
           {'name': 'Filter',
            'encoders': ['Cutoff',
                         'Resonance',
                         'Env Amt',
                         'Keyboard',
                         'F Attack',
                         'F Decay',
                         'F Sustain',
                         'F Release'],
            'buttons': ['Screen']},
           {'name': 'Amplifier',
            'encoders': ['A Attack', 'A Decay', 'A Sustain', 'A Release', 'Release', 'Unison', 'Glide'],
            'buttons': ['Screen']},
           {'name': 'Poly-Mod',
            'encoders': ['PM Env', 'PM Osc B', 'PM Freq A', 'PM PW A', 'PM Filter'],
            'buttons': ['Screen']},
           {'name': 'LFO',
            'encoders': ['LFO Freq', 'LFO Saw', 'LFO Tri', 'LFO Sq', 'LFO Sync'],
            'buttons': ['Screen']},
           {'name': 'Wheel-Mod',
            'encoders': ['Source Mix',
                         'WM Freq A',
                         'WM Freq B',
                         'WM PW A',
                         'WM PW B',
                         'WM Filter',
                         'Mod Wheel'],
            'buttons': ['Screen']},
           {'name': 'Output', 'encoders': ['Tune', 'Volume'], 'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'unison and glide',
               'text': '**Unison** puts all five voices on the lowest key; **Glide** only works in Unison, '
                       'as on the original.'},
              {'title': 'release',
               'text': 'Release off cuts releases to a short fade; a sustain pedal brings the programmed '
                       'release back, like the release footswitch.'}],
 'gotchas': ['Presets change everything the original programmed; Master Tune, Volume, LFO Sync and the Mod '
             'Wheel dial stay as you set them.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Prophet-5 Technical Manual Rev 3, Operation Manual Rev 3.3 (comparison in `PROPHET '
                        '5 MANUALS vs GUADALUPE.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'cherwell',
 'name': 'Cherwell',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3', 'based on': 'OSC OSCar', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Cherwell Device',
 'tagline': 'An OSCar-style mono/duo synth: two digital oscillators, two filters with Separation, repeats, '
            'the arpeggiator and additive custom waves.',
 'blurb': 'Built from the OSCar Operating Manual, the 2-page Technical Details and the hand-drawn '
          'schematics. **Duo** gives each oscillator its own key; filter 1 then filter 2, each low or high '
          'pass, and **Separation** with BP and high Q gives the two-peak vocal sounds the manual mentions.',
 'quickstart': ['Drop `Cherwell v0.3.amxd` on a MIDI track.',
                'Trigger + Arp bank: **Triggering** Single (legato) or Multiple; the repeats Rpt 1 and Rpt '
                '2.',
                'Custom Wave bank: build a wave from harmonics (try Ring Bells: harmonics 5, 6, 7, no '
                'fundamental).'],
 'banks': [{'name': 'Oscillators',
            'encoders': ['Osc 1', 'Osc 2', 'PW', 'Octave', 'Oct Shift', 'Detune', 'Interval', 'Transpose'],
            'buttons': ['Screen']},
           {'name': 'Mix + Glide',
            'encoders': ['Osc Bal', 'Noise Bal', 'Drive', 'Glide Type', 'Glide', 'Fine Tune', 'Volume'],
            'buttons': ['Screen']},
           {'name': 'Filter',
            'encoders': ['Type', 'Frequency', 'Q', 'Separation', 'Env Amt'],
            'buttons': ['Screen']},
           {'name': 'Envelopes',
            'encoders': ['1 Attack',
                         '1 Decay',
                         '1 Sustain',
                         '1 Release',
                         '2 Attack',
                         '2 Decay',
                         '2 Sustain',
                         '2 Rel/Delay'],
            'buttons': ['Screen']},
           {'name': 'LFO',
            'encoders': ['LFO Wave', 'Rate', 'LFO Sync', 'Intro', 'Pitch Mod', 'Filt Amt'],
            'buttons': ['Screen']},
           {'name': 'Wheels',
            'encoders': ['Bend Amt', 'Mod Pitch', 'Mod Filter', 'Mod Wheel'],
            'buttons': ['Screen']},
           {'name': 'Trigger + Arp',
            'encoders': ['Triggering', 'Tempo', 'Clock', 'Gate Time', 'Function', 'Arp Dir', 'Arp Mode'],
            'buttons': ['Screen']},
           {'name': 'Custom Wave',
            'encoders': ['Harm A',
                         'A Entries',
                         'Harm B',
                         'B Entries',
                         'Harm C',
                         'C Entries',
                         'Harm D',
                         'D Entries'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'arpeggiator',
               'text': 'Steps through held keys at the Tempo rate; it changes pitch without restarting '
                       'envelopes, so use Multiple or a repeat for a new attack each note. Memory mode keeps '
                       'playing after you let go.'},
              {'title': 'glide',
               'text': 'Normal moves at a rate; the Fix types take the same time over any distance; Auto '
                       'only glides legato; Gliss steps in semitones.'}],
 'gotchas': ['The sequencer, cassette save, MIDI pages and factory voices are left out.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['OSCar Operating Manual, Technical Details, schematics (comparison in `OSCAR MANUAL '
                        'vs CHERWELL.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'gesso',
 'name': 'Gesso',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3', 'based on': 'Buchla Music Easel', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Gesso Device',
 'tagline': 'A Music Easel-style west coast voice: complex and modulation oscillators, two lopass gates, '
            'envelope, pulser, random and the 5-step sequencer.',
 'blurb': "Built from Allen Strange's Easel operating directive. Nearly every input has an **offset** and a "
          '**processing** slider: Gesso gives each processed input an **In** menu (the cord) and a **Proc** '
          'slider, and one output can feed any number of inputs, like stackable banana plugs. Figures come '
          'from the panel scales printed in the directive.',
 'quickstart': ['Drop `Gesso v0.3.amxd` on a MIDI track.',
                "The basic voice is the manual's own: the envelope on Level 1 with Gate 1 on **Combination** "
                'for the plucked Easel sound.',
                'Patch **Key Pitch** into Pitch with processing to play it from the pads.'],
 'banks': [{'name': 'Complex Osc',
            'encoders': ['Pitch',
                         'Fine Tune',
                         'Keyboard',
                         'Polarity',
                         'Pitch In',
                         'Pitch Proc',
                         'Timbre Pot',
                         'Wave'],
            'buttons': ['Screen']},
           {'name': 'Timbre + Index',
            'encoders': ['Timbre',
                         'Timbre In',
                         'Timbre Proc',
                         'Mod Mode',
                         'Index',
                         'Index In',
                         'Index Proc',
                         'Gate 2 Src'],
            'buttons': ['Screen']},
           {'name': 'Mod Osc',
            'encoders': ['Frequency',
                         'Fine Tune',
                         'Range',
                         'Keyboard',
                         'Waveshape',
                         'Freq In',
                         'Freq Proc',
                         'Inverter In'],
            'buttons': ['Screen']},
           {'name': 'Lopass Gates',
            'encoders': ['Mode 1',
                         'Level 1',
                         'Level 1 In',
                         'L1 Proc',
                         'Mode 2',
                         'Level 2',
                         'Level 2 In',
                         'L2 Proc'],
            'buttons': ['Screen']},
           {'name': 'Envelope + Porta',
            'encoders': ['Env Trig',
                         'Env Mode',
                         'Attack',
                         'Sustain',
                         'Decay',
                         'Portamento',
                         'Porta In',
                         'Porta Proc'],
            'buttons': ['Screen']},
           {'name': 'Pulser + Random',
            'encoders': ['Pulser Trig',
                         'Pulser Mode',
                         'Once',
                         'Period',
                         'Period In',
                         'Period Proc',
                         'Pulser Sync',
                         'Random Trig'],
            'buttons': ['Screen']},
           {'name': 'Sequencer',
            'encoders': ['Seq 1', 'Seq 2', 'Seq 3', 'Seq 4', 'Seq 5', 'Seq Trig', 'Stages', 'Pulses'],
            'buttons': ['Screen']},
           {'name': 'Keyboard',
            'encoders': ['Arp Rate', 'Pattern', 'Arp Sync', 'Add To Main', 'Plate', 'Pressure'],
            'buttons': ['Screen']},
           {'name': 'Presets + Output',
            'encoders': ['Preset 1',
                         'Preset 2',
                         'Preset 3',
                         'Preset 4',
                         'Chan A',
                         'Chan B',
                         'Reverb',
                         'Volume'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'times run backwards',
               'text': 'Sliders read like the panel: 10 is the shortest time (.002 s) and 0 the longest (10 '
                       's).'},
              {'title': 'envelopes',
               'text': '**Sustained** envelopes stay up while a key is held; **Transient** ones run attack, '
                       'sustain time and decay whatever you do.'}],
 'gotchas': ["The preamp and envelope detector are left out (no audio in on an instrument); Gate 2's preamp "
             'position is silent.',
             "The Program Card's card-only tricks aren't there."],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Allen Strange, *Programming and Metaprogramming in the Electro-Organism* '
                        '(comparison in `MUSIC EASEL MANUAL vs GESSO.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'topanga',
 'name': 'Topanga',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3', 'based on': 'Oberheim OB-X', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Topanga Device',
 'tagline': 'An OB-X-style polysynth: up to 8 voices spread in stereo, sync, X-Mod, polyphonic portamento, '
            'Hold and Chord.',
 'blurb': "Built from the OB-X owner's manual (2nd ed., June 1980, full archive.org scan) and the 1979 "
          'service manual, whose calibration pages give the LFO and portamento figures. **Pan Spread** '
          "spreads the voices left and right like the OB-X's internal pan pots.",
 'quickstart': ['Drop `Topanga v0.3.amxd` on a MIDI track.',
                'Play chords; **Voices** (PW Mod/Control bank) sets how many.',
                'Chord: play or Hold a chord, switch **Chord** on, and each key plays it transposed from '
                'bottom C (MIDI 36).'],
 'banks': [{'name': 'Oscillators',
            'encoders': ['Osc1 Freq',
                         'Osc1 Wave',
                         'Osc2 Freq',
                         'Osc2 Wave',
                         'Pulse Wid',
                         'Sync',
                         'X-Mod',
                         'Detune'],
            'buttons': ['Screen']},
           {'name': 'Filter',
            'encoders': ['Frequency', 'Resonance', 'Modulation', 'Kbd Track', 'Osc 1', 'Osc 2', 'Noise'],
            'buttons': ['Screen']},
           {'name': 'Envelopes',
            'encoders': ['F Attack',
                         'F Decay',
                         'F Sustain',
                         'F Release',
                         'L Attack',
                         'L Decay',
                         'L Sustain',
                         'L Release'],
            'buttons': ['Screen']},
           {'name': 'LFO/Freq Mod',
            'encoders': ['LFO Rate', 'LFO Wave', 'LFO Sync', 'FM Depth', 'FM Osc 1', 'FM Osc 2', 'FM Filter'],
            'buttons': ['Screen']},
           {'name': 'PW Mod/Control',
            'encoders': ['PWM Depth',
                         'PWM Osc 1',
                         'PWM Osc 2',
                         'Portamento',
                         'Unison',
                         'Hold',
                         'Chord',
                         'Voices'],
            'buttons': ['Screen']},
           {'name': 'Levers/Output',
            'encoders': ['Mod Lever', 'Bend', 'Osc2 Only', 'Transpose', 'Pan Spread', 'Tune', 'Volume'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'sync and x-mod',
               'text': 'Sync locks osc 2 to osc 1: turn Osc 1 off in the Filter bank and sweep Osc2 Freq. '
                       'X-Mod gives bell and ring-mod sounds.'},
              {'title': 'levers',
               'text': 'Touch strip = pitch lever; mod wheel or **Mod Lever** adds vibrato; a sustain pedal '
                       'sets both releases to their longest, like the OB-X Sustain footswitch.'}],
 'gotchas': ['Presets leave Hold, Chord, the lever settings, Transpose, Tune, Volume, LFO Sync, Voices and '
             'Pan Spread as you set them.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ["OB-X owner's manual (archive.org), OB-X service manual 1979 (comparison in `OB-X "
                        'MANUALS vs TOPANGA.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'recanati',
 'name': 'Recanati',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3', 'based on': 'EKO Ekosynth (1978)', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Recanati Device',
 'tagline': 'An Ekosynth-style monosynth: one oscillator, a 4-pole filter, two ADSRs and a fast modulating '
            'oscillator for vibrato, wah and tremolo.',
 'blurb': "Built from EKO's 1978 schematic (drawing 788, five sheets) and Simon's panel photos. With no "
          "owner's manual, some figures are mine (listed in `EKO SCHEMATIC vs RECANATI.md`). Single trigger "
          'with note memory, so the release sounds at the right pitch.',
 'quickstart': ['Drop `Recanati v0.3.amxd` on a MIDI track.',
                'Turn up **Amount VCA**: at 0 you hear nothing.',
                'Try the Growle preset (fast modulating oscillator).'],
 'banks': [{'name': 'Audio Osc',
            'encoders': ['Pitch', 'Footage', 'Waveform', 'Duty', 'Port Speed', 'Portamento', 'Bend'],
            'buttons': ['Screen']},
           {'name': 'Filter/Noise',
            'encoders': ['Cutoff',
                         'Resonance',
                         'Keyb Ctrl',
                         'Amount VCF',
                         'Noise Vol',
                         'Noise',
                         'White/Pink'],
            'buttons': ['Screen']},
           {'name': 'Envelopes',
            'encoders': ['F Attack',
                         'F Decay',
                         'F Sustain',
                         'F Release',
                         'A Attack',
                         'A Decay',
                         'A Sustain',
                         'A Release'],
            'buttons': ['Screen']},
           {'name': 'Mod Osc/Vibrato',
            'encoders': ['Mod Freq', 'Mod Wave', 'LFO Sync', 'Vib Amount', 'Vibrato', 'Vib Delay'],
            'buttons': ['Screen']},
           {'name': 'Wah/Trem/Out',
            'encoders': ['Wah Amount', 'Wah Wah', 'Trem Amount', 'Tremolo', 'Amount VCA', 'Volume'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'modulating oscillator',
               'text': 'One oscillator, three jobs: **Vibrato** (pitch), **Wah Wah** (filter), **Tremolo** '
                       '(level), each with its own switch and amount. It runs about 3.5-77 Hz (my reading), '
                       'so use LFO Sync for slow sweeps. Vibrato Delay fades it in over about a second.'}],
 'gotchas': ["The web's Ekosynth spec pages mostly describe the later P15, a different machine; they weren't "
             'used.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ["EKO Ekosynth schematic, drawing 788 (1978); Simon's panel photos.",
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'belaya',
 'name': 'Belaya',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3', 'based on': 'Formanta Polivoks', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Belaya Device',
 'tagline': 'A Polivoks-style duophonic synth: two generators, a harsh 2-pole LP/BP filter and repeating '
            'envelopes.',
 'blurb': "Built from Simon's scans of the Russian Polivoks manual, the Polivoks schematics (filter board "
          "U4, modulator board U7) and Sound On Sound's 2010 retro review. The filter is two op-amp "
          'integrators, 12 dB/octave LP or BP, and overdrives harshly when the mixer is pushed.',
 'quickstart': ['Drop `Belaya v0.3.amxd` on a MIDI track.',
                '**Voices** 2-Voice: generator I plays the lowest key held, generator II the highest (my '
                'reading).',
                "Set an envelope's **Mode** to Repeat and give filter and amp different times for "
                'cross-rhythms (Polyrhythm preset).'],
 'banks': [{'name': 'Modulator/Master',
            'encoders': ['Mod Rate', 'Mod Mode', 'LFO Sync', 'Glide', 'Voices', 'Tune', 'Volume', 'Bend'],
            'buttons': ['Screen']},
           {'name': 'Generators',
            'encoders': ['Range I',
                         'Wave I',
                         'Mod I',
                         'Gen II FM',
                         'Range II',
                         'Wave II',
                         'Mod II',
                         'Detune'],
            'buttons': ['Screen']},
           {'name': 'Mixer/Filter',
            'encoders': ['Gen I', 'Gen II', 'Noise', 'Cutoff', 'Resonance', 'LP/BP', 'Filt Mod', 'Filt Env'],
            'buttons': ['Screen']},
           {'name': 'Filter Env',
            'encoders': ['F Attack', 'F Decay', 'F Sustain', 'F Release', 'F Mode', 'Key Track'],
            'buttons': ['Screen']},
           {'name': 'Amplifier',
            'encoders': ['A Attack', 'A Decay', 'A Sustain', 'A Release', 'A Mode', 'Amp Mod', 'Gate On'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'gate on',
               'text': 'Makes it sound with no key: generators stay on the last note and the envelopes run, '
                       'so Repeat keeps pulsing.'},
              {'title': 'gen ii fm',
               'text': "Generator II bends generator I's pitch: low for a wobble, high for a clang."}],
 'gotchas': ['Manual pages 6 and 12-13 (filter and amp text, panel picture) were missing, so those figures '
             'are mine.',
             "`panel_lat.webp` is Cherry Audio's Duovox, not the original panel."],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Polivoks manual scans (Russian), Polivoks schematics, Sound On Sound July 2010 '
                        '(comparison in `POLIVOKS DOCS vs BELAYA.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'kachkanar',
 'name': 'Kachkanar',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3', 'based on': 'Formanta EMS-01', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Kachkanar Device',
 'tagline': 'An EMS-01-style mono synth plus a divide-down organ and a shared phaser, on one Push keyboard.',
 'blurb': 'Built from the 21 Russian EMS-01 schematic sheets, with ranges from the Museum of Soviet Synths '
          'text. The synth has a Polivoks-type 2-pole LP/BP filter; the organ is divide-down with six '
          'timbres (Harpsichord, Vibraphone, Piano, Organ, Ensemble 1 and 2).',
 'quickstart': ['Drop `Kachkanar v0.3.amxd` on a MIDI track.',
                'Organ bank: **Keyboard** Synth, Organ, Split (organ below the Split point) or Both.',
                'Phaser: **Ph Synth** and **Ph Organ** send each part through the phaser.'],
 'banks': [{'name': 'Modulator',
            'encoders': ['Mod Wave',
                         'Mod Rate',
                         'LFO Sync',
                         'Mod Delay',
                         'Restart',
                         'Portamento',
                         'Porta To',
                         'Tune'],
            'buttons': ['Screen']},
           {'name': 'Generators',
            'encoders': ['G1 Feet', 'G1 Wave', 'G1 FM', 'G1 PWM', 'G2 Feet', 'G2 Wave', 'G2 FM', 'G2 PWM'],
            'buttons': ['Screen']},
           {'name': 'Interval/Mixer',
            'encoders': ['G2 Mode', 'Interval', 'PWM Src', 'Ring Src', 'Gen 1', 'Gen 2', 'Ring', 'Noise'],
            'buttons': ['Screen']},
           {'name': 'Filter',
            'encoders': ['Frequency',
                         'Resonance',
                         'Filt Mod',
                         'Env Amt',
                         'Env Pol',
                         'LP/BP',
                         'Key Track',
                         'Bend'],
            'buttons': ['Screen']},
           {'name': 'Envelopes',
            'encoders': ['F Attack',
                         'F Decay',
                         'F Mode',
                         'A Attack',
                         'A Decay',
                         'A Sustain',
                         'A Release',
                         'A Mode'],
            'buttons': ['Screen']},
           {'name': 'Amp/Phaser',
            'encoders': ['Trigger',
                         'Memory',
                         'Amp Mod',
                         'Synth Vol',
                         'Ph Rate',
                         'Ph Reso',
                         'Ph Synth',
                         'Ph Organ'],
            'buttons': ['Screen']},
           {'name': 'Organ',
            'encoders': ['Keyboard',
                         'Split',
                         'Timbre',
                         'Decay',
                         'Vib Rate',
                         'Vib Depth',
                         'Vib Delay',
                         'Organ Vol'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'trigger = modulator',
               'text': 'Restarts both envelopes on every modulator cycle while a key is held: use it with '
                       'the AD modes for sequencer-like pulses (Mod Trigger Seq).'},
              {'title': 'memory',
               'text': 'Keeps the synth note sounding after you let go, until the next key.'}],
 'gotchas': ['`Formanta EMS-01 Info.pdf` is the manual for a different Formanta organ ("MANUAL"), so it '
             "wasn't used.",
             'Watch CPU with many organ keys held.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Formanta EMS-01 schematic sheets; Museum of Soviet Synths text (comparison in '
                        '`EMS-01 SCHEMATICS vs KACHKANAR.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'haoma',
 'name': 'Haoma',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.4 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.4', 'based on': 'SOMA Lyra-8', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Haoma Device',
 'tagline': 'A Lyra-8-style organismic synth: eight voices played by touching pads, tuned freely by eight '
            'knobs, with a Scale Guide to cling to.',
 'blurb': "Built from SOMA's LYRA-8 User Manual v2.0. The pads are the eight sensors; pitch comes only from "
          'the **Tune** knobs, so any chord or cluster is possible. v0.2 adds the **Scale Guide**: the Tune '
          'knobs glow green near a scale note and light fully within 5 cents of it, with the nearest note '
          'and cents shown on screen. Nothing snaps. No schematics exist, so every Hz, second and dB range '
          'is my own choice.',
 'quickstart': ['Drop `Haoma v0.4.amxd` on a MIDI track.',
                "Set Push's layout to **Sequential, In Key, C Major**: every pad row is sensors 1-8.",
                "Touch pads to open voices; turn **Tune 1-8** to set each voice's pitch.",
                "Guide / Setup bank: **Guide** Off, Live's Scale or Own (then **Key** and **Scale**)."],
 'banks': [{'name': 'Tune',
            'encoders': ['Tune 1', 'Tune 2', 'Tune 3', 'Tune 4', 'Tune 5', 'Tune 6', 'Tune 7', 'Tune 8'],
            'buttons': ['Screen']},
           {'name': 'Guide / Setup',
            'encoders': ['Guide', 'Key', 'Scale', 'Touch', 'Pad Map', 'Hold Gate'],
            'buttons': ['Screen']},
           {'name': 'Sharp / Mod',
            'encoders': ['Sharp 1-2',
                         'Sharp 3-4',
                         'Sharp 5-6',
                         'Sharp 7-8',
                         'Mod 1-2',
                         'Mod 3-4',
                         'Mod 5-6',
                         'Mod 7-8'],
            'buttons': ['Screen']},
           {'name': 'Fast / Source',
            'encoders': ['Fast 1-2',
                         'Fast 3-4',
                         'Fast 5-6',
                         'Fast 7-8',
                         'Src 1-2',
                         'Src 3-4',
                         'Src 5-6',
                         'Src 7-8'],
            'buttons': ['Screen']},
           {'name': 'Hold / Pitch',
            'encoders': ['Hold 1-4', 'Hold 5-8', 'Pitch 1-4', 'Pitch 5-8', 'Vibrato', 'Total FB', 'FM Loop'],
            'buttons': ['Screen']},
           {'name': 'LFO / Drive',
            'encoders': ['Freq A', 'Freq B', 'Or/And', 'Link', 'Drive', 'Drive Mix', 'Volume', 'Noise'],
            'buttons': ['Screen']},
           {'name': 'Mod Delay',
            'encoders': ['Time 1', 'Time 2', 'Mod 1', 'Mod 2', 'Self/LFO', 'Tri/Sq', 'FB', 'Mix'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'touch',
               'text': 'Velocity is how hard you touch: a light touch opens the envelope only partly and '
                       'more slowly. Push 3 pressure changes it while held. **Touch** sets how much velocity '
                       'matters.'},
              {'title': 'hold and fast',
               'text': "**Hold** brings a group in without touching (about 2 o'clock to start). **Fast** "
                       'switches a pair to the quick envelope.'},
              {'title': 'modulation',
               'text': 'FM One Loop runs 12 > 34 > 56 > 78 > 12 (my reading of the manual). The Hyper LFO '
                       '(Freq A/B, Or/And, Link) and the Mod Delay can modulate voices and the delay.'}],
 'gotchas': ["Push 3 encoders have no LEDs, so the guide's glow is drawn on the Push screen.",
             'Presets leave Touch, Pad Map, Hold Gate and the guide settings alone.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['SOMA LYRA-8 User Manual v2.0; 2024 student quick-start report (only where it '
                        'agrees); Sound On Sound review 2017 (comparison in `LYRA-8 MANUAL vs HAOMA.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'dartford',
 'name': 'Dartford',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3',
           'based on': 'Vox Continental (V301E)',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Dartford Device',
 'tagline': 'A 60s British combo organ, Continental-style: six drawbars, vibrato and swell, fully '
            'polyphonic.',
 'blurb': 'Built from the JMI service drawings: generator and divider board, key wiring chart, drawbar, tone '
          'filter, pre-amp, swell and vibrato. The drawbar steps, the two tone paths and the swell range '
          'come from the component values.',
 'quickstart': ['Drop `Dartford v0.3.amxd` on a MIDI track.',
                'Pull out drawbars in the Drawbars bank; 49 keys from C, MIDI 36 = bottom key (Octave moves '
                'it).',
                'CC 64 holds keys, CC 11 is the swell pedal.'],
 'banks': [{'name': 'Drawbars',
            'encoders': ["16'", "8'", "4'", 'IV', '~ Soft', 'M Reed', 'Vibrato', 'Swell'],
            'buttons': ['Screen']},
           {'name': 'Inside',
            'encoders': ['Vib Rate', 'Vib Depth', 'Contacts', 'Gen Tone', 'Octave', 'Tune', 'Volume'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'iv drawbar',
               'text': "The 1 3/5' part of IV stops at key 44 and the 1' part at key 37, as on the original "
                       'wiring.'}],
 'gotchas': ["All 85 generator outputs run all the time, so it's heavier than the monos."],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['JMI Vox Continental V301E service drawings (comparison in `CONTINENTAL DRAWINGS vs '
                        'DARTFORD.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'camerano',
 'name': 'Camerano',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3',
           'based on': 'Farfisa Professional 222',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Camerano Device',
 'tagline': 'A late-60s Italian combo organ, Professional 222-style: Flute, Clarinet, Sharp and Percussion '
            'tabs, Sustain voices and vibrato.',
 'blurb': 'Built from the Professional 222 service manual: footages, key groups, filter frequencies, '
          "breakback, the 16' solo divider and the clarinet, sharp and kinura networks come from its "
          'drawings. 61 keys, fully polyphonic.',
 'quickstart': ['Drop `Camerano v0.3.amxd` on a MIDI track.',
                'Flute, Clarinet and Percussion banks are the tab rows; set their levels in Volumes.',
                'CC 64 holds keys, CC 11 is the swell pedal.'],
 'banks': [{'name': 'Flute',
            'encoders': ["16'", "8'", "5 1/3'", "4'", "2 2/3'", "2'", "1 3/5'", "1 1/3'"],
            'buttons': ['Screen']},
           {'name': 'Clarinet',
            'encoders': ["16'", "8'", "5 1/3'", "4'", "#2 2/3'", "#2'", "#1 3/5'", "#1 1/3'"],
            'buttons': ['Screen']},
           {'name': 'Percussion',
            'encoders': ["16'", "8'", "5 1/3'", "4'", "2 2/3'", "2'", "1 3/5'", "1 1/3'"],
            'buttons': ['Screen']},
           {'name': 'Perc+Sustain',
            'encoders': ['P Length',
                         'P Trigger',
                         'P Bass X',
                         'P Treb X',
                         'Celesta',
                         'Harpsi',
                         'Kinura',
                         'S Length'],
            'buttons': ['Screen']},
           {'name': 'Volumes',
            'encoders': ['Flute Vol',
                         'Clar Vol',
                         'Perc Vol',
                         'Sust Vol',
                         'S Bass X',
                         'S Treb X',
                         'Swell',
                         'Volume'],
            'buttons': ['Screen']},
           {'name': 'Vibrato',
            'encoders': ['Vibrato',
                         'Fast',
                         'Heavy',
                         'Vib Flute',
                         'Vib Clar',
                         'Vib Sust',
                         'Slow Rate',
                         'Fast Rate'],
            'buttons': ['Screen']},
           {'name': 'Inside',
            'encoders': ['Filter Q', 'Contacts', 'S Short', 'S Long', 'Light', 'Heavy D', 'Octave', 'Tune'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': "16' bottom octave",
               'text': "The lowest 12 keys' 16' comes from one extra divider, so it plays one note at a time "
                       '(the lowest held), as on the original.'}],
 'gotchas': ['84 generators plus 29 flute filters: about twice as heavy as Dartford.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Farfisa Professional 222 service manual (comparison in `PROFESSIONAL 222 MANUAL vs '
                        'CAMERANO.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'eindhoven',
 'name': 'Eindhoven',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3',
           'based on': 'Philips Philicorda GM751',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Eindhoven Device',
 'tagline': 'A mid-60s Dutch home organ, Philicorda-style: three couplers, five VOX colours, split bass or '
            'chord keys, and side-channel reverb.',
 'blurb': 'Built from the Philicorda GM751 user manual and Philips service manual: sawtooth generators, '
          'couplers, the five VOX filter networks, the bass filter, the 17-key split and chord table, and '
          'the reverb.',
 'quickstart': ['Drop `Eindhoven v0.3.amxd` on a MIDI track.',
                "Press a coupler (8', 4', 2') and a VOX colour; a coupler must be on for I, II, IV and V to "
                'sound.',
                'Knobs bank: **Keyboard** Full, Split (17 bass keys) or Chords.'],
 'banks': [{'name': 'Tabs',
            'encoders': ["8'", "4'", "2'", 'Vox I', 'Vox II', 'Vox III', 'Vox IV', 'Vox V'],
            'buttons': ['Screen']},
           {'name': 'Knobs',
            'encoders': ['Vibrato',
                         'Vib Depth',
                         'Reverb',
                         'Rev Level',
                         'Keyboard',
                         'Balance',
                         'Org Vol',
                         'Swell'],
            'buttons': ['Screen']},
           {'name': 'Inside',
            'encoders': ['Vib Rate',
                         'Vib Max',
                         'Rev Time',
                         'Rev Out',
                         'Contacts',
                         'Octave',
                         'Tune',
                         'Volume'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'chords',
               'text': 'Each of the lowest 17 keys plays a whole chord: C, A7, Dm, Eb, Em, F, D, G, E7, Am, '
                       'Bb, G7, Cm, C#dim, Gm, F7, C7.'},
              {'title': 'reverb',
               'text': 'As on the organ, dry comes out left and reverb right. Inside > **Rev Out** Both '
                       'mixes them into both channels.'}],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Philicorda GM751 user manual, Philips 22GM751 service manual (comparison in '
                        '`PHILICORDA MANUALS vs EINDHOVEN.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'aspio',
 'name': 'Aspio',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3',
           'based on': 'Farfisa Compact Deluxe',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Aspio Device',
 'tagline': 'A Compact Deluxe-style combo organ: bass manual, voice tabs, Multi-Tone Booster, percussion, '
            'vibrato and reverb.',
 'blurb': 'Built from Farfisa drawing SM/70 (five sheets). The Compact **Duo** operating manual was used '
          "only where the Deluxe's tab rail matches. 61 keys: the lowest 12 are always bass, and **Grey "
          'Keys** gives the next 12 to the bass or the treble.',
 'quickstart': ['Drop `Aspio v0.3.amxd` on a MIDI track.',
                'Key 0 is C1 (MIDI 36); Octave moves it ±2 octaves.',
                'Voices bank for the tabs; **MT Booster** and the knee lever in 2 2/3 + Booster and '
                'Effects.'],
 'banks': [{'name': 'Voices',
            'encoders': ['Bass 16', 'Str 16', 'Flute 8', 'Oboe 8', 'Trump 8', 'Str 8', 'Flute 4', 'Str 4'],
            'buttons': ['Screen']},
           {'name': '2 2/3 + Booster',
            'encoders': ['2 2/3',
                         'Brilliant',
                         'MT Booster',
                         'All Boost',
                         'Boost 16',
                         'Boost 8',
                         'Boost 4',
                         'Boost 2 2/3'],
            'buttons': ['Screen']},
           {'name': 'Effects',
            'encoders': ['Knee Lever',
                         'Perc Treb',
                         'Vibrato',
                         'Light/Heavy',
                         'Slow/Fast',
                         'Reverb',
                         'Med/Long',
                         'Swell'],
            'buttons': ['Screen']},
           {'name': 'Bass',
            'encoders': ['Grey Keys',
                         'Soft/Sharp',
                         'Perc Bass',
                         'Long/Short',
                         'Bass Vol',
                         'Brush',
                         'Drum',
                         'FX Keys'],
            'buttons': ['Screen']},
           {'name': 'Master', 'encoders': ['Volume', 'Tune', 'Octave', 'Click'], 'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'bass',
               'text': "The bass sounds an octave below the key (16'; my reading). **FX Keys** chooses which "
                       'bass keys trigger the brush and drum.'}],
 'gotchas': ['Watch CPU with many keys held.', 'Mono out.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Farfisa SM/70 schematic; Compact Duo operating manual; combo-organ.com; The Met '
                        '(comparison in `COMPACT DELUXE SCHEMATIC vs ASPIO.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'meije',
 'name': 'Meije',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3', 'based on': 'Eminent 310 Unique', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Meije Device',
 'tagline': 'An Eminent 310-style organ: upper and lower manuals, pedal, sustain voices, strings ensemble '
            'and the Orbitone.',
 'blurb': 'Two manuals, a 13-note-style pedal, solo and sustain voices, a strings ensemble and the Orbitone '
          'chorus/tremolo, all from one Push keyboard. All gen~, no samples.',
 'quickstart': ['Drop `Meije v0.3.amxd` on a MIDI track.',
                'Lower bank: **Keyboard** Upper, Split, Split+Ped or Pedal Keys; **Split** point default C3.',
                'CC 64 holds keys, CC 11 is the swell pedal.'],
 'banks': [{'name': 'Upper',
            'encoders': ['Tibia 16',
                         'Diap 16',
                         'Tibia 8',
                         'Princ 8',
                         'Salic 8',
                         'Tibia 4',
                         'Octave 4',
                         'String 4'],
            'buttons': ['Screen']},
           {'name': 'Solos',
            'encoders': ['Trumpet',
                         'Oboe',
                         'Fr Horn',
                         'Acc Solo',
                         'Perc',
                         'Perc Len',
                         'Vibrato',
                         'Vib Depth'],
            'buttons': ['Screen']},
           {'name': 'Lower',
            'encoders': ['L Tibia 8',
                         'L Diap 8',
                         'L Str 8',
                         'L Tibia 4',
                         'L Oct 4',
                         'Balance',
                         'Keyboard',
                         'Split'],
            'buttons': ['Screen']},
           {'name': 'Pedal',
            'encoders': ['P Diap 16',
                         'Subbass',
                         'Bourdon 8',
                         'Gedeckt 8',
                         'Ped Sust',
                         'Acc Ped',
                         'Ped Vol',
                         'Octave'],
            'buttons': ['Screen']},
           {'name': 'Sustain',
            'encoders': ['Vib Harp',
                         'Celesta',
                         'Sus Str',
                         'Glock',
                         'Org Harp',
                         'Sus To',
                         'Acc Sus',
                         'Sus Len'],
            'buttons': ['Screen']},
           {'name': 'Strings',
            'encoders': ['Str Up 8',
                         'Str Up 4',
                         'Up Sust',
                         'Princ>Ens',
                         'Str Lo 8',
                         'Str Lo 4',
                         'Lo Sust',
                         'Ped>Ens'],
            'buttons': ['Screen']},
           {'name': 'Orbitone',
            'encoders': ['Orbitone',
                         'Orb Mode',
                         'Orb Upper',
                         'Orb Lower',
                         'Orb Tibia',
                         'Orb Sust',
                         'Ens Vol',
                         'Timbre'],
            'buttons': ['Screen']},
           {'name': 'Output',
            'encoders': ['Reverb', 'Rev Time', 'Width', 'Ens Depth', 'Swell', 'Contacts', 'Tune', 'Volume'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'pedal',
               'text': 'Plays the pitch class of the key, C to B, like the 13-note pedalboard; mono, lowest '
                       'key wins.'}],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Eminent 310 Unique manuals (comparison in `EMINENT 310 MANUALS vs MEIJE.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'musone',
 'name': 'Musone',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3', 'based on': 'Crumar Multiman', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Musone Device',
 'tagline': 'A Multiman-style string machine: Cello and Violin through an ensemble, filtered Brass, Piano '
            'and Clavichord, and a left-hand bass.',
 'blurb': 'Built from the 1975 Multiman schematic set. 61 keys F to F, split into an **A** half and a **B** '
          'half, with a volume per half for every section, so cello can sit left and violin right.',
 'quickstart': ['Drop `Musone v0.3.amxd` on a MIDI track.',
                'Set **Split** (Piano + Bass bank, default C3).',
                'Turn **Bass** on: the lowest key held in the A half also plays a bass note.'],
 'banks': [{'name': 'Strings',
            'encoders': ['Cello',
                         'Violin',
                         'Cello A',
                         'Cello B',
                         'Violin A',
                         'Violin B',
                         'Sus Len',
                         'Ens Depth'],
            'buttons': ['Screen']},
           {'name': 'Brass',
            'encoders': ['Brass A',
                         'Brass B',
                         'Brass Vol A',
                         'Brass Vol B',
                         'Attack',
                         'Decay',
                         'Emphasis',
                         'Contour'],
            'buttons': ['Screen']},
           {'name': 'Piano + Bass',
            'encoders': ['Piano', 'Clavich', 'Piano A', 'Piano B', 'Sus Piano', 'Split', 'Bass', 'Bass Vol'],
            'buttons': ['Screen']},
           {'name': 'Vibrato + Out',
            'encoders': ['Vibrato', 'Vib Speed', 'Vib Depth', 'Master', 'Swell', 'Tune', 'Octave', 'Volume'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'bass',
               'text': 'The Multiman used a 13-note pedalboard; Push has none, so the left-hand bass is my '
                       'stand-in.'}],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Crumar Multiman 1975 schematics, Multiman-S service manual (comparison in `CRUMAR '
                        'MULTIMAN SCHEMATICS vs MUSONE.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'prospect',
 'name': 'Prospect',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.1b · not yet tried in Live or on Push (v0.1b fixes a blank Push screen)',
 'facts': {'version': '0.1b', 'based on': 'Lexicon 224 reverb', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Prospect Device',
 'tagline': "A Lexicon 224-style stereo reverb: ten programs, split bass/mid decay, preechoes and the 224's "
            'converters.',
 'blurb': "The controls, signal flow, program behaviour and the 224's converters come from the manuals. "
          "Lexicon's algorithms were ROM software and never published, so the reverb network itself is my "
          'own design.',
 'quickstart': ['Drop `Prospect v0.1.amxd` on an audio track or a return.',
                'On a return set **Mix** to 100 %, as the 224 was meant to be used; on a track it starts at '
                '35 %.',
                'Pick a **Program** and set Bass and Mid decay.'],
 'banks': [{'name': 'Reverb',
            'encoders': ['Program', 'Bass', 'Mid', 'Crossover', 'Treble', 'Depth', 'Pre-Delay', 'Mix'],
            'buttons': ['Screen']},
           {'name': 'Space',
            'encoders': ['Diffusion',
                         'Definition',
                         'Chorus',
                         'HF Bandw',
                         'Size',
                         'Mode Enh',
                         '224 Conv',
                         'Width'],
            'buttons': ['Screen']},
           {'name': 'Dynamic',
            'encoders': ['Dyn Decay', 'Bass Stop', 'Mid Stop', 'Gate', 'Infinite', 'In Trim', 'Volume'],
            'buttons': ['Screen']},
           {'name': 'Preechoes',
            'encoders': ['Level 1 L>A',
                         'Level 2 R>C',
                         'Level 3 R>A',
                         'Level 4 L>C',
                         'Delay 1',
                         'Delay 2',
                         'Delay 3',
                         'Delay 4'],
            'buttons': ['Screen']},
           {'name': 'Presets',
            'encoders': ['Preset'],
            'buttons': ['Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'programs',
               'text': 'Concert Hall, Bright Hall, Dark Hall, Room, Small Room, Chamber, Rich Chamber, '
                       'Plate, Small Plate, CD Plate (224X names). On Chamber and Plate programs **Depth** '
                       'becomes Attack.'},
              {'title': 'preechoes',
               'text': 'Four early reflections, each with a level and a delay (0-188 ms).'}],
 'gotchas': ["The reverb algorithm is mine, not Lexicon's."],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ["Lexicon 224 owner's manual, 224X/LARC manual, schematics and service manual "
                        '(comparison in `LEXICON 224 MANUALS vs PROSPECT.md`).',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'pollen',
 'name': 'Pollen',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.1c · confirmed in Live and on Push 3 standalone (24 Nov 2026)',
 'facts': {'version': '0.1c',
           'based on': 'original (granular; Sample Grab method)',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Pollen Device',
 'tagline': 'A 6-voice granular instrument that loads its sample from a Simpler, so new samples work on Push '
            'standalone.',
 'blurb': "Lives in an Instrument Rack beside a muted Simpler that only holds the sample: swap the Simpler's "
          'sample on Push and Pollen loads it (WAV or AIFF). Pads play pitch (C3 = original pitch) or 64 '
          'start positions, and MPE pressure, slide and bend shape the grains.',
 'quickstart': ['Build the rack on the Mac: chain 1 a muted Simpler, chain 2 Pollen.',
                'Send it to Push inside a Set (Collect All and Save), not as a rack preset.',
                "Browse a sample into the Simpler; press **Grab** if it doesn't load by itself."],
 'banks': [{'name': 'Grains',
            'encoders': ['Position', 'Scan', 'Size', 'Density', 'Spray', 'Pitch Spr', 'Stereo', 'Shape'],
            'buttons': ['Pads', 'Grab', 'Screen']},
           {'name': 'Voice',
            'encoders': ['Attack', 'Release', 'Transpose', 'Reverse', 'Filter', 'Reso', 'Volume', 'Pads'],
            'buttons': ['Pads', 'Grab', 'Screen']},
           {'name': 'Sample',
            'encoders': ['Status', 'Length', 'Start', 'End'],
            'buttons': ['Pads', 'Grab', 'Screen'],
            'note': '**Screen** is the button above the display in every bank: it switches between the '
                    "device's own picture and Push's normal view."}],
 'workflow': [{'title': 'pads',
               'text': '**Pads** Pitch is chromatic; Position makes the 64 pads 64 start points, a granular '
                       'slicer.'},
              {'title': 'mpe',
               'text': 'Pressure swells level and grain size, slide (CC 74) moves position, bend is pitch '
                       '(Pitch mode) or position (Position mode).'}],
 'gotchas': ["MP3 doesn't load into buffer~ on Push standalone: use WAV or AIFF.",
             'A rack preset (.adg) only links to the .amxd by its Mac path, so send it as a Set.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Design agreed with Simon 24 Nov 2026.',
                        "Original name not used. Figures the sources don't give are my own and are marked in "
                        'the comparison file in the device folder.']}]})

ITEMS.append({'slug': 'fx-dice',
 'name': 'FX Dice',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.2 · confirmed in use by Simon (9 Dec 2026)',
 'facts': {'version': '0.2', 'based on': 'original (random effect switcher)', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'FX Dice Device',
 'tagline': 'Keeps one effect on at a time, picked at random, in time with the beat or at a rate in Hz.',
 'blurb': 'Put it after the effects on a track and it switches exactly one of them on and the rest off, '
          'every 1/2 note by default (Dry can make "all off" one of the choices). Everything can be set up '
          'on Push 3 standalone: no Rack, chains or macro mapping needed. Two more modes drive the chains of '
          'an Audio Effect Rack or the macro variations of a Rack.',
 'quickstart': ['On a MIDI track put the instrument, then the effects to choose from (e.g. Reverb, Echo, Redux).',
                'Add `FX Dice v0.2.amxd` after them. Anything after FX Dice (a Limiter, say) is left alone.',
                'Press Play: every 1/2 note one effect is on and the others off.',
                'Want two settings of the same effect? Add that effect twice.'],
 'banks': [{'name': 'FX Dice',
            'encoders': ['On', 'Mode', 'Rate', 'Hz', 'Chance', 'Dry', 'No Repeat', 'Range'],
            'buttons': ['Roll', 'Sync', 'Screen'],
            'note': '**Roll** (button 2) picks a new one now, **Sync** (button 3) switches Beat / Hz timing, '
                    "**Screen** (button 8) switches between the device's own picture and Push's normal view."}],
 'workflow': [{'title': 'modes',
               'text': '**Devices**: the audio effects to the left of FX Dice, back to the instrument (or the '
                       'nearest **Range** 1-16), switched with their on/off buttons. **Chains**: put it after an '
                       'Audio Effect Rack; every chain is muted except the picked one (build that Rack on the '
                       'Mac). **Variations**: put it inside a Rack; it recalls a random macro variation '
                       '(variations can be made on Push: jog wheel > Add Variation).'},
              {'title': 'timing',
               'text': '**Rate** in note values: 1/32, 1/16, 1/8, 1/4 (one beat), 1/2, then 1, 2, 4, 8 bars. '
                       'With **Sync** on Hz, **Hz** sets 0.05-20 changes a second, not locked to the grid. '
                       'Both only run while the transport plays.'},
              {'title': 'chance and repeats',
               'text': '**Chance** is how likely a change is at each step. **No Repeat** never picks the same '
                       'one twice in a row. **Dry** adds "all off" as a choice.'},
              {'title': 'push 3 screen',
               'text': 'A tile per choice (effect, chain or variation), the current one lit in the track colour, '
                       'and a bar counting down to the next change.'},
              {'title': 'presets on push',
               'text': 'Group the instrument, effects and FX Dice into a Rack on Push and save the Rack preset '
                       '(hold Save + the upper display button).'}],
 'gotchas': ['Switching an effect off cuts its tail (a reverb stops dead), the same as switching chains.',
             "If an effect's on/off switch is mapped to a Macro, FX Dice can't move it and says so on its face.",
             'Very fast Hz rates make many Live API calls a second; turn Hz down if Push stutters.'],
 'sections': [{'label': 'sources',
               'type': 'plain',
               'data': ['Idea and setup from Simon (9 Dec 2026); Live Object Model (Chain mute, Device On, '
                        'RackDevice variations) from the Cycling 74 LOM reference.',
                        'v0.1 had Rate 1/16 to 8 bars only; v0.2 adds 1/32, 1/4, 1/2 and the Hz switch.']}]})

# Appended to max-for-live/site_data.py on 9 Dec 2026: Allele, Athanor, Cyclostyle (Make Noise-style set).
# Banks taken from the built .amxd parameterbanks; text from each device's READ ME.

ITEMS.append({'slug': 'allele',
 'name': 'Allele',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.1 · built 9 Dec 2026, tried in Live by Simon; Save Reel on Push untested',
 'facts': {'version': '0.1', 'based on': 'Make Noise Morphagene (manual, firmware to MG203)', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Allele Device',
 'tagline': 'A Morphagene-style tape and microsound recorder: record, cut into splices, play back as genes.',
 'blurb': 'An audio effect that records what comes into it (or takes a sample from a Simpler before it), cuts the '
          'recording into splices, and plays them back as genes: windows that can be tiny, overlapped, pitched, '
          'reversed, spread across the stereo field and stacked into chords. Reels up to about 2:55, up to 300 '
          'splices. The name, screen and extras are mine; `MORPHAGENE MANUAL vs ALLELE.md` says what follows the manual.',
 'quickstart': ['On a MIDI track add a Simpler, load a WAV or AIFF (not MP3), then add `Allele v0.1.amxd` after it. '
                'The sample becomes splice 1. Turn the Simpler down.',
                'Turn up **Gene Size**, move **Vari-Speed** (middle = stopped, ±50 = normal speed, left = backwards), raise **Morph**.',
                'Press **Splice** a few times while it plays, then turn **Pads** on and tap between splices.',
                'To record live sound instead: an audio track (Ext. In, monitoring **In**), press **Rec New**, play, press it again.'],
 'banks': [{'name': 'Gene', 'encoders': ['Organize', 'Slide', 'Gene Size', 'Vari-Speed', 'Morph', 'S.O.S.', 'Clock', 'Volume'],
            'buttons': ['Rec', 'Rec New', 'Splice', 'Shift', 'Play', 'Pads', 'Screen']},
           {'name': 'Modulate', 'encoders': ['Wander Rate', 'Wander Shape', 'Wander > Slide', 'Wander > Gene', 'Wander > Speed',
                                             'Wander > Morph', 'Wander > Organize', 'Follow > Slide'],
            'buttons': ['Rec', 'Rec New', 'Splice', 'Shift', 'Play', 'Pads', 'Screen']},
           {'name': 'Reel', 'encoders': ['Input Gain', 'Play Mode', 'Organize Mode', 'Gene Window', 'Record Source', 'Chord 2', 'Chord 3', 'Chord 4'],
            'buttons': ['Del Marker', 'Clear Markers', 'Del Audio', 'Clear Reel', 'Save Reel', 'Grab', 'Screen'],
            'note': 'Clear Markers, Del Audio and Clear Reel need pressing twice.'},
           {'name': 'Status', 'encoders': ['Source', 'Saved'],
            'buttons': ['Del Marker', 'Clear Markers', 'Del Audio', 'Clear Reel', 'Save Reel', 'Grab', 'Screen']},
           {'name': 'Presets', 'encoders': ['Preset'],
            'buttons': ['Rec', 'Rec New', 'Splice', 'Shift', 'Play', 'Pads', 'Screen'],
            'note': '18 presets.'}],
 'controls': [{'title': 'Gene', 'rows': [
     ['Organize', 'splices', 'Picks the next splice; the change waits for the current gene to end (Org Mode Now jumps at once).'],
     ['Slide', '0 - 100 %', 'Moves the gene start through the splice.'],
     ['Gene Size', '0 - 100 %', '0 = the whole splice; up = shorter genes, down to a few ms. A time, so speed does not change it.'],
     ['Vari-Speed', 'bipolar', 'Middle stopped, right forward, left backward; ±50 = 1/1; far right +12 st, far left -26 st.'],
     ['Morph', '0 - 100 %', 'Gaps, then seamless (~12 %), then 2-3 overlapping genes, stereo spread, and above 75 % a 4th gene pitched into a chord.'],
     ['S.O.S.', '0 - 100 %', 'Live input (0) to reel (100). Recording writes this blend: sound-on-sound.'],
     ['Clock', 'Off / note values', 'Follows Live\'s tempo. Morph ≤ 40 %: each tick restarts the gene; above: time stretch to one clock period.']]}],
 'workflow': [{'title': 'record types',
               'text': '**Rec** overdubs the current splice while it loops (Time Lag Accumulation). **Rec New** records a new '
                       'splice at the end of the reel. With Clock on, both start on the next tick.'},
              {'title': 'pads',
               'text': 'With **Pads** on the 64 pads are splices (top-left = 1). Green playing, white next, red recording, '
                       'two blues for the rest. Only while Allele is the device in view.'},
              {'title': 'saving',
               'text': '**Save Reel** writes `Allele Reel <date time>.wav` beside the Simpler\'s sample; the Set keeps the path '
                       'and markers and reloads them. Check Status > Saved (Saved / Failed).'}],
 'gotchas': ['MP3 samples do not load on Push standalone; use WAV or AIFF.',
             'Without Save Reel the recording only lives until the Set is closed.',
             'Whether Push standalone lets a device write a WAV is untested: check Status > Saved.'],
 'sections': [{'label': 'sources', 'type': 'plain',
               'data': ['Make Noise Morphagene manual (makenoisemusic.com, firmware to MG203).',
                        'Sample loading from a Simpler: the sample-source kit (confirmed on Push standalone 24 Nov 2026).']}]})

ITEMS.append({'slug': 'athanor',
 'name': 'Athanor',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.1b · Push screen confirmed by Simon (9 Dec 2026); sound untested on Push',
 'facts': {'version': '0.1b', 'based on': 'Make Noise Strega (manual, reviews, PT2399 datasheet)', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Athanor Device',
 'tagline': 'A Strega-style alchemy box: its own drones, plus the track\'s audio, worn away in a lo-fi echo.',
 'blurb': 'An audio effect that makes its own tones and also takes in whatever audio the track gives it (the "External '
          'Substance"). Everything passes through a lo-fi, 1-bit style echo with a filter in its loop, where the sound '
          'slowly wears away. Pads become the Strega\'s touch plates. As the Strega manual says, it is not important to '
          'fully understand it. `STREGA MANUAL vs ATHANOR.md` says what is from the sources and what is my reading.',
 'quickstart': ['Put `Athanor v0.1b.amxd` on an empty audio track and turn up **Level**: it plays on its own.',
                'Sweep **Tones**, then set **Blend** full right and bring **Time** down to about 30 % for the "avalanche".',
                'Turn **Pads** on: hold a top-row pad (Bridge) and a third-row pad (Gateway) together to connect them.',
                'As an effect: put it after an instrument or a drum loop and turn up **Ext Constant**.'],
 'banks': [{'name': 'Experiment', 'encoders': ['Time', 'Time Mod', 'Decay', 'Filter', 'Absorb', 'Blend', 'Ext Constant', 'Level'],
            'buttons': ['Pads', 'Hold', 'Gate', '–', '–', '–', 'Screen']},
           {'name': 'Tones', 'encoders': ['Tonic', 'Tonic Fine', 'Tones', 'Tonic Interference', 'Act Constant', 'Act Interference', 'Strength', 'Sub Level'],
            'buttons': ['Pads', 'Hold', 'Gate', '–', '–', '–', 'Screen']},
           {'name': 'Agitate', 'encoders': ['Speed', 'Angle', 'Agit Sync', 'Begin End', 'Filter CV', 'Decay Source', 'Decay CV', 'Touch Depth'],
            'buttons': ['Pads', 'Hold', 'Gate', '–', '–', '–', 'Screen']},
           {'name': 'Patch', 'encoders': ['Act Source', 'Act CV', 'Time Source', 'Time CV', 'Tones Source', 'Tones CV', 'Absorb Source', 'Blend Source'],
            'buttons': ['Pads', 'Hold', 'Gate', '–', '–', '–', 'Screen']},
           {'name': 'Presets', 'encoders': ['Preset'], 'buttons': ['Pads', 'Hold', 'Gate', '–', '–', '–', 'Screen'], 'note': '18 presets.'}],
 'controls': [{'title': 'Experiment', 'rows': [
     ['Time', '20 ms - 3 s', 'Right = shortest (metallic spaces); ~70 % echo; below ~30 % the memory gets coarse and breaks into noise.'],
     ['Time Mod', '0 - 100 %', 'How much the sub harmonics wobble the time: the kick-like rhythms.'],
     ['Decay', '0 - 100 %', 'A handful of repeats up to endless. **Hold** makes it endless.'],
     ['Filter', '0 - 100 %', 'Lowpass in the loop.'],
     ['Absorb', '0 - 100 %', 'Low-pass-gate style darkening after the filter.'],
     ['Blend', '0 - 100 %', 'Tones and input (0) to the results (100).'],
     ['Ext Constant', '0 - 100 %', 'How much of the incoming audio goes into the experiment.']]},
    {'title': 'Patch', 'intro': 'The Strega\'s CV jacks as source menus: Agitation, CV 1 (input level), CV 2 (echo feedback), Sub, Interference, Tones.',
     'rows': [['Act / Time / Tones', 'source + amount', 'Each has a source and an amount.'],
              ['Absorb / Blend Source', 'source', 'Choosing a source turns that knob into the amount, as on the original.']]}],
 'workflow': [{'title': 'pads',
               'text': 'Top row pads 1-5 = **Bridges** (Sub, Interference, Agitation, CV 1, CV 2); third row pads 1-6 = '
                       '**Gateways** (Activate, Tonic, Tones, Time, Filter, Absorb). Hold one of each to connect them; '
                       'press harder for more. Bottom four rows = keys in fourths from the Tonic.'},
              {'title': 'agitation',
               'text': 'Speed from a minute per cycle to 1 kHz, **Angle** leans the shape, **Agit Sync** locks to Live\'s '
                       'tempo. **Begin End**: Free cycles, Keys rises while a key is held, Gate Btn uses the **Gate** button.'}],
 'gotchas': ['v0.1 had a blank Push screen (it used Math.tanh, which Max\'s ES5 js lacks); use v0.1b.',
             'It makes sound with no input: turn Level down if you only want the effect.'],
 'sections': [{'label': 'sources', 'type': 'plain',
               'data': ['Make Noise Strega manual; Sound On Sound and Engadget reviews.',
                        'PT2399 datasheet (sound-au.com): 44K memory, 342 ms at 2 MHz to 31.3 ms at 22 MHz.']}]})

ITEMS.append({'slug': 'cyclostyle',
 'name': 'Cyclostyle',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.1 · built 9 Dec 2026, untested in Live and on Push',
 'facts': {'version': '0.1', 'based on': 'Make Noise Mimeophon (manual, 2019)', 'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Cyclostyle Device',
 'tagline': 'A Mimeophon-style stereo repeater: eight nested Zones from Karplus strings to 42-second loops.',
 'blurb': 'An audio effect with one 44-second stereo memory, read back as repeats in eight nested Zones (the manual\'s '
          'own ranges, 1.3 ms to 41.8 s). Color shapes the repeats each time round, Halo smears them in stereo, Hold '
          'freezes the memory, Flip plays it backwards and the pads pluck it like a string. The name, filters and '
          'modulator are mine; `MIMEOPHON MANUAL vs CYCLOSTYLE.md` says what follows the manual.',
 'quickstart': ['Put `Cyclostyle v0.1.amxd` last on a track and load **Tempo Echo** from the Presets bank.',
                'Move **Zone** for the size of repeats, **Rate** within it (clockwise = shorter), **Repeats** for how many.',
                'Turn **Pads** on: top row = Zones, third row = Flip, Hold, Ping Pong, Pluck; bottom rows = keys.',
                'For a string: Zone 0, the **Karplus String** preset, then play the keys.'],
 'banks': [{'name': 'Repeats', 'encoders': ['Zone', 'Rate', 'Repeats', 'Color', 'Halo', 'Mix', 'Skew', 'MicroRate'],
            'buttons': ['Hold', 'Flip', 'Ping Pong', 'Pads', '–', '–', 'Screen']},
           {'name': 'Modulate', 'encoders': ['Mod Rate', 'Mod Shape', 'Mod Sync', 'Mod > uRate', 'Mod > Rate', 'Mod > Color', 'Mod > Halo', 'Mod > Zone'],
            'buttons': ['Hold', 'Flip', 'Ping Pong', 'Pads', '–', '–', 'Screen']},
           {'name': 'Setup', 'encoders': ['Tempo Sync', 'Input', 'Pluck Level', 'Pluck Tone', 'Key Glide', 'Output'],
            'buttons': ['Hold', 'Flip', 'Ping Pong', 'Pads', '–', '–', 'Screen']},
           {'name': 'Presets', 'encoders': ['Preset'], 'buttons': ['Hold', 'Flip', 'Ping Pong', 'Pads', '–', '–', 'Screen'], 'note': '18 presets.'}],
 'controls': [{'title': 'Zones', 'rows': [
     ['Zone 0', '1.3 - 20.4 ms', 'Karplus strings, flange, phasing.'],
     ['Zone 1', '20.4 - 81.6 ms', 'Chorus, doubling.'],
     ['Zone 2', '81.6 - 326.5 ms', 'Slapback, echo.'],
     ['Zone 3', '163.3 - 653.1 ms', 'Echo.'],
     ['Zone 4', '326.5 ms - 1.306 s', 'Echo.'],
     ['Zone 5', '653.1 ms - 2.612 s', 'Long echo, phrases.'],
     ['Zone 6', '1.306 - 5.225 s', 'Phrases.'],
     ['Zone 7', '2.612 - 41.8 s', 'Loops.']]},
    {'title': 'Repeats bank', 'rows': [
     ['Rate', 'within the Zone', 'Glides with doppler. With Tempo Sync: 13 steps, x2 (left) through 1/1 (middle) to /2 (right).'],
     ['Repeats', '0 - 100 %', 'One repeat to endless; above ~89 % it grows until a soft limiter holds it.'],
     ['Color', '0 - 100 %', 'Dark and driven, warm, clean at 75 % (unity), then thin, then crushed above 85 %. In the loop, so cumulative.'],
     ['Halo', '0 - 100 %', 'Stereo smear; near full it goes round the loop too.'],
     ['Mix', '0 - 100 %', 'Live sound to repeats, equal power.'],
     ['Skew', '±100 %', 'L and R Rates move opposite ways (±1 octave, or ratio steps with Tempo Sync).'],
     ['MicroRate', '±100 %', 'Pitch-style in Zone 0 (±3 octaves), ±5 ms elsewhere: chorus and vibrato.']]}],
 'workflow': [{'title': 'buttons',
               'text': '**Hold** freezes the memory and makes **Repeats** choose where the loop starts. **Flip** plays '
                       'backwards (buzzy "protonic reversal" in Zones 0-1). **Ping Pong** swaps the L/R feedback.'},
              {'title': 'hold trick',
               'text': 'From the manual: play in the small Zones for a while, press Hold, go to Zone 6 or 7 and sweep '
                       'Repeats to explore what built up.'},
              {'title': 'shared echo',
               'text': 'A separate audio track with Input Type = the source track, monitoring In, Cyclostyle with Mix 100 %.'}],
 'gotchas': ['Presets do not change Hold, Flip or Ping Pong (they are buttons).',
             'The memory is empty each time the Set opens.',
             'Repeats needs ~85-90 % for a ringing Karplus string (the Mimeophon\'s curve differs).'],
 'sections': [{'label': 'sources', 'type': 'plain',
               'data': ['Make Noise / soundhack Mimeophon manual (PDF, 2019): Zone table, tempo ratios, Hold, Flip, Patch Corner.']}]})

# Appended to max-for-live/site_data.py on 10 Dec 2026: Ferrous, Breakwater, Mosaic
# (ports of Pung/Schwung modules Sophie, Breakbeat, Amino). Banks taken from the built
# .amxd parameterbanks (Ferrous v0.1b, Breakwater v0.3, Mosaic v0.1h); text from each READ ME.

ITEMS.append({'slug': 'ferrous',
 'name': 'Ferrous',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3', 'based on': 'Sophie 0.6.0, a Pung/Schwung module (MIT, Matt Estela + digisophie)',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Ferrous Device',
 'tagline': 'Metallic FM percussion, one sound per device, made to sit on Drum Rack pads.',
 'blurb': 'A gen~ rebuild of Sophie\'s C sound engine: FM metal percussion with six models (Fuse, Stack, Split, '
          'Shard, Pipe, Boom), a crusher, drive, a multimode filter and a comb "ring". Sophie is one instrument '
          'with 16 pads; Ferrous is one sound per device, so it fits a Drum Rack and Push edits whichever pad is '
          'selected with its normal controls. The **Sound** menu offers Sophie\'s 16 factory pads.',
 'quickstart': ['Drop `Ferrous v0.3.amxd` on a Drum Rack pad (or a MIDI track to try one sound).',
                'Pick a starting point with **Sound** (Sound bank, encoder 8): Kick, Snare, hats, cymbals, bells and so on.',
                'Shape it with **Model**, **Color**, **Metal**, **Feedback**, **Decay** and **Sweep**.',
                'Repeat on other pads to build a kit, then save the Drum Rack and send it to Push with Ferrous.'],
 'banks': [{'name': 'Sound', 'encoders': ['Model', 'Tune', 'Decay', 'Color', 'Metal', 'Feedback', 'Sweep', 'Sound'],
            'buttons': ['–', 'Hit', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Tone', 'encoders': ['Crush', 'Drive', 'Cutoff', 'Resonance', 'Filter Type', 'Level', 'Velocity Sensitivity', 'Key'],
            'buttons': ['–', 'Hit', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Ring', 'encoders': ['Ring Time', 'Ring Feedback', 'Ring Mix', 'Ring Tone', 'Metal Decay', 'Feedback Mode', 'Tail Mode', 'Body'],
            'buttons': ['–', 'Hit', '–', '–', '–', '–', '–', 'Screen'],
            'note': 'Hit (button 2) auditions the sound.'}],
 'controls': [{'title': 'Sound', 'rows': [
     ['Model', 'Fuse / Stack / Split / Shard / Pipe / Boom', 'The FM structure.'],
     ['Color', '0 - 100 %', 'Sets the modulator ratios.'],
     ['Feedback', '0 - 100 %', 'Operator feedback; Feedback Mode (Ring bank) picks Raw or Smooth.'],
     ['Sweep', '0 - 100 %', 'Pitch sweep at the start of each hit.'],
     ['Sound', '16 sounds', 'Loads one of Sophie\'s 16 factory pads (tuned as on Sophie).']]},
    {'title': 'Tone and Ring', 'rows': [
     ['Filter Type', 'LP / HP / Notch / DJ / BP', 'Multimode filter after the crusher and drive.'],
     ['Key', 'Fixed / Follow', 'Fixed (default) plays at its own tuning from any pad; Follow tracks the note, C1 = root.'],
     ['Ring Time / Feedback / Mix / Tone', '', 'A comb filter that rings after the hit.'],
     ['Tail Mode', 'Hit / Live', 'Whether the tail belongs to the hit or keeps running.'],
     ['Body', '0 - 100 %', 'The kick\'s sub thump.']]}],
 'workflow': [{'title': 'kits',
               'text': 'Build the kit in Live: a Drum Rack, Ferrous on each pad, a Sound per pad, then save the rack and '
                       'send it to Push together with Ferrous. Effects can go after a pad\'s Ferrous (that pad only) or '
                       'after the Drum Rack (the whole kit).'},
              {'title': 'push screen',
               'text': 'Header with sound name, model and a hit lamp; operators (ratios + a feedback curl), envelope with '
                       'a playhead after each hit, tone (crush steps, drive curve, filter shape) and the ring echoes. The '
                       'section being edited is lit.'}],
 'gotchas': ['Use v0.1b or later: in v0.1 notes went through the slow js queue, so 16 Ferrous in one rack made hits ~3 s late and Live sluggish.',
             'A Drum Rack preset refers to the .amxd by its path in the User Library: the three Ferrous Kits use v0.1b, so keep that in `_Makers/Claude/1 Devices` on both the Mac and Push.'],
 'sections': [{'label': 'sources', 'type': 'plain',
               'data': ['Sophie 0.6.0 source (Pung/Schwung module, MIT): engine checked against the compiled C, 26/26 cases.']}]})

ITEMS.append({'slug': 'breakwater',
 'name': 'Breakwater',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · confirmed by Simon on Push 3 standalone (10 Dec 2026)',
 'facts': {'version': '0.3', 'based on': 'Breakbeat 0.4.47, a Pung/Schwung module (MIT, mestela)',
           'push screen': 'custom, retro LED/LCD (Live 13 / Max 9.2)'},
 'folder': 'Breakwater Device',
 'tagline': 'A break slicer: two breaks cut into 8 slices and re-sequenced in time with Live.',
 'blurb': 'A gen~ rebuild of Breakbeat\'s slice engine. Two samples, A and B, are each cut into 8 slices and '
          'replayed in time with Live\'s transport. **Complexity** decides how far it strays from the straight '
          'order, anchors pull slices home, and there are retrigs, push and drag, stretch rolls and B fills at the end '
          'of each phrase. The pads play slices by hand. Samples come from two Simplers in the same rack, so it works '
          'on Push standalone.',
 'quickstart': ['Make an Instrument Rack with three chains: **A** (Simpler with the main break, chain off), **B** (Simpler with a fill, chain off) and **Breakwater**.',
                'Load WAV or AIFF breaks (MP3 doesn\'t load on Push). A Source and B Source should read "Loaded".',
                'Press Play. Choose a **Style**, or turn **Complexity** up from 0.',
                'For B fills: set **Phrase** (Main) to 2-16 bars and **B Chance** up; set **Fill Length** and **Fill Start** in the Fill bank.',
                'Send it to Push as a Set (Collect All and Save, drag the project folder to Push).'],
 'banks': [{'name': 'Main', 'encoders': ['Complexity', 'A Length', 'B Length', 'B Chance', 'Phrase', 'Style', 'A Volume', 'B Volume'],
            'buttons': ['–', 'Grab', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Anchors', 'encoders': ['Anchor 1', 'Anchor 2', 'Anchor 3', 'Anchor 4', 'Anchor 5', 'Anchor 6', 'Anchor 7', 'Anchor 8'],
            'buttons': ['–', 'Grab', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Retrig', 'encoders': ['Retrig 2x', 'Push 2x', 'Drag 2x', 'Retrig 3x', 'Retrig 4x', 'Retrig 8x', 'Retrig 16x', 'Retrig 32x'],
            'buttons': ['–', 'Grab', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Stretch', 'encoders': ['Stretch Chance', 'Stretch Min', 'Stretch Max', 'Span Min', 'Span Max', 'Pitch Min', 'Pitch Max', 'Grain FX'],
            'buttons': ['–', 'Grab', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Shape', 'encoders': ['Attack', 'Decay', 'Grain Cycle', 'Pad Quantise', 'A Source', 'B Source', None, None],
            'buttons': ['–', 'Grab', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Fill', 'encoders': ['Fill Length', 'Fill Start', None, None, None, None, None, 'Screen Check'],
            'buttons': ['–', 'Grab', '–', '–', '–', '–', '–', 'Screen'],
            'note': 'Screen Check shows the Push screen\'s state (Drawing, No Push, Error...) for troubleshooting.'}],
 'controls': [{'title': 'Main', 'rows': [
     ['Complexity', '0 - 100 %', 'Chance that a slot plays another slice instead of its own.'],
     ['A / B Length', 'Auto, 1/4 bar - 8 bars', 'How long the whole sample lasts; this sets the playback speed. Auto picks the nearest fit at the current tempo.'],
     ['B Chance', '0 - 100 %', 'Chance of a B fill in each phrase.'],
     ['Phrase', 'Off, 2 - 16 bars', 'Off = never B. Fills sit at the end of each phrase.'],
     ['Style', '13 presets', 'Pung\'s Straight, Calm, Mid, Frantic plus my own. Doesn\'t change lengths, volumes or pad quantise.']]},
    {'title': 'Fill', 'rows': [
     ['Fill Length', '1 / 2 / 4 / 8 bars / Whole B', 'How long a B fill lasts: the last bars of the phrase, never longer than the phrase.'],
     ['Fill Start', 'Slice 1 / In Time / Random', 'Slice 1 = Breakbeat\'s way; In Time = B as if it had played since the top of the phrase; Random = any slice, then onwards.']]},
    {'title': 'Pads', 'intro': 'Sequential layout, Chromatic mode. Any octave works.',
     'rows': [['Bottom row (C1 - G1)', 'A slices 1 - 8', 'Stopped: auditions the slice. Playing: takes over at the next 8th or 16th (Pad Quantise), then the pattern carries on.'],
              ['Next row (G#1 - D#2)', 'B slices 1 - 8', 'Same, for B.']]}],
 'workflow': [{'title': 'push screen',
               'text': 'Retro 80s look: two rows of 8 amber LED cells (A on top, B below), each holding its slice as a '
                       'dot-matrix waveform; the playing cell glows and fills with the playhead, retrigs show as red dots. '
                       'A green LCD on the right has a 7-segment bar.beat counter, PLAY/PAD/A/B/STR annunciators, a status '
                       'line ("A6 R4", "B2 S2 X4 +5", "STOP") and the sample name as a scrolling marquee.'},
              {'title': 'new samples on push',
               'text': 'Browse a new sample into either Simpler on Push and Breakwater follows; the screen redraws once the sample has arrived.'}],
 'gotchas': ['Pads don\'t latch: a tap plays its slice once, then the pattern resumes.',
             'Phrase starts at Off, so B never plays until you set it.',
             'Assumes 4/4. Manual slice markers and Early End from Breakbeat are left out.',
             'Don\'t use the breaks bundled with Breakbeat; load your own.',
             'Racks saved with an older Breakwater keep pointing at that version; swap in the new one and re-save.'],
 'sections': [{'label': 'sources', 'type': 'plain',
               'data': ['Breakbeat 0.4.47 source (Pung/Schwung module, MIT): engine tests 43/43 against its behaviour.',
                        'Sample loading from a Simpler: the sample-source kit.']}]})

ITEMS.append({'slug': 'mosaic',
 'name': 'Mosaic',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · complete (Simon, 23 Dec 2026)',
 'facts': {'version': '0.3', 'based on': 'Amino 1.2.1.1, a Pung/Schwung module (MIT, klaine)',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Mosaic Device',
 'tagline': 'An 8-bit wavetable synth with Amino\'s 74 tables and 324 factory sounds.',
 'blurb': 'A gen~ rebuild of one layer of Amino\'s voice: two 8-bit wavetable oscillators (74 tables of 64 waves), '
          'X-Mod, Dirt and Drive, a multimode filter, three envelopes, two LFOs, a 3-slot mod matrix, and Chorus, '
          'Delay and Reverb. Six voices. The wavetables are built into the device, so it needs no samples. '
          '**Category** and **Sound** load Amino\'s factory sounds.',
 'quickstart': ['Drop `Mosaic v0.3.amxd` on a MIDI track, in Live or on Push.',
                'Pick **Category** and **Sound** on the Main bank.',
                'Move **Osc 1 Wave** and **Osc 1 Wave Env** for the wavetable sweep, then **Cutoff** in the Filter bank.',
                'Edits are saved with the Set; a sound only reloads when Category or Sound changes.'],
 'banks': [{'name': 'Main', 'encoders': ['Category', 'Sound', 'Volume', 'Voice Mode', 'Glide', 'Octave', 'Bend Range', 'Flavour'], 'buttons': ['–', '–', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Osc 1', 'encoders': ['Osc 1 Table', 'Osc 1 Wave', 'Osc 1 Semi', 'Osc 1 Fine', 'Osc 1 Level', 'Osc 1 Wave Env', 'Osc 1 Vel Wave', 'Character']},
           {'name': 'Osc 2', 'encoders': ['Osc 2 Table', 'Osc 2 Wave', 'Osc 2 Semi', 'Osc 2 Fine', 'Osc 2 Level', 'Osc 2 Wave Env', 'Osc 2 Vel Wave', 'Osc 2 Link']},
           {'name': 'Mix', 'encoders': ['X-Mod Type', 'X-Mod', 'Dirt Type', 'Dirt', 'Drive Type', 'Drive', 'Drive Position', 'Pressure Wave']},
           {'name': 'Filter', 'encoders': ['Filter Type', 'Cutoff', 'Resonance', 'Filter Env', 'Key Track', 'Vel Cutoff', 'Pressure Cutoff', 'Pressure Vibrato']},
           {'name': 'Envelopes', 'encoders': ['Wave Attack', 'Wave Decay', 'Wave Sustain', 'Wave Release', 'Filter Attack', 'Filter Decay', 'Filter Sustain', 'Filter Release']},
           {'name': 'Amp', 'encoders': ['Amp Attack', 'Amp Decay', 'Amp Sustain', 'Amp Release', 'Vel Amp', 'Pan Mode', 'Pan', None]},
           {'name': 'LFO 1', 'encoders': ['LFO 1 Shape', 'LFO 1 Rate', 'LFO 1 Sync', 'LFO 1 Division', 'LFO 1 Phase', 'LFO 1 Fade', 'LFO 1 Pitch', 'LFO 1 Mod Wheel']},
           {'name': 'LFO 2', 'encoders': ['LFO 2 Shape', 'LFO 2 Rate', 'LFO 2 Sync', 'LFO 2 Division', 'LFO 2 Phase', 'LFO 2 Fade', 'LFO 2 Pitch', 'LFO 2 Mod Wheel']},
           {'name': 'Mod', 'encoders': ['Mod 1 Source', 'Mod 1 Target', 'Mod 1 Amount', 'Mod 2 Source', 'Mod 2 Target', 'Mod 2 Amount', None, None]},
           {'name': 'Mod 3', 'encoders': ['Mod 3 Source', 'Mod 3 Target', 'Mod 3 Amount', None, None, None, None, None]},
           {'name': 'Chorus', 'encoders': ['Chorus Mix', 'Chorus Rate', 'Chorus Depth', 'Chorus Delay', 'Chorus Feedback', 'Chorus Spread', 'Chorus Voices', None]},
           {'name': 'Delay', 'encoders': ['Delay Mix', 'Delay Time', 'Delay Sync', 'Delay Feedback', 'Delay Tone', 'Delay Ping Pong', 'Delay Wow', None]},
           {'name': 'Reverb', 'encoders': ['Reverb Mix', 'Reverb Size', 'Reverb Decay', 'Reverb Damping', 'Reverb Predelay', 'Reverb Mod', 'Reverb Width', None],
            'note': 'Button 8 is Screen in every bank.'}],
 'controls': [{'title': 'Sounds', 'rows': [
     ['Category', 'Init, Bass, Lead, Pad, Pluck, Keys, FX, Drone, Multi', 'Amino\'s factory categories (2 / 52 / 52 / 51 / 48 / 43 / 39 / 19 / 18 sounds).'],
     ['Sound', 'per category', 'Loads the sound. If it needs something Mosaic lacks, the screen says so in grey (e.g. "no Comp").']]},
    {'title': 'Voice', 'rows': [
     ['Voice Mode', 'Poly / Mono / Legato', 'Six voices in Poly.'],
     ['Flavour', '0 - 100 %', 'Amino\'s small per-note random variations.'],
     ['Character', 'Vintage / Clean', 'Vintage = 4x stepped, gritty; Clean = smooth.'],
     ['X-Mod Type', 'PM / AM / Sync', 'Cross-modulation between the oscillators.'],
     ['Dirt Type', 'Static, Crackle, Geiger, Click, Burst, Ring', 'Noise and grit.'],
     ['Drive Type', 'Trans / Tube / Diode / Fold', 'Before or after the filter (Drive Position).'],
     ['Filter Type', 'LP24, LP12, Ladder, HP24, HP12, BP12, Off', '']]}],
 'workflow': [{'title': 'push screen',
               'text': 'Header with category, sound name, what the port lacks and a lamp per sounding voice; both '
                       'oscillators\' real 8-bit wave cycles (steps in Vintage, a line in Clean), the filter curve, the '
                       'three envelopes and the effect mix bars (LFOs and matrix on those banks). The section being edited is lit.'},
              {'title': 'osc 2 picture',
               'text': 'Osc 2 defaults to wave 63, which is the same saw in every table, so its picture doesn\'t change '
                       'with Osc 2 Table until you move Osc 2 Wave.'}],
 'gotchas': ['Left out from Amino: layers 2-4, chords, scale quantise, the Aux envelope, matrix slots 4-8 and Via, and the '
             'Flanger, Phaser, Tremolo, Drive, Comp, EQ and Trance Gate effects. 179 of 324 factory sounds are complete; '
             '145 lose an effect, a layer or a chord.',
             'The largest gen~ code of any device so far: it can take a few seconds to compile when it loads.',
             'v0.1 to v0.1f were silent or test builds; use v0.1h or later.'],
 'sections': [{'label': 'sources', 'type': 'plain',
               'data': ['Amino 1.2.1.1 source (Pung/Schwung module, MIT): 168 of 179 complete sounds match the compiled C within 3 dB / 3 semitones.']}]})

# Appended to max-for-live/site_data.py on 10 Dec 2026: AirPlay Receiver v0.1.
# Bank from the built .amxd parameterbanks; text from its READ ME and Simon's test (10 Dec 00:16).

ITEMS.append({'slug': 'airplay-receiver',
 'name': 'AirPlay Receiver',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.1 · confirmed by Simon on Push 3 standalone (10 Dec 2026): plays cleanly, cover art shows',
 'facts': {'version': '0.1', 'based on': 'clean-room AirPlay 1 receiver (protocol from shairport-sync, MIT; ALAC decoder after David Hammerton)',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'AirPlay Receiver Device',
 'tagline': 'Turns Push 3 into an AirPlay speaker: whatever the iPhone plays comes out of this track.',
 'blurb': 'An audio effect that makes the Push show up in the iPhone\'s AirPlay list. A Node script inside the device '
          'answers the AirPlay 1 handshake, decrypts the stream and decodes Apple Lossless in JavaScript; the audio '
          'then plays through a buffer~ ring and gen~, the same route as SW Radio Standalone. Whatever is already on '
          'the track passes through as well. No Pung or Push Hack code is used.',
 'quickstart': ['Put `AirPlay Receiver v0.1.amxd` on an audio track (empty is fine) and monitor the track. **Status** should say Waiting.',
                'On the iPhone, open AirPlay (Control Centre, or the AirPlay button in Music) and pick **Push 3**.',
                'Status goes Connected, then Playing. Set the level with **Gain**, or let the phone\'s volume buttons drive it.',
                'To record it: another audio track with Input Type = this track, Post FX, and record.'],
 'banks': [{'name': 'AirPlay', 'encoders': ['Listen', 'Gain', 'Phone Vol', 'Latency', 'Name', 'Status', None, None],
            'buttons': ['–', 'Listen', 'Screen', '–', '–', '–', '–', '–']}],
 'controls': [{'title': 'AirPlay', 'rows': [
     ['Listen', 'Off / On', 'On = the Push appears in the iPhone\'s AirPlay list; Off = it disappears.'],
     ['Gain', '-70 to +12 dB', 'Output level.'],
     ['Phone Vol', 'Follow / Ignore', 'Follow = the iPhone\'s volume buttons change the level here too.'],
     ['Latency', '100 - 2000 ms', 'Audio held in hand before playing (default 500 ms). Raise it if Wi-Fi drops cause clicks.'],
     ['Name', 'Push 3 / Push AirPlay / Ableton Push / Studio Push', 'The name shown on the iPhone.'],
     ['Status', 'read-out', 'Off, Waiting, Connected, Playing, Paused or Error.']]}],
 'workflow': [{'title': 'push screen',
               'text': 'Cover art (or a blue AirPlay mark), song title, artist and album, a progress bar with elapsed and '
                       'remaining time, the status, the receiver name, the packet rate (about 125 pkt/s) and a stereo level meter.'},
              {'title': 'on the mac',
               'text': 'macOS\'s own AirPlay Receiver holds port 5000, so in Live on the Mac the device uses 5001; macOS may '
                       'ask once to allow incoming connections.'}],
 'gotchas': ['AirPlay 1 only: no AirPlay 2 features (multi-room, Home app speaker groups). The iPhone treats it as an AirPlay 1 speaker.',
             'Phone and Push must be on the same Wi-Fi network.',
             'You hear it only if the track is monitored or armed.'],
 'sections': [{'label': 'sources', 'type': 'plain',
               'data': ['shairport-sync (Mike Brady, MIT): protocol details and the published AirPort Express key.',
                        'David Hammerton\'s ALAC decoder, ported to JavaScript (bit-exact against ffmpeg on test files).',
                        'AirPlay Probe v0.1 (9 Dec 2026): showed Node on Push standalone can listen on TCP 5000 and answer mDNS.']}]})


# Appended to site_data.py on 14 Dec 2026: Spall v0.2 (device 70) and Dilate v0.1 (device 71).
# Banks are those written into the .amxd by build_spall.py / build_dilate.py.
SPALL_BTN = ["Smash", "Restore", "Keep", "Cast", "Stretch /2", "Stretch x2", "Screen"]
ITEMS.append({
    "slug": "spall",
    "name": "Spall",
    "kind": "MIDI Effect", "author": "Claude",
    "status": "v0.2 · confirmed by Simon in Live (13 Dec 2026) and on Push 3 standalone (14 Dec 2026)",
    "folder": "Spall Device",
    "tagline": "A hammer for MIDI clips: the notes under it shatter into smaller pieces that fly off in time and pitch.",
    "blurb": "Treats the notes of a MIDI clip as glass. Where the hammer lands, notes break into smaller pieces of "
             "differing sizes; some fly forwards or backwards in time, some up or down in pitch, some lumps stick "
             "together. It rewrites the clip itself, so the result is ordinary notes you can edit, and anything from a "
             "gentle nudge to a complete reorganisation is possible. It can also cast a fresh clip of raw material to smash.",
    "facts": {"based on": "original (Simon's atom-smasher idea, 12 Dec 2026)",
              "push screen": "custom (Live 13 / Max 9.2)", "version": "0.2"},
    "quickstart": [
        "Put `Spall v0.2.amxd` on a MIDI track. It works on the clip playing on that track, or the clip in the selected scene if none is playing.",
        "No clip yet? Press **Cast** to make one out of raw material in Live's current scale.",
        "Set **Impact** (where in the clip) and **Height** (which pitch) to aim the hammer, **Size** for how much it covers, **Force** for how hard.",
        "Press **Smash**. Press it again for a different break of the same original.",
        "Turn any dial and the clip is re-smashed from the original. **Restore** puts the original back; **Keep** accepts the result.",
    ],
    "controls": [
        {"title": "Hammer", "rows": [
            ["Impact", "0 - 100 %", "Where along the loop the hammer lands. In Live, click or drag in the picture."],
            ["Height", "0 - 100 %", "Where in pitch it lands (0 % = bottom of the picture, 100 % = top)."],
            ["Size", "1 - 100 %", "Radius of the blow. 100 % reaches the whole clip."],
            ["Force", "0 - 100 %", "How hard the blow is: more pieces, flying further."],
            ["Head", "Bar / Round", "Round = a blow at one place in time and pitch. Bar = hits every pitch at that time."],
        ]},
        {"title": "Flight", "rows": [
            ["Time Bias", "-100 - 100 %", "Pieces fly more backwards (left) or forwards (right)."],
            ["Pitch Bias", "-100 - 100 %", "Pieces fly more downwards or upwards."],
            ["Scatter Time", "0 - 16 beats", "The furthest a piece can travel in time."],
            ["Scatter Pitch", "0 - 36 st", "The furthest a piece can travel in pitch."],
        ]},
        {"title": "Debris", "rows": [
            ["Dust", "0 - 100 %", "How fine the pieces get (down to 1/128 notes) and how many are pulverised."],
            ["Clump", "0 - 100 %", "How many pieces stay stuck together as bigger lumps, or fly together."],
            ["Velocity Loss", "0 - 100 %", "Small and hard-hit pieces get quieter."],
            ["Seed", "1 - 128", "Which break you get. Smash picks a new one each press; dial back to return to one you liked."],
            ["Snap", "Off / Scale / Clip", "Pitch snap: to Live's scale, or to the pitches already in the clip."],
            ["Grid", "Off, 1/64 - 1/8", "Time grid the pieces land on."],
            ["Edge", "Extend / Wrap / Bounce", "What happens to pieces that leave the loop: the clip grows by whole bars, or they wrap round, or bounce back."],
        ]},
        {"title": "Clip", "rows": [
            ["Target", "Track / Selected", "Track = the clip playing on this track, else the selected scene. Selected = the clip open in Clip View."],
            ["Dest", "In Place / Copy", "Copy smashes a duplicate in the next free slot and leaves the original whole."],
            ["Material", "Pane / Rods / Beads / Lattice / Monolith", "What Cast makes: Pane (a held chord), Rods (long notes), Beads (steady eighths), Lattice (sixteenths + bass), Monolith (one long note)."],
            ["Cast Bars", "1 - 8", "Length of the cast clip."],
            ["Live", "Off / On", "On = the clip is re-smashed as you turn dials."],
        ]},
    ],
    "banks": [
        {"name": "Smash", "encoders": ["Impact", "Height", "Size", "Force", "Time Bias", "Pitch Bias", "Dust", "Clump"],
         "buttons": list(SPALL_BTN)},
        {"name": "Debris", "encoders": ["Scatter Time", "Scatter Pitch", "Velocity Loss", "Seed", "Snap", "Grid", "Edge", "Head"],
         "buttons": list(SPALL_BTN)},
        {"name": "Clip", "encoders": ["Target", "Dest", "Material", "Cast Bars", "Live"],
         "buttons": list(SPALL_BTN),
         "note": "The buttons are the same in every bank. **Stretch /2** and **Stretch x2** (v0.2) halve or double the "
                 "clip, notes and loop together. **Screen** switches between Spall's picture and Push's normal view."},
    ],
    "workflow": [
        {"title": "smash, restore, keep",
         "text": "The first Smash stores the original. Every later Smash or dial move starts again from that original, "
                 "so breaks never pile up by accident. **Keep** makes the current result the new starting point, so "
                 "the next Smash breaks the pieces again."},
        {"title": "from nothing",
         "text": "**Cast** pours a clip of the chosen Material, in Live's scale, into the next free slot of the track, ready to smash."},
        {"title": "zoom and stretch",
         "text": "Loop a small part of a smashed clip, then **Stretch x2** a few times to open it out: one beat becomes "
                 "four bars after four presses. For other ratios use Dilate."},
        {"title": "push 3 screen",
         "text": "The clip as a piano roll with the hammer drawn over it; after a Smash the pieces fly to their new "
                 "places. The line at the bottom right counts notes, pieces, bars and the seed."},
    ],
    "gotchas": [
        "Restore is held in memory only. Reloading the Set forgets the original.",
        "If you edit the clip by hand after a Smash, Spall lets go of it and will not overwrite your edit. Press Smash to start from the edited clip.",
        "It changes the clip, not the MIDI passing through: notes you play go straight through the device.",
        "MPE data and clip envelopes are not moved with the pieces.",
    ],
    "extra_images": [{"file": "spall-face", "caption": "The face in Live (offline mock-up of v0.1; v0.2 adds the /2 and x2 Stretch buttons beside the status line)"}],
    "sections": [
        {"label": "rebuilding", "type": "notes",
         "data": ["`python3 build_spall.py` in the sources folder (needs the Push Screen Kit beside it). Tests: `node tests/test_core.js`, `node tests/test_ctl.js`."]},
        {"label": "sources", "type": "plain",
         "data": ["Idea from Simon (12 Dec 2026). Clip notes are read and written through the Live Object Model "
                  "(get_all_notes_extended, remove_notes_extended, add_new_notes).",
                  "v0.1 (12 Dec 2026) had no Stretch buttons; v0.2 (14 Dec 2026) adds them."]},
    ],
})

ITEMS.append({
    "slug": "dilate",
    "name": "Dilate",
    "kind": "MIDI Effect", "author": "Claude",
    "status": "v0.1 · confirmed by Simon on Push 3 standalone (14 Dec 2026)",
    "folder": "Dilate Device",
    "tagline": "Makes a MIDI clip any whole-number ratio longer or shorter, with optional snap to a grid.",
    "blurb": "New length = old length x Multiply / Divide. Multiply 3 turns one bar into three; Multiply 3 with Divide 2 "
             "turns two bars into three. Every note start and length is scaled by the same ratio and the loop follows. "
             "Snap can pull the result onto a grid, or leave it as straight arithmetic. It rewrites the clip itself.",
    "facts": {"based on": "original (Simon's idea, 14 Dec 2026; grew out of Spall's Stretch buttons)",
              "push screen": "custom (Live 13 / Max 9.2)", "version": "0.1"},
    "quickstart": [
        "Put `Dilate v0.1.amxd` on a MIDI track. It works on the clip playing on that track, or the clip in the selected scene if none is playing.",
        "Set **Multiply** (and **Divide** if you want a fraction). The picture shows the clip now on top and a faint preview of the result below.",
        "Press **Apply**. The clip is rewritten and the preview turns solid.",
        "Keep turning the dials to try other ratios: each one starts again from the original.",
        "**Restore** puts the original back; **Keep** accepts the result.",
    ],
    "controls": [
        {"title": "Length", "rows": [
            ["Multiply", "1 - 16", "Times longer."],
            ["Divide", "1 - 16", "Times shorter. Together they give ratios such as 3/2 or 1/3."],
        ]},
        {"title": "Grid", "rows": [
            ["Snap", "Off / Starts / Starts+Ends", "Off = straight arithmetic, nothing moved. Starts = note starts go to the nearest grid line, lengths stay as calculated. Starts+Ends = both ends go to the grid."],
            ["Grid", "1/32, 1/16T, 1/16, 1/8T, 1/8, 1/4", "The grid Snap uses, counted from the loop start."],
            ["Loop", "Scale / Whole Bars / Keep", "Scale = the loop follows the ratio. Whole Bars = the same, rounded up to whole bars. Keep = the loop is left alone."],
        ]},
        {"title": "Clip", "rows": [
            ["Target", "Track / Selected", "Track = the clip playing on this track, else the selected scene. Selected = the clip open in Clip View."],
            ["Dest", "In Place / Copy", "Copy stretches a duplicate in the next free slot."],
            ["Live", "Off / On", "On = after Apply, the clip follows the dials."],
        ]},
    ],
    "banks": [
        {"name": "Dilate", "encoders": ["Multiply", "Divide", "Snap", "Grid", "Loop", "Target", "Dest", "Live"],
         "buttons": ["Apply", "Restore", "Keep", "Screen"],
         "note": "**Apply** is button 2, **Restore** 3, **Keep** 4 and **Screen** 8."},
    ],
    "workflow": [
        {"title": "one beat to four bars",
         "text": "Loop the beat, set Multiply 16, Apply. For three bars from one, Multiply 3."},
        {"title": "odd ratios on the grid",
         "text": "A ratio such as 3/2 puts notes between grid lines. Set Snap to Starts and choose a Grid to pull them "
                 "on; the status line says how many were moved."},
        {"title": "push 3 screen",
         "text": "Top lane: the clip now. Bottom lane: after the stretch, faint while it is a preview and solid once "
                 "applied, with a green line at the new loop end. The ratio is shown large on the right."},
    ],
    "gotchas": [
        "When shrinking with Snap on, two notes of the same pitch can land on one grid line. The louder one is kept and the status line counts them as merged.",
        "With Loop on Keep, notes that land past the loop end stay in the clip but are not played.",
        "Restore is held in memory only. Reloading the Set forgets the original.",
        "If you edit the clip by hand after Apply, Dilate lets go of it and will not overwrite your edit.",
    ],
    "extra_images": [{"file": "dilate-snap", "caption": "x3/2 with starts snapped to 1/16"}],
    "sections": [
        {"label": "rebuilding", "type": "notes",
         "data": ["`python3 build_dilate.py` in the sources folder (needs the Push Screen Kit beside it). Tests: `node tests/test_core.js`, `node tests/test_ctl.js`."]},
        {"label": "sources", "type": "plain",
         "data": ["Idea from Simon (14 Dec 2026). The clip reading and writing code is Spall v0.2's."]},
    ],
})


# Appended to site_data.py on 15 Dec 2026: Partitur v0.6 (device 72).
# Banks and ranges are generated from partitur_params.py, which also writes them into the .amxd.
ITEMS.append({'slug': 'partitur',
 'name': 'Partitur',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.6 · confirmed by Simon in Live (13 Dec 2026) and on Push 3 standalone (15 Dec 2026)',
 'folder': 'Partitur Device',
 'tagline': 'An effect score: sixteen effects wait on the track and an eight-lane step sequencer punches them in and out.',
 'blurb': 'Sixteen effects, from tape repeats and varispeed to ring modulator, wavefolder, spring and plate, sit silent until a note in the score '
          'switches one in. Each of the eight lanes plays one effect, with its own number of steps, step length, direction and chance, so lanes '
          'drift against each other. Notes can be any length and each has its own amount. Four modulators and four macros move any dial, and the '
          'effects can run in any order. On Push the 64 pads become the sequencer.',
 'facts': {'based on': "the idea of Phase Fiasco's Kazu (effect sequencer) and Tape Fiasco 2 (time section); own name, look, code and sound",
           'push screen': 'custom (Live 13 / Max 9.2)',
           'version': '0.6'},
 'quickstart': ["Put `Partitur v0.6.amxd` after an instrument or on an audio track and start Live's transport.",
                'It opens empty, with six effects waiting on lanes 1 to 6. In the score, drag across a lane to draw a note: the effect is in for as '
                'long as the note lasts.',
                'Drag a note up or down for its amount. Click a note to remove it. Hold **IN** at the right of a lane to punch that effect in by '
                'hand.',
                "Pick a lane (1 to 8) and set its **Effect**, **Steps**, **Step =**, **Direction** and **Chance**. Its effect's dials appear below.",
                'On Push press **Pads**: the pads become the score (rows = lanes, columns = steps). Tap for a note, hold one pad and tap another '
                'further right for a long note.'],
 'controls': [{'title': 'Lane (the selected lane)',
               'rows': [['Lane', '1 - 8', 'Which lane the other lane controls show.'],
                        ['Effect',
                         'Off / 16 effects / Mod Only',
                         "The lane's effect. Several lanes may use the same one. Mod Only plays nothing and exists for a modulator to follow."],
                        ['Steps', '1 - 32', "Length of the lane's loop."],
                        ['Step Rate', '1/32 / 1/16T / 1/16 / 1/8T / 1/8 / 1/4T / 1/4 / 1/2 / 1 Bar', 'Length of one step.'],
                        ['Direction', 'Forward / Backward / Ping Pong / Random', 'How the playhead moves.'],
                        ['Amount', '5 - 100 %', 'Amount for new notes; shows the amount of a note you hold or drag.'],
                        ['Chance', '0 - 100 %', 'How likely each note of the lane is to play.'],
                        ['Page', '1-8 / 9-16 / 17-24 / 25-32', 'Push: which eight steps the pads show in Grid view.']]},
              {'title': 'Time and tape',
               'rows': [['Repeat Size', '1/4 / 1/8 / 1/8T / 1/16 / 1/16T / 1/32 / 1/64', 'Length of the slice that is repeated.'],
                        ['Repeat Climb', '-12 - 12 st', 'Pitch step added on every repeat.'],
                        ['Repeat Decay', '0 - 100 %', 'Each repeat quieter than the last.'],
                        ['Repeat Gate', '10 - 100 %', 'Shortens each repeat.'],
                        ['Repeat Warp',
                         'Off / Wobble / Slip / Lurch / Stall / Havoc / Scratch',
                         'Bends every repeat: Wobble (slight pitch drift), Slip (half or double speed), Lurch (bigger speed jumps), Stall (slows '
                         'down), Havoc (random pitch and reverse), Scratch (forward then back).'],
                        ['Repeat Break',
                         'Off / Nudge / Skip / Scatter / Dropout',
                         'Which slice is repeated: Nudge (steps back through earlier slices), Skip, Scatter (random earlier slices), Dropout (some '
                         'repeats silent).'],
                        ['Reverse Window', '1/8 / 1/4 / 1/2 / 1 Bar / 2 Bars', 'How much is played backwards before it grabs again.'],
                        ['Reverse Pitch', '-12 - 12 st', 'Pitch of the backwards tape.'],
                        ['Vari Speed', '-100 - 100 %', 'Tape speed. 0 = tape stop, 50 = half speed, negative = backwards.'],
                        ['Vari Glide', '0 - 100 %', 'How slowly the motor reaches that speed.'],
                        ['Vari Wow', '0 - 100 %', 'Speed wobble.'],
                        ['Vari Heat', '0 - 100 %', 'Tape saturation.'],
                        ['Freeze Speed', '0 - 100 %', '0 = hold the moment; higher scrubs through it.'],
                        ['Freeze Grain', '5 - 100 Hz', 'Grain rate: low is chunky, high is smooth.'],
                        ['Freeze Scatter', '0 - 100 %', 'Random jumps of the grains.'],
                        ['Freeze Pitch', '-12 - 12 st', 'Pitch of the held sound.'],
                        ['Rotor Pitch', '-24 - 24 st', 'Pitch shift of the rotating head.'],
                        ['Rotor Detune', '0 - 50', 'Detune between the two sides.'],
                        ['Rotor Head', '10 - 120 ms', 'Size of the head window: short is grainy.']]},
              {'title': 'Studio and modular',
               'rows': [['Ring Freq', '20 - 5000 Hz', 'Carrier frequency.'],
                        ['Ring Spread', '0 - 100 %', 'Carrier offset between left and right.'],
                        ['Ring Diode', '0 - 100 %', 'From clean multiplier to diode ring.'],
                        ['Ring Sweep', '0 - 100 %', 'Slow sweep of the carrier.'],
                        ['Shift Amount', '-100 - 100 %', 'Frequency shift up or down (fine near the middle).'],
                        ['Shift Spread', '0 - 100 %', 'Opposite shift left and right.'],
                        ['Shift Regen', '0 - 95 %', 'Feedback: spiralling barber-pole tones.'],
                        ['Fold Drive', '0 - 100 %', 'Level into the folder.'],
                        ['Fold Symmetry', '-100 - 100 %', 'Offset: uneven folds.'],
                        ['Fold Shape', '0 - 100 %', 'Sine folds to triangle folds.'],
                        ['Fold Tone', '0 - 100 %', 'Low-pass after the folder.'],
                        ['Filter Freq', '40 - 16000 Hz', 'Cutoff.'],
                        ['Filter Reso', '0 - 100 %', 'Resonance.'],
                        ['Filter Type', '0 - 100 %', 'Low, band or high pass.'],
                        ['Filter Sweep', '-100 - 100 %', 'Each note pings a sweep down or up to the cutoff.'],
                        ['Comb Note', '24 - 96', 'Pitch the comb is tuned to.'],
                        ['Comb Regen', '-99 - 99 %', 'Feedback; negative gives the hollow, octave-down kind.'],
                        ['Comb Damp', '0 - 100 %', 'Darkens the ringing.'],
                        ['Comb Spread', '0 - 50', 'Detune between left and right.'],
                        ['Chop Rate', '1/4 / 1/8 / 1/8T / 1/16 / 1/16T / 1/32', 'Speed of the chopping.'],
                        ['Chop Depth', '0 - 100 %', 'How deep the cuts are.'],
                        ['Chop Shape', '0 - 100 %', 'Soft tremolo to hard gate.'],
                        ['Chop Vactrol', '0 - 100 %', 'Low-pass gate character: plucky and dull-edged.'],
                        ['Crush Rate', '0 - 100 %', 'Sample-rate reduction.'],
                        ['Crush Bits', '1 - 16', 'Bit depth.'],
                        ['Crush Jitter', '0 - 100 %', 'Unsteady clock.'],
                        ['Ferric Heat', '0 - 100 %', 'Tape saturation.'],
                        ['Ferric Wow', '0 - 100 %', 'Speed drift.'],
                        ['Ferric Dull', '0 - 100 %', 'Lost highs.'],
                        ['Ferric Wear', '0 - 100 %', 'Hiss and dropouts.']]},
              {'title': 'Space (the tail rings on after the note)',
               'rows': [['Echo Time', '1/32 ... 1/2 (8 choices)', 'Delay time, synced.'],
                        ['Echo Regen', '0 - 110 %', 'Feedback; past 100 % it builds.'],
                        ['Echo Wobble', '0 - 100 %', 'Tape speed wobble.'],
                        ['Echo Heads', 'Single / Double / Triple / Ping Pong', 'Number and placing of playback heads.'],
                        ['Spring Decay', '0 - 100 %', 'Length of the tail.'],
                        ['Spring Tension', '0 - 100 %', 'Tight and bright to loose and slow.'],
                        ['Spring Tone', '0 - 100 %', 'Brightness.'],
                        ['Spring Drip', '0 - 100 %', 'The chirpy splash of a hit spring.'],
                        ['Plate Decay', '0 - 100 %', 'Length of the tail.'],
                        ['Plate Damp', '0 - 100 %', 'Darkens the tail.'],
                        ['Plate Size', '0 - 100 %', 'Size of the plate.']]},
              {'title': 'Master',
               'rows': [['Mix', '0 - 100 %', 'Dry / wet of the whole device.'],
                        ['Output', '-24 - 6 dB', 'Output level.'],
                        ['Fade', '1 - 200 ms', 'How fast effects fade in and out.']]},
              {'title': 'Modulators (1 - 4)',
               'rows': [['Shape',
                         'Off / Sine / Triangle / Ramp Up / Ramp Down / Square / Random / Drift / Envelope / Lane 1 - 8',
                         "Random = a new value each cycle. Drift = glides between random values. Envelope = follows the input's loudness. Lane = "
                         "follows that lane's notes and their amounts."],
                        ['Rate',
                         '8 Bars / 4 Bars / 2 Bars / 1 Bar / 1/2 / 1/4 / 1/8 / 1/16 / 1/32',
                         'Length of one cycle, locked to the song position.'],
                        ['Depth', '-100 - 100 %', 'How far the target moves, as a share of its travel.'],
                        ['Target', 'None or any of the 63 effect and master dials', 'The dial this modulator moves.']]},
              {'title': 'Macros (1 - 4)',
               'rows': [['Macro', '0 - 100 %', 'At 0 it does nothing; turned up it moves its two targets.'],
                        ['Target A / B', 'None or any of the 63 dials', 'The two dials the macro moves.'],
                        ['Depth A / B', '-100 - 100 %', 'How far each target moves at full macro.']]},
              {'title': 'Rack',
               'rows': [['Rack Pick', 'the 16 effects', 'Chooses an effect to move.'],
                        ['Rack Place', '1 - 16', 'Its place in the signal order; the others shift along.'],
                        ['AS LANES (Live)', 'button', 'Effects take the order of the lanes, lane 1 first; unused effects follow.'],
                        ['DEFAULT (Live)', 'button', 'Back to the starting order.']]}],
 'banks': [{'name': 'Lane',
            'encoders': ['Lane', 'Effect', 'Steps', 'Step Rate', 'Direction', 'Amount', 'Page', 'Chance'],
            'buttons': ['Pads', 'Dice', 'Clear', 'Pad View', 'Tails', 'Free Run', 'Screen'],
            'note': 'The buttons are the same in every bank: **Pads** (button 2), **Dice** (3), **Clear** (4), **Pad View** (5), **Tails** (6), '
                    '**Free Run** (7), **Screen** (8).'},
           {'name': 'Repeat Rev',
            'encoders': ['Repeat Size',
                         'Repeat Climb',
                         'Repeat Decay',
                         'Repeat Gate',
                         'Repeat Warp',
                         'Repeat Break',
                         'Reverse Window',
                         'Reverse Pitch'],
            'buttons': ['Pads', 'Dice', 'Clear', 'Pad View', 'Tails', 'Free Run', 'Screen']},
           {'name': 'Vari Freeze',
            'encoders': ['Vari Speed', 'Vari Glide', 'Vari Wow', 'Vari Heat', 'Freeze Speed', 'Freeze Grain', 'Freeze Scatter', 'Freeze Pitch'],
            'buttons': ['Pads', 'Dice', 'Clear', 'Pad View', 'Tails', 'Free Run', 'Screen']},
           {'name': 'Rotor Ring',
            'encoders': ['Rotor Pitch', 'Rotor Detune', 'Rotor Head', '-', 'Ring Freq', 'Ring Spread', 'Ring Diode', 'Ring Sweep'],
            'buttons': ['Pads', 'Dice', 'Clear', 'Pad View', 'Tails', 'Free Run', 'Screen']},
           {'name': 'Shift Fold',
            'encoders': ['Shift Amount', 'Shift Spread', 'Shift Regen', '-', 'Fold Drive', 'Fold Symmetry', 'Fold Shape', 'Fold Tone'],
            'buttons': ['Pads', 'Dice', 'Clear', 'Pad View', 'Tails', 'Free Run', 'Screen']},
           {'name': 'Filter Comb',
            'encoders': ['Filter Freq', 'Filter Reso', 'Filter Type', 'Filter Sweep', 'Comb Note', 'Comb Regen', 'Comb Damp', 'Comb Spread'],
            'buttons': ['Pads', 'Dice', 'Clear', 'Pad View', 'Tails', 'Free Run', 'Screen']},
           {'name': 'Chop Crush',
            'encoders': ['Chop Rate', 'Chop Depth', 'Chop Shape', 'Chop Vactrol', 'Crush Rate', 'Crush Bits', 'Crush Jitter'],
            'buttons': ['Pads', 'Dice', 'Clear', 'Pad View', 'Tails', 'Free Run', 'Screen']},
           {'name': 'Ferric Echo',
            'encoders': ['Ferric Heat', 'Ferric Wow', 'Ferric Dull', 'Ferric Wear', 'Echo Time', 'Echo Regen', 'Echo Wobble', 'Echo Heads'],
            'buttons': ['Pads', 'Dice', 'Clear', 'Pad View', 'Tails', 'Free Run', 'Screen']},
           {'name': 'Spring Plate',
            'encoders': ['Spring Decay', 'Spring Tension', 'Spring Tone', 'Spring Drip', 'Plate Decay', 'Plate Damp', 'Plate Size'],
            'buttons': ['Pads', 'Dice', 'Clear', 'Pad View', 'Tails', 'Free Run', 'Screen']},
           {'name': 'Master', 'encoders': ['Mix', 'Output', 'Fade'], 'buttons': ['Pads', 'Dice', 'Clear', 'Pad View', 'Tails', 'Free Run', 'Screen']},
           {'name': 'Mod 1 2',
            'encoders': ['Mod 1 Shape', 'Mod 1 Rate', 'Mod 1 Depth', 'Mod 1 Target', 'Mod 2 Shape', 'Mod 2 Rate', 'Mod 2 Depth', 'Mod 2 Target'],
            'buttons': ['Pads', 'Dice', 'Clear', 'Pad View', 'Tails', 'Free Run', 'Screen']},
           {'name': 'Mod 3 4',
            'encoders': ['Mod 3 Shape', 'Mod 3 Rate', 'Mod 3 Depth', 'Mod 3 Target', 'Mod 4 Shape', 'Mod 4 Rate', 'Mod 4 Depth', 'Mod 4 Target'],
            'buttons': ['Pads', 'Dice', 'Clear', 'Pad View', 'Tails', 'Free Run', 'Screen']},
           {'name': 'Macros',
            'encoders': ['Macro 1', 'Macro 2', 'Macro 3', 'Macro 4', '-', 'Rack Pick', 'Rack Place'],
            'buttons': ['Pads', 'Dice', 'Clear', 'Pad View', 'Tails', 'Free Run', 'Screen']},
           {'name': 'Macro Set 1 2',
            'encoders': ['Macro 1 Target A',
                         'Macro 1 Depth A',
                         'Macro 1 Target B',
                         'Macro 1 Depth B',
                         'Macro 2 Target A',
                         'Macro 2 Depth A',
                         'Macro 2 Target B',
                         'Macro 2 Depth B'],
            'buttons': ['Pads', 'Dice', 'Clear', 'Pad View', 'Tails', 'Free Run', 'Screen']},
           {'name': 'Macro Set 3 4',
            'encoders': ['Macro 3 Target A',
                         'Macro 3 Depth A',
                         'Macro 3 Target B',
                         'Macro 3 Depth B',
                         'Macro 4 Target A',
                         'Macro 4 Depth A',
                         'Macro 4 Target B',
                         'Macro 4 Depth B'],
            'buttons': ['Pads', 'Dice', 'Clear', 'Pad View', 'Tails', 'Free Run', 'Screen']}],
 'workflow': [{'title': 'drawing in live',
               'text': 'Drag across empty steps = a note of that length. Click a note = remove. Drag a note up or down = amount (a % tag shows it). '
                       'Drag its right part sideways = new length. Click a lane name = select; double-click = lane on or off. **TIMELINE** opens the '
                       'score in a large floating window. **DICE** fills the selected lane at random; **CLEAR** empties it.'},
              {'title': 'pads on push',
               'text': '**Pad View = Grid**: each pad row is a lane (top = lane 1), eight steps across; the Page encoder moves along the 32 steps. '
                       'Tap = note on or off, hold + tap further right = long note, hold a note + turn Amount = its amount. **Pad View = Lane**: the '
                       'top four rows are all 32 steps of the selected lane; row 6 = lanes on or off, row 7 = select a lane, row 8 = punch an effect '
                       'in while held.'},
              {'title': 'polyrhythm',
               'text': 'Give lanes different Steps (say 16, 12 and 7), or different Step Rates, and they slide against each other. Direction can be '
                       'Forward, Backward, Ping Pong or Random per lane.'},
              {'title': 'modulation',
               'text': "On the **MOD** page (Push: Mod 1 2, Mod 3 4) each modulator moves one dial with an LFO shape, random values, the input's "
                       "loudness, or a lane. For step modulation set a lane's Effect to **Mod Only**, draw notes at different amounts, and choose "
                       "that lane as a modulator's Shape. **MACRO** page: each macro dial moves two dials by their own depths."},
              {'title': 'the rack',
               'text': 'The sixteen effects run in any order. Live: **RACK** page, drag an effect to a new place, or press **AS LANES**. Push: '
                       'Macros bank, **Rack Pick** and **Rack Place**; the screen shows the rack on that bank. The tape effects record the sound at '
                       'their own place, so Repeat after Crush repeats the crushed sound.'},
              {'title': 'push 3 screen',
               'text': "The whole score with moving playheads, the selected lane's settings in the top line, and the bank's values below. With Pads "
                       'on, a frame marks the eight steps the pads show.'}],
 'gotchas': ['With Live stopped the score does not run. Turn **Free Run** on to let it run on its own, or hold IN to punch an effect in.',
             'Repeat, Reverse, Varispeed and Rotor play from a rolling recording of the last 10 seconds, so a note at the very start of playback has '
             'little or nothing to play.',
             'Echo, Spring and Plate ring on after their note. **Tails** = Cut stops them with the note.',
             'Modulation moves the value the engine uses, not the dial you see.',
             "Dragging a note's amount also sets the Amount used for the next note you draw.",
             'AS LANES is a one-off press: the order does not follow later changes to the lanes. It is on the Live face only.',
             'The rack adds 15 samples (0.3 ms) of delay, dry signal included.'],
 'extra_images': [{'file': 'partitur-timeline',
                   'caption': 'The score as drawn in Live (the TIMELINE window; offline render of a demonstration score)'},
                  {'file': 'partitur-repeat', 'caption': "Push, Repeat Rev bank: Repeat's six dials with Warp and Break"},
                  {'file': 'partitur-mod', 'caption': 'Push, Mod 1 2 bank'},
                  {'file': 'partitur-rack', 'caption': 'Push, Macros bank: the screen shows the rack order'}],
 'sections': [{'label': 'rebuilding',
               'type': 'notes',
               'data': ['`python3 make_engine.py && python3 build_partitur.py` in the sources folder (needs the Push Screen Kit beside it). Tests: '
                        '`node tests/test_engine.js` (about 9 minutes), `node tests/test_ctl.js`, `python3 tests/scope_check.py '
                        'partitur_engine.genexpr`.']},
              {'label': 'sources',
               'type': 'plain',
               'data': ["Idea and brief from Simon (12 Dec 2026), after the manuals of Phase Fiasco's Kazu and Tape Fiasco 2. Not built from them: "
                        "drawn modulation curves, X/Y pad, scale snap, a master compressor, stutter timing patterns and Tape Fiasco's extra colour "
                        'effects.',
                        'v0.2 (12 Dec) added Repeat Warp and Break and lane Chance; v0.3 modulators and macros; v0.4 the rack; v0.5 (13 Dec) level '
                        'fixes (Spring was about 14 dB too loud); v0.6 empty default score and AS LANES.']}]})


# Appended to site_data.py on 17 Dec 2026: Capstan v0.2 (device 73).
# Banks, ranges and the machine list are generated from capstan_params.py, which also writes them into the .amxd.
ITEMS.append({'slug': 'capstan',
 'name': 'Capstan',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.2 · confirmed by Simon in Live and on Push 3 standalone (17 Dec 2026)',
 'folder': 'Capstan Device',
 'tagline': 'One loop of tape threaded through up to six historic tape machines, each adding its own delay, wear and pitch.',
 'blurb': 'A single piece of tape runs from machine to machine: studio recorders, home decks, a spy recorder, wire recorders, a Dictabelt and a VHS '
          'deck among them. Each machine can record onto the tape, overdub, re-record what it hears or just listen, and each has its own speed, age '
          'and distance in inches to the next. The gaps become delays of up to tens of seconds, in the manner of Frippertronics, and every machine '
          "dirties the sound the last one left. Speed differences and each machine's own Pitch dial stack up different pitches of the same phrase.",
 'facts': {'based on': "Simon's idea (16 Dec 2026), after a photograph of a synth player surrounded by tape recorders; two-machine tape loops as "
                       'used by Terry Riley, Pauline Oliveros, Eno and Fripp',
           'push screen': 'custom (Live 13 / Max 9.2)',
           'version': '0.2',
           'cpu': '10 - 11 % on Push 3 standalone with five machines (Simon, 17 Dec 2026)'},
 'quickstart': ['Put `Capstan v0.2.amxd` on an audio track or after an instrument. It opens as two Revox A77s on a loop: machine 1 overdubs your '
                'sound, machine 2 plays it back 4 seconds later.',
                'Play something. It comes round again every 8 seconds, a little duller each lap. **Keep** sets how long it lasts.',
                "Shorten or lengthen a gap with a machine's **Distance**, or change its **Speed**. The picture shows the sound travelling along the "
                'tape.',
                'Add a machine: set **Machine** in an Empty slot, leave it on Play and turn up its **Level**.',
                "Turn a machine's **Pitch** dial for a second pitch of the same phrase. Try the presets Fifths Choir (Pitch To Heard) and Shimmer "
                'Climb (Pitch To Tape).'],
 'controls': [{'title': 'Each machine (six of them)',
               'intro': 'The tape passes the machines in order, 1 to 6. A machine set to Empty is skipped.',
               'rows': [['Machine', 'Empty / 18 machines', 'Which recorder sits in this slot. Empty takes the slot out of the tape path.'],
                        ['Mode',
                         'Play / Overdub / Bounce / Record',
                         '**Play**: listens only, the tape passes untouched. **Overdub**: adds the input on top of what is on the tape (Keep sets '
                         'how much of the old sound survives). **Bounce**: re-records its own playback plus the input, so each pass loses quality. '
                         '**Record**: erases, new input only.'],
                        ['Speed',
                         '15/16 / 1 7/8 / 3 3/4 / 7 1/2 / 15 / 30 ips',
                         'Tape speed in inches per second. Slower is duller, noisier and more wobbly. A machine running at a different speed from '
                         'the one before it changes the pitch (unless Lock Pitch is on).'],
                        ['Distance',
                         '1 - 600 in',
                         "Inches of tape from this machine to the next one. Seconds = Distance divided by this machine's Speed, up to 39.5 s. The "
                         "last machine's Distance is the return leg back to the first."],
                        ['Age', '0 - 100 %', 'How worn the machine is: less treble, more wow and flutter, hiss, hum and dropouts.'],
                        ['Input', '0 - 100 %', "How much of the track's sound this machine records (Overdub, Bounce and Record modes)."],
                        ['Level', '0 - 100 %', "How loud this machine's playback is in the output."],
                        ['Pan', '-100 - 100 %', 'Where its playback sits, left to right.'],
                        ['Pitch', '-24 - 24 st', "The machine's own pitch shift, in whole semitones. It does not change any gap. See Pitch To."]]},
              {'title': 'Pitch',
               'rows': [['Pitch To',
                         'Heard / Tape',
                         "**Heard**: only that machine's output is shifted and the tape carries on unchanged, so several machines can play the same "
                         'phrase at different pitches. **Tape**: the shift goes down the tape; later machines hear it and round a loop it stacks '
                         'every lap.'],
                        ['Detune',
                         '0 - 50 cents',
                         'Pulls the machines a few cents apart: 1 up by the dial, 2 down by it, 3 up half, 4 down half, 5 up three quarters, 6 down '
                         'three quarters.'],
                        ['Lock Pitch',
                         'Off / On',
                         'On = a speed difference between machines no longer changes pitch (delay and fidelity only). The Pitch dials still work.']]},
              {'title': 'Tape and output',
               'rows': [['Tape',
                         'Studio / Home Ferric / Budget / Old Acetate / Shedding',
                         'The tape stock: from clean studio tape to old tape that is shedding its oxide (duller, noisier, more dropouts).'],
                        ['Keep', '0 - 100 %', 'How much of the old sound survives each Overdub or Bounce. 100 = nothing fades.'],
                        ['Wear',
                         '0 - 100 %',
                         'The tape loses a little treble and level on every pass. At 0 a loop of Play machines holds a sound for ever.'],
                        ['Noise', '0 - 200 %', 'Hiss, hum, crackle and buzz of all machines together.'],
                        ['Capstan',
                         '-12 - 12 st',
                         'All speeds together, an octave down to an octave up. It changes the length of every gap and the tone; the pitch only bends '
                         'while the dial moves.'],
                        ['Dry', '0 - 100 %', 'Level of the untreated input.'],
                        ['Wet', '0 - 100 %', 'Level of all the machines.'],
                        ['Output', '-24 - 6 dB', 'Output level.'],
                        ['Loop',
                         'Line / Loop',
                         'Loop = the tape is a closed loop through all the machines. Line = a straight run: blank tape into the first machine and '
                         'off the end after the last.'],
                        ['Wipe Tape', 'button', 'Erases the whole tape.'],
                        ['CPU',
                         'display',
                         "Live's own average CPU figure for the whole Set, once a second. Top right of the Push screen, under WIPE TAPE in Live."]]},
              {'title': 'The machines',
               'intro': 'Dates, formats and speeds are from the sources below. Most wow, hiss and saturation figures are settings chosen for '
                        'character, not manual figures.',
               'rows': [['Studer J37', '1964, own speed 15 ips', '1964, 4-track on one-inch tape.'],
                        ['Ampex 350', '1953, own speed 15 ips', 'Two-speed quarter-inch studio recorder, early 1950s.'],
                        ['EMI BTR2', '1952, own speed 15 ips', '1952, mono, EMI and BBC.'],
                        ['AEG Magnetophon K2', '1936, own speed 39.4 ips', '1936, 100 cm/s, black oxide tape, before AC bias: hiss and distortion.'],
                        ['Revox A77', '1967, own speed 7.5 ips', '1967-81; 30 Hz-20 kHz and under 0.08 % wow and flutter at 7.5 ips; 61 dB.'],
                        ['Ferrograph Series 4',
                         '1959, own speed 7.5 ips',
                         "Format details not yet checked; its character settings are Claude's own."],
                        ['Uher 4000 Report', '1961, own speed 7.5 ips', '1961 portable, 2.4 / 4.75 / 9.5 / 19 cm/s, 13 cm reels.'],
                        ['Nagra SNS', '1971, own speed 1.875 ips', '3.81 mm tape, 4.75 / 2.38 cm/s, 50 Hz-6 kHz.'],
                        ['Philips EL 3300', '1963, own speed 1.875 ips', '1963, the first cassette recorder, 1 7/8 ips.'],
                        ['TEAC 144 Portastudio', '1979, own speed 3.75 ips', '1979, cassette at 3 3/4 ips, Dolby B.'],
                        ['8-track cartridge player', '1965, own speed 3.75 ips', '1965, 3 3/4 ips endless loop cartridge.'],
                        ['Microcassette dictaphone',
                         '1969, own speed 0.9375 ips',
                         "Format details not yet checked; its character settings are Claude's own."],
                        ['MN-61 wire recorder',
                         '1961, own speed 7.5 ips',
                         '1961, Vilnius; hair-thin wire, 5.5 hours a spool; the machine behind AudioThing Wires.'],
                        ['Webster-Chicago 80', '1947, own speed 24 ips', 'About 1947; wire at 24 ips; knots give short dropouts.'],
                        ['Binson Echorec',
                         '1955, own speed 15 ips',
                         'Records on a spinning magnetic drum, not tape. Its tone does not follow the Speed dial.'],
                        ['Dictaphone Dictabelt',
                         '1947, own speed 7.5 ips',
                         '1947; a stylus presses a groove into a plastic belt; not magnetic, cannot erase. Its tone does not follow the Speed dial. '
                         'Cannot erase: Record behaves as Overdub.'],
                        ['VHS VCR, linear track', '1976, own speed 0.921 ips', 'PAL SP 0.921 ips, about 80 Hz-8 kHz, about 41 dB.'],
                        ['VHS VCR, Hi-Fi track',
                         '1984, own speed 0.921 ips',
                         'FM audio from the spinning video heads: 20 Hz-20 kHz, about 70 dB; head-switching buzz and dropouts as it wears. Its tone '
                         'does not follow the Speed dial.']]}],
 'banks': [{'name': 'Machine 1',
            'encoders': ['1 Machine', '1 Mode', '1 Speed', '1 Distance', '1 Age', '1 Input', '1 Level', '1 Pan'],
            'buttons': ['Loop', 'Lock Pitch', 'Wipe Tape', 'Screen'],
            'note': 'Machine 2 to Machine 6 are the same. The buttons are the same in every bank: **Loop** (button 2), **Lock Pitch** (3), **Wipe '
                    'Tape** (4), **Screen** (8).'},
           {'name': 'Pitch',
            'encoders': ['1 Pitch', '2 Pitch', '3 Pitch', '4 Pitch', '5 Pitch', '6 Pitch', 'Detune', 'Pitch To'],
            'buttons': ['Loop', 'Lock Pitch', 'Wipe Tape', 'Screen']},
           {'name': 'Tape',
            'encoders': ['Tape', 'Keep', 'Wear', 'Noise', 'Capstan', 'Dry', 'Wet', 'Output'],
            'buttons': ['Loop', 'Lock Pitch', 'Wipe Tape', 'Screen']},
           {'name': 'Presets', 'encoders': ['Preset'], 'buttons': ['Loop', 'Lock Pitch', 'Wipe Tape', 'Screen']}],
 'workflow': [{'title': 'how the tape runs',
               'text': 'Machine 1 passes the tape to 2, 2 to 3 and so on; in Loop the last machine in use passes it back to the first. Each gap is '
                       "the Distance set on the machine the tape is leaving, divided by that machine's Speed: 30 inches at 7 1/2 ips is 4 seconds. "
                       'The loop length shown on the Push screen is the sum of the gaps.'},
              {'title': 'who records',
               'text': 'At least one machine needs Input turned up and a mode other than Play, or nothing reaches the tape. One Overdub machine and '
                       'several Play machines is the classic long-delay set-up. A Record machine anywhere in a loop cuts it: nothing gets past its '
                       'erase head.'},
              {'title': 'generation loss',
               'text': 'Set machines to Bounce and each re-records what it plays, with its own treble loss, noise and saturation, for the next. The '
                       'preset Generation Loss runs a Studer down through cassette and microcassette to VHS.'},
              {'title': 'pitch from speed',
               'text': 'Tape recorded at 7 1/2 ips and played by the next machine at 15 comes out an octave up. Round a closed loop the speed '
                       'changes always cancel, so it never runs away. Lock Pitch turns this off and leaves only the delay and tone differences.'},
              {'title': 'pitch dials',
               'text': '**Heard** gives chords: five Play machines at 0, +7, +12, -12 and +19 play one phrase as a stack of fifths and octaves, each '
                       'arriving at its own moment. **Tape** gives spirals: +12 on one machine of a loop climbs an octave every lap until the treble '
                       'loss swallows it; -1 or -2 sinks slowly. The shift uses two crossfading heads, like an old rotating-head pitch changer, so '
                       'large intervals warble.'},
              {'title': 'push 3 screen',
               'text': 'The six machines as small pictures with turning reels, mode, pitch and gap for each, and under them the tape with the sound '
                       "moving along it in each machine's colour. The top line has the loop length, tape stock, where the Pitch dials go and the CPU "
                       'reading.'}],
 'gotchas': ["Nothing is heard until a machine's **Level** is up, and nothing is recorded until a machine has **Input** up and is not on Play.",
             "The tape is mono. Pan places each machine's playback in the stereo output.",
             'A gap cannot be longer than 39.5 seconds; the screen marks a held gap with *max*.',
             'With Keep at 100 and Wear at 0 an overdubbed loop never fades and keeps building. **Wipe Tape** clears it.',
             'Pitch To Tape with Keep high can climb into very high, loud treble before it fades. Bring Wet down first.',
             'Changing Distance, Speed or Capstan while sound is on the tape bends its pitch for a moment as the gap slides to its new length.',
             'The Dictabelt cannot erase, so Record on it behaves as Overdub.',
             "The CPU figure is the whole Set's, not Capstan's alone."],
 'extra_images': [{'file': 'capstan-pitch', 'caption': 'Push, Pitch bank: preset Fifths Choir, Pitch To Heard'},
                  {'file': 'capstan-tape', 'caption': 'Push, Tape bank'},
                  {'file': 'capstan-shimmer', 'caption': 'Push, Machine 1 bank: preset Shimmer Climb, Pitch To Tape'},
                  {'file': 'capstan-row', 'caption': 'The row of machines on the Live face (offline render)'}],
 'sections': [{'label': 'rebuilding',
               'type': 'notes',
               'data': ['`python3 make_engine.py && python3 make_presets.py && python3 build_capstan.py` in the sources folder (needs the Push '
                        'Screen Kit and late70s-shared beside it). Tests: `node tests/test_engine.js` (41 checks), `node tests/test_ctl.js` (20 '
                        'checks).']},
              {'label': 'sources',
               'type': 'plain',
               'data': ['Idea and brief from Simon, 16 Dec 2026: one tape, up to six machines, age, speed, distance in inches, record or '
                        'play-through, tape type, a picture of each machine; real machine names because it is for his use only.',
                        'Machine dates, formats and speeds were checked on 16 Dec 2026 (list in the READ ME in the sources folder). Wow, flutter, '
                        "hiss and saturation amounts are mostly Claude's settings and are not yet taken from service manuals.",
                        'v0.1 (16 Dec) the loop and 18 machines; v0.2 (17 Dec) the Pitch dials, Pitch To, Detune, the CPU reading and four more '
                        'presets.']}]})


# Appended to site_data.py on 18 Dec 2026, replaced 19 Dec 2026: Trunk Call v0.5 (device 74).
# Banks, ranges and the system list are generated from tc_params.py, which also writes them into the .amxd.
ITEMS.append({'slug': 'trunk-call',
 'name': 'Trunk Call',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.5 · systems 19 to 21 are new and untested (19 Dec 2026); v0.4 with the first 18 ran in Live and on Push 3 standalone (Simon, 18 Dec '
           '2026)',
 'folder': 'Trunk Call Device',
 'tagline': 'Your sound sent down one of twenty-one telephone systems, from a 1955 carbon-microphone line to a 2020 video call.',
 'blurb': "The sound is coded the way a real telephone system coded it, sent down a line with that system's faults, and decoded at the far end. "
          'There are undersea cables that lend your pauses to other callers, shortwave links, the first digital trunks, satellite hops, modems, a '
          "fax machine, field radios, scrambler phones, car phones, GSM, internet calls and a conference call with someone's bad connection. Since "
          'v0.5 there are also three that code the spectrum: a starved MP3 radio stream, a Bluetooth earpiece and a low-quality JPEG of the sound. '
          'One Distance dial takes each system from its best day to barely hanging on. Dropouts can run free or lock to the tempo.',
 'facts': {'based on': "the idea of Tapechild's Telecom plug-in, which Simon saw on 17 Dec 2026; an original device, with the systems researched "
                       'from standards and histories',
           'push screen': 'custom (Live 13 / Max 9.2)',
           'version': '0.5',
           'systems': '21',
           'presets': '24'},
 'quickstart': ['Put `Trunk Call v0.5.amxd` on an audio track or after an instrument. It opens on Trunk Carrier at Distance 25.',
                'Turn **System** to walk through the twenty-one systems. The picture and colours change with the era.',
                "Turn **Distance** up to make the line worse in that system's own way.",
                'Press **Drop** for one dropout, or turn **Drops** up for more. Set **Drop Sync** to a note value and start the transport to put '
                'them on the grid.',
                'Try the presets: Robot Clerk (LPC-10 on one note), Stutter Call (GSM repeating frames in time), Handshake (Bell 103 with carrier), '
                'Frozen Meeting, and the new Three Bands Left and Bad Scan.'],
 'controls': [{'title': 'Call',
               'intro': 'Distance is the main dial. Every other dial adds to what Distance gives, so they all start at 0.',
               'rows': [['System',
                         '21 systems',
                         'Which telephone system carries the call. Each has its own coder, band, noise, echo and way of failing.'],
                        ['Distance',
                         '0 - 100 %',
                         "0 is that system on its best day, 100 is barely hanging on. It moves the system's own noise, errors, dropouts, fading, "
                         'echo and clipping together.'],
                        ['Errors',
                         '0 - 100 %',
                         "Extra bit errors on the coded numbers. On the analogue systems it makes clicks. On Net Radio and Bluetooth a band's level "
                         "arrives wrong; on Web JPEG a block's brightness does."],
                        ['Drops',
                         '0 - 100 %',
                         "How often you make the line go, free-running or on the grid (see Drop Sync). At 0 only the system's own drops remain."],
                        ['Noise', '0 - 100 %', 'Extra line noise.'],
                        ['Bleed',
                         '0 - 100 %',
                         "What leaks in: the modem's carrier, a neighbour's call heard upside down, or the GSM buzz, whichever the system has."],
                        ['Mix', '0 - 100 %', 'Dry to wet. The call is mono; the dry signal stays stereo.'],
                        ['Output', '-24 - 12 dB', 'Output level.']]},
              {'title': 'Line',
               'rows': [['Echo', '0 - 100 %', "An extra echo on top of the system's own."],
                        ['Echo Time', '5 - 1500 ms', 'Delay of that echo.'],
                        ['Drift', '-100 - 100 Hz', 'Moves every frequency by the same number of Hz, like a mistuned carrier, so harmonies go sour.'],
                        ['Fade', '0 - 100 %', 'Extra fading.'],
                        ['Weather', '0 - 100 %', 'How fast and how far everything wanders.'],
                        ['Crackle', '0 - 100 %', 'Crackle.'],
                        ['Hum', '0 - 100 %', 'Mains hum.'],
                        ['Clip', '0 - 100 %', 'Cuts the start of each phrase after a pause, as TASI did on the Atlantic cable.']]},
              {'title': 'Coder',
               'rows': [['Rate', '3 - 400 %', "The coder's sample rate as a percentage of the real one. Bell 103 at 3 % is the true 300 bit/s."],
                        ['Bits',
                         '-6 - 6 bits',
                         'Fewer or more bits. On the vocoders, coarser or finer filter numbers. On Net Radio and Bluetooth, the number of levels (1 '
                         'to 128). On Web JPEG, the picture quality.'],
                        ['Burst', '0 - 100 %', 'Errors spread evenly (0) or in clumps (100).'],
                        ['Voice',
                         'Tracked / Monotone / Whisper',
                         'Secure LPC-10 and HF Digital only. **Tracked** follows the pitch of the input, **Monotone** speaks on one note, '
                         '**Whisper** uses noise only.'],
                        ['Monotone', '40 - 400 Hz', 'The note for Monotone.'],
                        ['Band', '50 - 300 %', "Channel width as a percentage of the system's own."],
                        ['Tone', '-100 - 100', 'Darker or brighter earpiece.'],
                        ['Low Keep', '0 - 400 Hz', 'Lows below this frequency go round the call untouched. Good on drums and bass. 0 = off.']]},
              {'title': 'Handset and drops',
               'rows': [['Drive', '-12 - 24 dB', 'Level into the handset.'],
                        ['Carbon', '0 - 100 %', 'Carbon microphone grit.'],
                        ['Compander', '0 - 100 %', 'Compander: squeezes the level before the line and restores it after.'],
                        ['Drop Length', '10 - 800 %', "Length of a dropout as a percentage of the system's own."],
                        ['Drop Sync',
                         'Free / 1/32 / 1/16 / 1/8 / 1/4 / 1/2 / 1 Bar',
                         'Free, or dropouts on a note grid. The grid needs the transport running.'],
                        ['Drop Fill',
                         'Auto / Silence / Noise / Repeat / Carrier / Off',
                         'What you hear while the line is gone. **Auto** is what that system did. **Silence**, **Noise**, **Repeat** (the last '
                         "moment again, fading) or **Carrier** (modem screech) force one. **Off** stops every drop, including the system's own at "
                         'high Distance; the Drop button still works.'],
                        ['Drop Level',
                         '-40 - 6 dB',
                         'Trims the Noise, Carrier and Repeat fills. At 0 dB noise sits about 6 dB under the call and carrier about 9 dB under, '
                         'because both follow the level of the call just before the drop.'],
                        ['Drop', 'button', 'One dropout now.'],
                        ['Hold Line', 'Off / On', 'Loops the last moment until released. With Drop Sync on a note value the loop is that length.'],
                        ['CPU', 'display', "Live's own average CPU figure for the whole Set, once a second."]]},
              {'title': 'The 21 systems',
               'intro': 'Year and audio band, then what it is and where the figures come from. Anything not credited to a source is a setting chosen '
                        'for character.',
               'rows': [['1 Local Loop',
                         '1955, 300 Hz - 3 kHz',
                         'Rotary set, carbon microphone, copper pair. analogue, carbon transmitter, loaded copper pair. Carbon microphone grit, '
                         "mains hum and crackle; all figures are Claude's settings."],
                        ['2 Trunk Carrier',
                         '1950s, 300 Hz - 3.4 kHz',
                         'Long-distance carrier: your call stacked with hundreds. analogue, single sideband, 4 kHz slots, 2600 Hz hangs up. 4 kHz '
                         'channel spacing, 300-3400 Hz voice band; 2600 Hz in-band tone = line idle, voice energy there could drop a call '
                         "(talk-off); pitch offset and crosstalk amounts Claude's settings."],
                        ['3 Atlantic TASI',
                         '1960, 300 Hz - 3.2 kHz',
                         'Undersea cable; your pauses are lent to other callers. analogue, speech interpolation, 74 calls on 37 circuits. TASI on '
                         'TAT-1: at least 17 ms clipped from the start of a talkspurt, plus 0-500 ms freeze-out when busy; 74 conversations on 37 '
                         "circuits; band limits Claude's settings."],
                        ['4 HF Radiophone',
                         '1950s, 300 Hz - 2.7 kHz',
                         "Overseas call by shortwave, single sideband. analogue, shortwave SSB, selective fading. All figures are Claude's "
                         'settings.'],
                        ['5 T1 Digital',
                         '1962, 300 Hz - 3.4 kHz',
                         'First digital trunk: 8000 samples a second, 7 bits. PCM, 7 bit, companded, 8 kHz, 56 kbit/s. 1962, 24 channels, 8000 '
                         'samples/s, D1 bank 7 bits per sample with companding; mu = 100 is from memory, not re-checked.'],
                        ['6 Early Bird',
                         '1965, 300 Hz - 3.4 kHz',
                         'Geostationary satellite: a quarter second each way. analogue, satellite hop, echo suppressor. Echo suppressors mute one '
                         'direction and clip the first syllable; the 540 ms round trip is worked out from the 35,786 km orbit height, the rest '
                         "Claude's settings."],
                        ['7 Bell 103',
                         '1962, 300 Hz - 3 kHz',
                         '300 baud modem: two whistling tones for 1 and 0. 1-bit CVSD, FSK 1270 / 1070 Hz, 300 baud. Originate tones 1270 Hz mark, '
                         '1070 Hz space, 300 bit/s. A real 300 bit/s cannot carry sound, so the 1-bit coder here runs 32 times faster; turn Rate to '
                         '3 % for the true speed.'],
                        ['8 Tactical CVSD',
                         '1970s, 300 Hz - 3 kHz',
                         'Field telephone: 1 bit per sample, shrugs off errors. 1-bit CVSD, 16 kbit/s, military. CVSD: 1 bit per sample, step grows '
                         'when the last 3 bits agree, about 1 ms leaky integrator; TRI-TAC field phones used 16 kbit/s.'],
                        ['9 Group 3 Fax',
                         '1980, 300 Hz - 3.4 kHz',
                         'A fax machine sent your audio as black and white dots. 1-bit dots, 1728 dots a line, V.29 9600 bit/s. V.29: 9600 bit/s, '
                         '2400 baud, 1700 Hz carrier. The sound is turned into 1-bit dots; an error spoils the rest of that scan line and the line '
                         'above is repeated (as fax machines do, from memory).'],
                        ['10 AMPS Cellular',
                         '1983, 300 Hz - 3 kHz',
                         'First-generation car phone: FM radio, static, fades. analogue FM, 30 kHz channels, 2:1 compander. 1983, 30 kHz channels, '
                         "analogue, prone to static and noise; compander, fade speed and mute length Claude's settings."],
                        ['11 Secure LPC-10',
                         '1984, 100 Hz - 3.6 kHz',
                         'Scrambler phone: only pitch, loudness and 10 filter numbers. LPC vocoder, 2400 bit/s, 22.5 ms frames. FED-STD-1015 / FIPS '
                         '137, 1984: 2.4 kbit/s, 22.5 ms frames, 10 coefficients, 8 kHz.'],
                        ['12 V.22bis',
                         '1984, 60 Hz - 3.4 kHz',
                         '2400 bit/s modem: all it holds is 2 bits, 1200 times a second. 2-bit ADPCM, 2400 bit/s, 600 baud QAM. V.22bis: 2400 bit/s, '
                         "600 baud QAM, carriers 1200 and 2400 Hz. The choice of coder is Claude's."],
                        ['13 Cordless',
                         '1992, 300 Hz - 3.4 kHz',
                         'Digital cordless handset wandering out of range. 4-bit ADPCM, 32 kbit/s, 8 kHz. G.721/G.726 ADPCM 32 kbit/s at 8 kHz; DECT '
                         "era Claude's label."],
                        ['14 GSM',
                         '1991, 200 Hz - 3.4 kHz',
                         '2G mobile: 20 ms frames, repeats the last one when lost. RPE-LTP, 13 kbit/s, 20 ms frames. GSM 06.10 Full Rate: RPE-LTP, '
                         '13 kbit/s, 160-sample 20 ms frames, order 8, 8 kHz. Simplified here (no weighting filter). The 217 Hz buzz is from '
                         'memory.'],
                        ['15 V.34',
                         '1994, 60 Hz - 3.4 kHz',
                         '28.8k modem: 4 bits, 7200 times a second, retrains. 4-bit ADPCM, 28.8 kbit/s, trellis QAM. V.34, 1994: up to 28800 bit/s, '
                         "2400-3429 baud. The choice of coder is Claude's."],
                        ['16 VoIP',
                         '2004, 200 Hz - 3.4 kHz',
                         'Internet call: 20 ms packets that arrive, or do not. G.711 PCM, 64 kbit/s, 20 ms packets. G.711: 64 kbit/s PCM at 8 kHz, '
                         "A-law in Europe; lost packets hidden by repeating the last one (G.711 Appendix I). Loss rate and silence gate Claude's "
                         'settings.'],
                        ['17 HF Digital',
                         '2005, 100 Hz - 3.6 kHz',
                         '600 bit/s voice over shortwave: 90 ms at a time. LPC vocoder, 600 bit/s, 90 ms frames. MELPe 600 bit/s (2005) uses 90 ms '
                         'payload intervals. This is plain LPC with frames that long, not MELP itself.'],
                        ['18 Conference',
                         '2020, 80 Hz - 7 kHz',
                         "Video call: noise gate, automatic gain, lost chunks. wideband, 16 kHz, gate + AGC. All figures are Claude's settings."],
                        ['19 Net Radio',
                         '1998, 40 Hz - 5.5 kHz',
                         'MP3 station down a dial-up line: only the loudest bands fit. band coder, MP3 stream, 22 kHz. SHOUTcast (Nullsoft, 1998) '
                         'streamed MP3; MP3 at 16 to 24 kHz sampling is MPEG-2 Layer III; an MP3 frame is 1152 samples and up to 576 spectral lines. '
                         "The coder here is Databend's Codec Starve (24 equal bands, the loudest kept), NOT an MP3 coder; bands kept, levels and "
                         "band limits Claude's settings."],
                        ['20 Bluetooth',
                         '2000s, 20 Hz - 14 kHz',
                         'Wireless earpiece: the sound in bands, the bits shared out. band coder, subbands, 32 kHz. SBC, the codec every Bluetooth '
                         "A2DP device must have: 4 or 8 subbands, adaptive bit allocation, sampling rates 16 to 48 kHz. The coder here is Databend's "
                         "Codec Starve with 24 bands, not SBC itself; all figures are Claude's settings."],
                        ['21 Web JPEG',
                         '1992, 60 Hz - 7 kHz',
                         'Your sound saved as a low-quality picture of its spectrum. JPEG picture, 8 x 8 blocks, 16 kHz. JPEG (ITU-T T.81, September '
                         '1992): pictures coded as 8 x 8 blocks through a cosine transform, then coarsened. Nobody sent telephone calls this way: it '
                         "is Databend's JPEG Spectrogram, the picture being the spectrum over time (8 frames by 8 frequency bins a block). Quality "
                         "and rates Claude's settings."]]}],
 'banks': [{'name': 'Call',
            'encoders': ['System', 'Distance', 'Errors', 'Drops', 'Noise', 'Bleed', 'Mix', 'Output'],
            'buttons': ['Drop', 'Hold Line', 'Screen'],
            'note': 'The buttons are the same in every bank: **Drop** (button 2), **Hold Line** (3), **Screen** (8).'},
           {'name': 'Line',
            'encoders': ['Echo', 'Echo Time', 'Drift', 'Fade', 'Weather', 'Crackle', 'Hum', 'Clip'],
            'buttons': ['Drop', 'Hold Line', 'Screen']},
           {'name': 'Coder',
            'encoders': ['Rate', 'Bits', 'Burst', 'Voice', 'Monotone', 'Band', 'Tone', 'Low Keep'],
            'buttons': ['Drop', 'Hold Line', 'Screen']},
           {'name': 'Handset',
            'encoders': ['Drive', 'Carbon', 'Compander', 'Drop Length', 'Drop Sync', 'Drop Fill', 'Drop Level', '-'],
            'buttons': ['Drop', 'Hold Line', 'Screen']},
           {'name': 'Presets', 'encoders': ['Preset'], 'buttons': ['Drop', 'Hold Line', 'Screen']}],
 'workflow': [{'title': 'the path',
               'text': 'Handset (Drive, Carbon, Compander), band limit, the **coder** at its own sample rate, **errors** on the coded numbers, the '
                       'decoder, the **line** (noise, hum, crackle, bleed, pitch drift, fading, echo), **dropouts**, Tone, out. The call is mono, as '
                       'a telephone line is.'},
              {'title': 'the coders',
               'text': 'Analogue systems have none. T1, VoIP and Conference are companded PCM. Bell 103 and Tactical CVSD send one bit per sample. '
                       "V.22bis, Cordless and V.34 are ADPCM at the modem's or handset's bit rate. Secure LPC-10 and HF Digital are vocoders that "
                       'send only pitch, loudness and filter numbers. GSM is a simplified RPE-LTP with 20 ms frames. Group 3 Fax turns the sound '
                       'into black and white dots, and an error spoils the rest of that scan line.'},
              {'title': 'the spectrum coders (v0.5)',
               'text': 'Net Radio and Bluetooth split each moment of sound into 24 bands and send only the loudest, with coarse levels and no top '
                       'end. Distance takes Net Radio from 9 bands to 3 and Bluetooth from 22 to 5. Web JPEG treats the spectrum over time as a '
                       'picture and coarsens it in 8 x 8 blocks, as a JPEG does; Distance takes its quality from 40 to 4. Both coders are Databend '
                       "2.1.0's (Codec Starve and JPEG Spectrogram, ISC licence), run inside the call so that noise, echo, drops and Hold Line still "
                       'follow them. They are not MP3 or SBC coders, and nobody sent calls as JPEGs.'},
              {'title': 'drops',
               'text': 'Each system drops in its own way and fills the gap with what it really gave you: silence, noise, the last frame repeated, or '
                       'carrier. Drop Fill overrides that, Drop Level trims it, and Drop Length and Drop Sync set how long and when. The screen '
                       'names the failure: NO CARRIER, SEARCHING, PACKET LOSS, RECONNECTING.'},
              {'title': 'things to try',
               'text': 'Hold a 2600 Hz note into Trunk Carrier and the call drops, the fault that blue boxes exploited. Bell 103 with Rate at 3 % is '
                       'the true 300 bit/s. Secure LPC-10 with Voice on Monotone over drums. GSM with Drops up and Drop Sync at 1/16. Low Keep at '
                       '120 Hz keeps a kick drum whole while the rest goes down the line.'},
              {'title': 'push 3 screen',
               'text': "A moving picture of the apparatus on the left, the system's name, year and figures, the last second of the line as a trace "
                       'with error ticks and hatched gaps, and four lamps (Link, Error or Click, Loss, Talk). The bottom strip shows the eight '
                       'encoders of the current bank. The same picture is on the Live face.'}],
 'gotchas': ['The call is mono. Stereo comes back only through Mix.',
             'GSM, Secure LPC-10 and HF Digital come out one frame late (20 to 90 ms), Net Radio about 58 ms, Bluetooth 20 ms and Web JPEG 112 ms '
             'late. That delay is not reported to Live.',
             'The three v0.5 systems cost about twice what GSM does in the offline simulator. Not yet measured on Push.',
             "Drops at 0 does not mean no drops: a high Distance still brings the system's own. Set Drop Fill to Off for none at all.",
             'Drop Sync needs the transport running.',
             'Trunk Carrier hangs up on a strong, steady 2600 Hz. Drop Fill Off stops that too.',
             'The coders behave and fail like the real ones but are not bit-for-bit copies, and the modems do not carry the audio as data: the '
             'carrier you hear is made at the real frequencies.',
             "The CPU figure is the whole Set's, not Trunk Call's alone."],
 'extra_images': [{'file': 'trunk-call-systems', 'caption': 'The twenty-one system pictures, each at two moments (offline render)'},
                  {'file': 'trunk-call-spectrum',
                   'caption': 'Push, v0.5: presets Dial-Up Radio (Net Radio), Out Of Pocket (Bluetooth), Bad Scan (Web JPEG, Coder bank) and the '
                              'preset list'},
                  {'file': 'trunk-call-handshake', 'caption': 'Push, Call bank: preset Handshake (Bell 103)'},
                  {'file': 'trunk-call-gsm', 'caption': 'Push, Call bank: preset No Bars (GSM)'},
                  {'file': 'trunk-call-conference', 'caption': 'Push, Call bank: preset Frozen Meeting (Conference)'},
                  {'file': 'trunk-call-line', 'caption': 'Push, Line bank: preset Ocean Floor (Atlantic TASI)'},
                  {'file': 'trunk-call-coder', 'caption': 'Push, Coder bank: preset Robot Clerk (Secure LPC-10)'},
                  {'file': 'trunk-call-handset', 'caption': 'Push, Handset bank with Drop Level on encoder 7'},
                  {'file': 'trunk-call-face', 'caption': 'The picture panel on the Live face (offline render)'}],
 'sections': [{'label': 'presets',
               'type': 'plain',
               'data': ['Trunk Call, Wrong Number, Ocean Floor, Shortwave Home, Bird Echo, Handshake, True 300 Baud, Fax Me, Car Phone 84, Robot '
                        'Clerk, Whisper Line, Underwater, 8-Bit Trunk, No Bars, Stutter Call, Field Radio, Dead Channel, Frozen Meeting, Dial-Up '
                        'Radio, Buffering, Three Bands Left, Out Of Pocket, Bad Scan, Corrupt File.']},
              {'label': 'rebuilding',
               'type': 'notes',
               'data': ['`python3 make_engine.py && python3 make_presets.py && python3 build_trunkcall.py` in the sources folder (needs the Push '
                        'Screen Kit and late70s-shared beside it). Tests: `node tests/test_engine.js` (90 checks), `node tests/test_xform.js` (31 '
                        "checks, the spectrum coders against ports of Databend's code), `node tests/test_ctl.js` (21 checks). `node "
                        'tests/icon_sheet.js` draws all the pictures.']},
              {'label': 'sources',
               'type': 'plain',
               'data': ["Read on 18 Dec 2026: Tapechild's Telecom product page; Bell 103 tones; Reeve, Voiceband Modem Standards (V.22bis, V.29, "
                        'V.34); the Columbia codec table (G.711, G.726, GSM 06.10, LPC-10); and reference articles on TASI, CVSD, the T-carrier, GSM '
                        'Full Rate, LPC-10, AMPS, single-frequency signalling, echo suppressors, MELPe and packet loss concealment. Links are in the '
                        'READ ME in the sources folder.',
                        "Not re-checked and marked so in the READ ME: the D1 channel bank's mu of 100, the 217 Hz GSM buzz, a fax repeating the line "
                        'above after an error, and the AMPS compander details.',
                        "Read on 19 Dec 2026 for v0.5: Databend 2.1.0's source (frames.rs, stft.rs); SHOUTcast (Nullsoft, 1998); MP3 frame and "
                        'sampling-rate facts (Hydrogenaudio); SBC (Bluetooth A2DP); JPEG, ITU-T T.81 (September 1992). Databend is ISC-licensed, '
                        'Copyright (c) 2026 DATABEND Lab; the notice is in the READ ME.',
                        'v0.1 (18 Dec) the eighteen systems; v0.2 drop fills follow the call, Drop Level, Drop Fill Off; v0.3 and v0.4 the pictures: '
                        'casings that stand out from the panel, and every system animated; v0.5 (19 Dec) Net Radio, Bluetooth and Web JPEG.']}]})

# Appended to site_data.py on 18 Dec 2026: Reverse Clip v1.0 (device 75).
# Bank and buttons read from the .amxd built by build_rev.py.
ITEMS.append({'slug': 'reverse-clip',
 'name': 'Reverse Clip',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v1.0 · working on Push 3 standalone (Simon, 18 Dec 2026)',
 'folder': 'Reverse Clip Device',
 'tagline': 'Reverses an audio clip in its own cell, on Push 3 standalone, with Undo.',
 'blurb': "Push has no Reverse button for audio clips, and Live's clip Reverse isn't on Push at all. This device does that one job. "
          'Pick a track and a cell, press Reverse, and the clip is swapped for a reversed copy in the same cell. The copy is a real WAV '
          'file saved beside the original, so the result is an ordinary clip you can warp, slice, convert or resample. Undo puts the '
          'original back with its settings.',
 'facts': {'push screen': 'custom (Live 13 / Max 9.2)', 'version': '1.0'},
 'quickstart': ['Put `Reverse Clip v1.0.amxd` on any track. It is an audio effect and leaves that track\'s sound alone.',
                'Turn **Track** to the clip\'s track. It counts every track in the Set, left to right, and shows its name.',
                'Turn **Cell** to the clip\'s cell (1 is the top). The screen shows the clip\'s name.',
                'Press **Reverse** (button 2). The status runs Reading, Reversing, Writing, Swapping, Done.',
                'Press **Undo** (button 3) to put the original back.'],
 'controls': [{'title': 'Reverse',
               'rows': [['Track', 'every track, in Set order', 'The track holding the clip. MIDI and group tracks are named but refused.'],
                        ['Cell', '1 - 256', 'The cell (scene) number, 1 at the top.'],
                        ['Status', 'Ready / Reading / Reversing / Writing / Swapping / Done / Undoing / Undone / Failed', 'What the device is doing. A failure is explained on the screen.'],
                        ['Undo Steps', '0 - 16', 'How many reverses can be undone.'],
                        ['Reverse', 'button 2', 'Reverses the picked clip in place.'],
                        ['Undo', 'button 3', 'Undoes the newest reverse first.']]}],
 'banks': [{'name': 'Reverse',
            'encoders': ['Track', 'Cell', 'Status', 'Undo Steps', '-', '-', '-', '-'],
            'buttons': ['Reverse', 'Undo', 'Screen'],
            'note': '**Reverse** is button 2, **Undo** button 3, **Screen** button 8.'}],
 'workflow': [{'title': 'what happens',
               'text': "The clip's file is read into the device, reversed sample by sample, and saved as `<name> rev.wav` beside the original "
                       "(for a recording made on Push, that is the Set's project folder). If that folder can't be written to, it goes in Push's "
                       '`User Library/Samples`. The clip in the cell is then replaced by a new clip made from that file.'},
              {'title': 'what carries over',
               'text': 'Colour, gain, transpose, detune, warp mode and the Warp switch. The name gets " rev" added; reversing it again takes it off. '
                       'On unwarped clips the start, end and loop are mirrored, so the same part of the sound plays, backwards.'},
              {'title': 'undo',
               'text': 'Undo makes a clip from the original file again, with the original name, markers and settings. It keeps up to 16 steps, '
                       'newest first. Both files stay on disk.'}],
 'gotchas': ['On warped clips the Warp switch and mode carry over but the markers are set afresh by Live, so check them.',
             'The Undo list is cleared when the device reloads, for example when the Set is reopened.',
             "Undo only works while the cell still holds the reversed clip. If you've changed that cell, that step is dropped.",
             'MP3 clips can\'t be read on Push. Use WAV or AIFF.',
             'A clip that is playing stops when it is replaced.'],
 'sections': [{'label': 'push 3 screen', 'type': 'plain',
               'data': ['The picked clip\'s name in large type, its track and cell, the status in colour (green when done, orange on a failure), '
                        'a progress bar, the number of undo steps and the last message.']},
              {'label': 'sources', 'type': 'plain',
               'data': ["Live Object Model (Cycling '74, read 18 Dec 2026): Clip.file_path, ClipSlot.create_audio_clip (since Live 11.3.25), "
                        'ClipSlot.delete_clip; Max buffer~ writewave.',
                        'Proven first with Reverse Clip Probe v0.1b on Push 3 standalone, which also tested a route through Simpler\'s own Reverse.']},
              {'label': 'rebuilding', 'type': 'plain',
               'data': ['`python3 build_rev.py` in the device folder rebuilds the .amxd. `node tests/test_ctl.js` runs 26 checks against a fake Live Set.']}]})

# Appended to site_data.py on 19 Dec 2026: Checksum v0.2 (device 76).
# Banks, processors and ranges are generated from ck_params.py, which also writes them into the .amxd.
ITEMS.append({'slug': 'checksum',
 'name': 'Checksum',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.2 · runs, and stays on the beat (Simon, 19 Dec 2026); still being tested',
 'folder': 'Checksum Device',
 'tagline': 'Catches your sound a beat at a time and plays it back bent: corrupted wavelets, shuffled wavesets, crushed bits and a starved spectrum.',
 'blurb': 'A live version of the data-bending editor DATABEND by Spacekid Labs. Databend works on a selection of a sound file; Checksum does the '
          'same to whatever is playing, one tempo-synced chunk at a time, and returns each chunk exactly one chunk late so it stays in time. Four '
          'slots in a row (Wavelet, Time, Degrade, Spectral) each hold one of 47 processors or nothing. Chance decides which chunks are bent, '
          'Roulette swaps processors at random, and Hold keeps bending the same chunk.',
 'facts': {'based on': 'DATABEND 2.1.0 by Spacekid Labs (ISC licence), which Simon found on 18 Dec 2026; the processors, their ranges and defaults '
                       "are Databend's, rewritten for gen~ and live use",
           'push screen': 'custom (Live 13 / Max 9.2)',
           'version': '0.2',
           'processors': '47',
           'presets': '30'},
 'quickstart': ['Put `Checksum v0.2.amxd` on an audio track or after an instrument and start the transport. It opens on Chaos Engine with '
                'quarter-note chunks.',
                'Turn **Wavelet**, **Time**, **Degrade** and **Spectral** to choose a processor for each slot, or Off.',
                "Go to the Shape, Grit and Spectral banks for each processor's three dials. 0 is Databend's default.",
                'Lower **Chance** so only some chunks are bent. Raise **Roulette** for a different processor now and then.',
                'Try the presets: Bad Sector, Shred 16, Vowel Mill, Frozen, Dial-Up, JPEG 5, Smear, All Four.'],
 'controls': [{'title': 'Bend',
               'intro': 'The sound is cut into chunks on the beat. Each chunk is played back one chunk later, bent by up to four processors in a '
                        'row.',
               'rows': [['Chunk',
                         '1/32 / 1/16 / 1/8 / 1/4 / 1/2 / 1 Bar / 2 Bars',
                         'How long a chunk is. The bent sound comes out exactly one chunk late, so it stays in time. Needs the transport running.'],
                        ['Chance', '0 - 100 %', 'How likely each chunk is to be bent. The others pass as chosen by Between.'],
                        ['Wavelet', 'Off + 8 processors', 'Slot 1. Splits the chunk into scales, coarse to fine, and corrupts the numbers.'],
                        ['Time', 'Off + 17 processors', 'Slot 2. Re-reads the chunk: backwards, by waveset, in rolls, grains or at another speed.'],
                        ['Degrade',
                         'Off + 13 processors',
                         'Slot 3. Works on the stream: crushers, folders, a ring modulator, a comb, a plucked string, vowels.'],
                        ['Roulette', '0 - 100 %', 'Chance, per chunk, that each slot in use picks another processor of its own family at random.'],
                        ['Mix', '0 - 100 %', 'Dry to wet.'],
                        ['Output', '-24 - 12 dB', 'Output level.']]},
              {'title': 'Shape and Grit',
               'intro': "Each slot has three dials. A dial is an offset: 0 is Databend's own default for that control, -100 its lowest value, +100 "
                        "its highest. So changing processor never leaves a dial in a silly place. The screens show the control's real name and "
                        'value.',
               'rows': [['Wavelet 1 - 3', '-100 - 100', 'The three controls of the Wavelet processor.'],
                        ['Time 1 - 3', '-100 - 100', 'The three controls of the Time processor.'],
                        ['Degrade 1 - 3', '-100 - 100', 'The three controls of the Degrade processor.'],
                        ['Seed',
                         'New / Fixed',
                         '**New** draws fresh random numbers for every chunk. **Fixed** repeats the same bend until Reroll is pressed.'],
                        ['Between',
                         'Live / Late',
                         'What plays when a chunk is not bent: the live input, or the clean chunk one chunk late (so bent and clean chunks line '
                         'up).'],
                        ['Level Match',
                         'Off / On',
                         'Brings the bent chunk to the loudness of what went in, by at most 4 times, then limits. As Databend does.'],
                        ['Edges', 'Soft / Hard', '2 ms fades at the chunk edges, or hard cuts.'],
                        ['Hold', 'Off / On', 'Keeps re-bending the chunk it holds, with the input ignored.'],
                        ['Reroll', 'button', 'New random numbers now.']]},
              {'title': 'Spectral (v0.2)',
               'intro': 'Slot 4 works on the spectrum, frame by frame. It comes last in the row.',
               'rows': [['Spectral', 'Off + 9 processors', 'Which spectral processor.'],
                        ['Spectral 1 - 3', '-100 - 100', 'Its three controls, as offsets.'],
                        ['Frame Size',
                         'Auto / 512 / 1024 / 2048 / 4096',
                         'Auto uses the frame Databend uses for that processor. Larger frames are finer in pitch and blurrier in time.'],
                        ['Blend', '0 - 100 %', 'How much of the spectral result replaces what the first three slots made.']]},
              {'title': 'Wavelet processors',
               'rows': [['Chaos Engine',
                         'Dropout 0 to 1, default 0.1; Phase 0 to 1, default 0.2; Shuffle 0 to 1, default 0.5',
                         'Coefficients dropped and flipped at random; Shuffle is the chance the scales swap places.'],
                        ['Scale Corruptor',
                         'Dropout 0 to 1, default 0.1; Quantize 1 to 16 bit, default 6; Jitter 0 to 1, default 0.2',
                         'Whole scales dropped or coarsened, and slid sideways in time.'],
                        ['Tree Disruptor',
                         'Prune 0 to 1, default 0.05; Smear 0 to 1, default 0.5',
                         'Small coefficients cut away; scales smeared along themselves.'],
                        ['Chrono-Split',
                         'Level 1 to 8, default 1; Mix 0 to 1, default 1',
                         'One scale of the sound runs backwards while the rest runs forwards.'],
                        ['Resolution Split',
                         'Target (Lows / Highs); Bits 2 to 16 bit, default 2',
                         'Only the fine scales, or only the coarse ones, are crushed.'],
                        ['Entropy Injector',
                         'Flip 0 to 1, default 0.3; Entropy 0 to 1, default 0.02',
                         'Signs flipped and noise written into the coefficients.'],
                        ['Wavelet Hold',
                         'Levels 1 to 8, default 5; Hold 2 to 256, default 64',
                         'Each scale freezes in blocks, its sign alternating.'],
                        ['Sign Crush',
                         'Levels 1 to 8, default 6; Window 8 to 256, default 32; Floor 0 to 1, default 0.15',
                         'Detail keeps only its sign; what is quiet goes.']]},
              {'title': 'Time processors',
               'rows': [['Reverse', 'no dials', 'As in Databend.'],
                        ['Ws Repeat', 'Repeats 1 to 16, default 3', 'Every waveset played several times.'],
                        ['Ws Reverse', 'Group 1 to 64, default 15', 'Groups of wavesets played backwards (Databend: always 15).'],
                        ['Ws Multiply', 'Factor 2 to 16, default 3', 'The start of each waveset, several times over.'],
                        ['Ws Divide', 'Factor 2 to 16, default 2', 'One waveset stretched over the room of several.'],
                        ['Ws Average', 'Group 2 to 4, default 2', 'Neighbouring wavesets averaged (2 to 4 here; Databend to 16).'],
                        ['Shredder',
                         'Slices 4 to 64 /bar, default 16; Reps 1 to 16, default 4; Chance 0 to 1, default 0.5',
                         'Slices that stick on their first grain (slices per bar in Checksum; per second in Databend).'],
                        ['Beat Roll',
                         'Step (1/8 / 1/16 / 1/4); Chance 0 to 1, default 0.3; Decay 0 to 1, default 0.4',
                         'Steps that roll in halves, quarters or eighths.'],
                        ['Stutter', 'Division 2 to 32, default 8', 'The first piece of the chunk, over and over (Databend: always an eighth).'],
                        ['Tape Stop',
                         'Length 10 to 100 %, default 100; Curve 0.2 to 5, default 2',
                         'The chunk slows to a halt (length is a share of the chunk here; seconds in Databend).'],
                        ['Granular Freeze',
                         'Size 10 to 500 ms, default 100; Jitter 0 to 100 %, default 15',
                         'One moment of the chunk, held in grains.'],
                        ['Granular Pitch', 'Pitch -24 to 24 st, default -12; Grain 10 to 200 ms, default 50', 'Grains read faster or slower.'],
                        ['Granular Stretch',
                         'Stretch 1.5 to 10 x, default 2; Grain 10 to 200 ms, default 50',
                         'The start of the chunk, stretched over all of it.'],
                        ['Self-FM',
                         'Index 0.1 to 20, default 1.5; Feedback 0 to 1, default 0.2; Slope (Slope / Direct)',
                         'The sound moves its own playback position.'],
                        ['Doppler', 'Speed 5 to 100 m/s, default 30; Closest 0.5 to 20 m, default 2.5', 'The chunk drives past, left to right.'],
                        ['Half Speed', 'no dials', 'As in Databend.'],
                        ['Double Speed', 'no dials', 'As in Databend.']]},
              {'title': 'Degrade processors',
               'rows': [['BitCrush', 'Bits 1 to 16 bit, default 4', 'As in Databend.'],
                        ['Fold', 'Gain 1 to 50 x, default 10; Folds 1 to 20, default 5', 'As in Databend.'],
                        ['Bit Warp', 'Warp 1 to 20, default 10; Mix 0 to 1, default 1', 'As in Databend.'],
                        ['mu-Law Glitch',
                         'Bitmask 0 to 255, default 42; Chance 0 to 1, default 0.25',
                         '8-bit telephone code with some of its bits flipped.'],
                        ['Chebyshev', 'Order 2 to 32, default 8; Mix 0 to 1, default 0.5', 'As in Databend.'],
                        ['Rate Crush', 'Divide 2 to 32, default 8; Jitter 0 to 1, default 0.35', 'Sample and hold on a wandering clock.'],
                        ['Slew Rubber', 'Slew 0.001 to 0.2, default 0.012; Mix 0 to 1, default 1', 'As in Databend.'],
                        ['Logistic Chaos', 'r 3.5 to 4, default 3.8; Iterations 1 to 8, default 3; Mix 0 to 1, default 0.5', 'As in Databend.'],
                        ['Ring Mod', 'Freq 20 to 5000 Hz, default 440; Depth 0 to 1, default 0.5; Rate 0.1 to 20 Hz, default 2', 'As in Databend.'],
                        ['Feedback',
                         'Freq 30 to 4000 Hz, default 150; Feedback 0.1 to 0.99, default 0.85; Mix 0 to 1, default 0.5',
                         'As in Databend.'],
                        ['Karplus-Strong',
                         'Pitch 40 to 1000 Hz, default 110; Decay 0.5 to 0.99, default 0.95; Mix 0 to 1, default 0.6',
                         'As in Databend.'],
                        ['Phase Scramble',
                         'Stages 2 to 12, default 6; Gain 0.05 to 0.95, default 0.65; Stretch 1 to 10, default 4',
                         'As in Databend.'],
                        ['Formant Vowel', 'Vowel (A / E / I / O / U); Resonance 2 to 25, default 16; Mix 0 to 1, default 1', 'As in Databend.']]},
              {'title': 'Spectral processors',
               'rows': [['Spectral Freeze',
                         'Hold 20 to 5000 ms, default 400; Jitter 0 to 1, default 0.05',
                         'The spectrum is held and released every Hold; Jitter loosens the phases. Frame 2048 on Auto.'],
                        ['Spectral Blur',
                         'Time 0 to 2000 ms, default 200; Bins 0 to 64, default 2',
                         "Each frequency's power smeared over time and over its neighbours. Frame 2048 on Auto."],
                        ['Spectral Gate',
                         'Threshold -80 to -1 dB, default -30; Keep (Loud / Quiet)',
                         'Only the loud frequencies, or only the quiet ones. Frame 2048 on Auto.'],
                        ['Partial Swap',
                         'Partials 2 to 64, default 40; Change 0 to 1, default 0.15',
                         'The strongest partials trade places. Frame 1024 on Auto.'],
                        ['Codec Starve',
                         'Bands 1 to 24, default 5; Levels 1 to 16, default 4; Bandwidth 2 to 20 kHz, default 14',
                         'A codec at an absurd bitrate: the loudest bands only, coarse levels, no top end. Frame 1024 on Auto.'],
                        ['Harmonic Snap',
                         'Root (C / C# / D / D# / E / F / F# / G / G# / A / A# / B); Octave 0 to 5, default 2',
                         'Every partial moved onto the nearest harmonic of the root. Frame 4096 on Auto.'],
                        ['Saw Vocoder',
                         'Root (C / C# / D / D# / E / F / F# / G / G# / A / A# / B); Octave 0 to 4, default 1; Chord (Power / Minor / Major / '
                         'Octaves)',
                         "A chord of saw waves, shaped by the sound's spectrum. Frame 1024 on Auto."],
                        ['JPEG Spectrogram',
                         'Quality 1 to 100, default 50',
                         'The spectrogram compressed as a picture, 8 x 8 blocks of frames and bins. Frame 1024 on Auto.'],
                        ['Block Smear', 'Jitter 0 to 1, default 0.5', 'Blocks cut in eight, each piece slid about. Frame 1024 on Auto.']]}],
 'banks': [{'name': 'Bend',
            'encoders': ['Chunk', 'Chance', 'Wavelet', 'Time', 'Degrade', 'Roulette', 'Mix', 'Output'],
            'buttons': ['Hold', 'Reroll', 'Screen'],
            'note': 'The buttons are the same in every bank: **Hold** (button 2), **Reroll** (3), **Screen** (8).'},
           {'name': 'Shape',
            'encoders': ['Wavelet 1', 'Wavelet 2', 'Wavelet 3', 'Time 1', 'Time 2', 'Time 3', 'Seed', 'Between'],
            'buttons': ['Hold', 'Reroll', 'Screen']},
           {'name': 'Grit',
            'encoders': ['Degrade 1', 'Degrade 2', 'Degrade 3', 'Level Match', 'Edges', '-', '-', '-'],
            'buttons': ['Hold', 'Reroll', 'Screen']},
           {'name': 'Spectral',
            'encoders': ['Spectral', 'Spectral 1', 'Spectral 2', 'Spectral 3', 'Frame Size', 'Blend', '-', '-'],
            'buttons': ['Hold', 'Reroll', 'Screen']},
           {'name': 'Presets', 'encoders': ['Preset'], 'buttons': ['Hold', 'Reroll', 'Screen']}],
 'workflow': [{'title': 'the path',
               'text': 'Capture a chunk on the beat. During the next chunk, play it back through **Wavelet** (the chunk rebuilt from corrupted Haar '
                       'coefficients), **Time** (re-read through up to four taps), **Degrade** (on the stream) and **Spectral** (a short-time '
                       'Fourier transform done inside gen~). Then Level Match, Mix and Output.'},
              {'title': 'staying on the beat',
               'text': 'The spectral slot needs time to work: one frame and a quarter (27 to 107 ms), or more for JPEG Spectrogram. Checksum does '
                       'not report that to Live. Instead it hands each chunk to the spectral slot early by exactly that much, so the result still '
                       'lands on the grid. The cost is that the last 27 to 107 ms of each chunk skips Wavelet and Time. If the chunk is too short '
                       'for the frame, the frame is halved, and if that is not enough the slot is switched off and the screen says CHUNK TOO SHORT.'},
              {'title': 'what was left out',
               'text': "Of Databend's 51 processors, the delays, reverbs, echoes and filter are left out because Simon has those elsewhere, and "
                       'Waveset K-Means is not built. Wavelets are Haar only (Databend also has db4, db8 and a sine packet).'},
              {'title': 'push 3 screen',
               'text': "The four slots side by side, each in its own colour with the processor's name and its three controls by their real names and "
                       'values, the captured chunk and the bent result as traces with a playhead, and the bottom strip for the current bank. The '
                       'Presets bank shows the list of thirty.'}],
 'gotchas': ["Nothing is bent until the transport runs: chunks are cut on Live's beat.",
             'The bent sound is one chunk late by design. With Between on Live, clean chunks are not late, so the two can overlap or leave a gap at '
             'a change; Late lines them up.',
             'JPEG Spectrogram takes no part in Roulette, and Roulette is ignored for the spectral slot while it is chosen (its delay is longer than '
             "the others').",
             "Formant Vowel is very quiet, as it is in Databend. Chaos Engine's Shuffle can be about 12 dB louder with Level Match off.",
             'Level Match corrects less at the very start of a chunk.',
             'Spectral Gate measures against the loudest frequency so far in the chunk; Databend uses the whole selection.'],
 'extra_images': [{'file': 'checksum-spectral', 'caption': 'Push, Spectral bank: preset Frozen (Spectral Freeze)'},
                  {'file': 'checksum-presets', 'caption': 'Push, Presets bank: the thirty presets'},
                  {'file': 'checksum-face', 'caption': 'The picture panel on the Live face (offline render)'}],
 'sections': [{'label': 'presets',
               'type': 'plain',
               'data': ['Checksum, Bad Sector, Backmask, Wave Stutter, Octave Under, Insect, Chrono Split, Crushed Highs, Block Hold, Sign Only, '
                        'Entropy, Shred 16, Roll Call, Halt, Frozen Grain, Drive By, Self Aware, Vowel Mill, Plucked, Roulette, Frozen, Fog, Loud '
                        'Only, Partial Swap, Dial-Up, Snap To A, Saw Choir, JPEG 5, Smear, All Four.']},
              {'label': 'rebuilding',
               'type': 'notes',
               'data': ['`python3 make_engine.py && python3 make_spectral.py && python3 make_presets.py && python3 build_checksum.py` in the sources '
                        'folder (needs the Push Screen Kit and late70s-shared beside it). Tests: `node tests/test_engine.js` (76 checks), `node '
                        'tests/test_spectral.js` (46), `node tests/test_chain.js` (35), `node tests/test_ctl.js` (32). Most compare the engine with '
                        "line-by-line ports of Databend's Rust code."]},
              {'label': 'sources',
               'type': 'plain',
               'data': ['DATABEND 2.1.0 by Spacekid Labs: https://databend.spacekidlabs.com/ and its source at '
                        'https://github.com/SpacekidLabs/data-bend (read 18 and 19 Dec 2026). Published under the ISC licence, Copyright (c) 2026 '
                        'DATABEND Lab; the full notice is in the READ ME beside the device.',
                        'v0.1 (18 Dec 2026) Wavelet, Time and Degrade slots; v0.2 (19 Dec) the Spectral slot, after a small probe device showed the '
                        'transform costs about one CPU point.']}]})

# Appended to site_data.py on 20 Dec 2026: Parity v0.2 (device 77).
# Banks come from py_params.py (which also writes them into the .amxd); processors and ranges from Databend's own catalogue inside the device.
ITEMS.append({'slug': 'parity',
 'name': 'Parity',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.2 · works on Push 3 standalone (Simon, 20 Dec 2026)',
 'folder': 'Parity Device',
 'tagline': 'Load a sample, bend any slice of it with one of 51 data-bending processors, undo, keep the result, play it from the pads.',
 'blurb': "The editor to Checksum's live effect. Parity runs the data-bending editor DATABEND by Spacekid Labs inside a Push instrument: its own "
          'code, unchanged, so all 51 processors sound exactly as they do in Databend. Slice a sample, pick a slice from the pads, audition a bend, '
          'apply it, undo it, roll the dice, and save the result as a new WAV into the library and the current project.',
 'facts': {'based on': 'DATABEND 2.1.0 by Spacekid Labs (ISC licence); its Rust library compiled unchanged to WebAssembly and run inside the device, '
                       'checked bit for bit against the native build',
           'push screen': 'custom (Live 13 / Max 9.2)',
           'version': '0.2',
           'processors': '51',
           'voices': '8',
           'loads': 'WAV and AIFF, up to 10 minutes'},
 'quickstart': ['Put `Parity v0.2.amxd` on a MIDI track. In Live, drop a WAV or AIFF on the Sample box. On Push: Swap, lower-left button to Sample, '
                'pick a file.',
                'Play the pads from C1: each is a slice. The last pad played is the selection. **Grid** (More bank) changes how many slices there '
                'are.',
                'Turn **Processor**, then the **Ctl** dials. Set **Hear Mode** to Auto to hear each change, or press **Hear** on Bent.',
                "Press **Apply**. Don't like it: **Undo**. Feeling lucky: **Dice**.",
                'Press **Save**. The file appears under Samples > Parity on Push at once.'],
 'controls': [{'title': 'Bend',
               'intro': 'Load a sample, choose a slice, choose a processor, press Apply. Everything can be undone.',
               'rows': [['Slice',
                         '1 - 64',
                         'Which slice is selected. With Pads on Slices and Pad Selects on, the last pad you played becomes the selection.'],
                        ['Span', '1 - 64', 'How many slices the selection covers, from Slice onwards.'],
                        ['Processor', '51 processors', "One of Databend's processors, in its four families: Degrade, Time, Spectral, Wavelet."],
                        ['Ctl 1 - 6',
                         '0 - 100 %',
                         "The chosen processor's own controls. The screens show each control's real name and value. A dial covers the whole range "
                         'Databend allows. Each processor remembers its settings. (Ctl 5 and 6 are on the More bank.)'],
                        ['Scope',
                         'Selection / Each Slice / Each Varied / Each Random',
                         'What Apply covers. **Selection**: the selected slices. **Each Slice**: every slice by itself, same settings. **Each '
                         'Varied**: every slice, new random settings each. **Each Random**: every slice, a different random processor each.'],
                        ['Apply', 'button', 'Bends the sound. One undo step.'],
                        ['Undo / Redo', 'buttons', "Databend's history, up to 100 steps. Slices travel with the sound."],
                        ['Dice', 'button', 'Bends the selection with a random processor and random settings.'],
                        ['Hear', 'button', 'Plays the selection, or the bend you are about to apply (see Hear Mode).'],
                        ['Save', 'button', 'Writes the whole sound as a 24-bit WAV named `<sample> bent 01.wav`, 02 and so on.']]},
              {'title': 'More and Setup',
               'rows': [['Grid',
                         'Off / 2 / 4 / 8 / 16 / 32 / 64 / Transients',
                         'Cuts the sample into equal slices, or at detected hits (Transients, at most 64).'],
                        ['Dice From', 'Any / Degrade / Time / Spectral / Wavelet', 'Limits Dice to one family.'],
                        ['Hear Mode',
                         'As Is / Bent / Auto',
                         'What the Hear button plays. **As Is**: the selection as it stands. **Bent**: the selection through the current processor, '
                         'with nothing changed and no undo step. **Auto**: the same, by itself, a third of a second after you stop turning a Ctl '
                         'dial or change processor. Apply then gives exactly what you heard.'],
                        ['Keep Length',
                         'Off / On',
                         'Some processors return more or less sound than they were given, which moves everything after the selection off the grid. '
                         'On, a bend is cut or padded to the length it replaces, so no slice moves.'],
                        ['Stereo', 'Linked / Split', 'Linked makes the same random choices for both channels; Split lets them differ.'],
                        ['Edges', 'Faded / Hard', 'A short fade on the joins of a bend, or the clicks left in.'],
                        ['Pad Selects', 'Off / On', 'Whether playing a pad also selects its slice.'],
                        ['Save To',
                         'Library / Project / Both',
                         "Library is `Samples/Parity` in the User Library. Project is `Samples/Parity` in the current Set's project, once the Set "
                         "has been saved. With Both, the Set remembers the project's copy."]]},
              {'title': 'Play',
               'intro': 'Eight voices play the sample from the pads.',
               'rows': [['Pads',
                         'Slices / Chromatic',
                         'Slices: C1 is slice 1 and so on up. Chromatic: the selection, pitched, with C3 the original pitch.'],
                        ['Transpose', '-24 - 24 st', 'Pitch in semitones.'],
                        ['Fine', '-50 - 50 ct', 'Pitch in cents.'],
                        ['Attack', '0 - 2000 ms', 'Fade in.'],
                        ['Release', '2 - 5000 ms', 'Fade out after the pad is let go (Gate and Loop).'],
                        ['Mode', 'One Shot / Gate / Loop', 'Play to the end, play while held, or loop while held.'],
                        ['Velocity', '0 - 100 %', 'How much velocity changes the level. 0: every hit at full level.'],
                        ['Volume', '-36 - 6 dB', 'Output level.']]},
              {'title': 'Degrade processors (14)',
               'intro': 'Controls, with the range and default Databend gives them.',
               'rows': [['BitCrush', '1 control', 'Bit Depth 1 to 16, default 4.'],
                        ['Fold', '2 controls', 'Gain 1 to 50, default 10; Folds 1 to 20, default 5.'],
                        ['Bit Warp', '2 controls', 'Warp 1.0 to 20.0, default 10.0; Mix 0.00 to 1.00, default 1.00.'],
                        ['Shredder',
                         '3 controls',
                         'Slice Divisor 4 to 64, default 16; Repetitions 1 to 16, default 4; Chance 0.00 to 1.00, default 0.50.'],
                        ['mu-Law Glitch', '2 controls', 'Bitmask (XOR) 0 to 255, default 42; Glitch Chance 0.00 to 1.00, default 0.25.'],
                        ['Chebyshev', '2 controls', 'Order 2 to 32, default 8; Mix 0.00 to 1.00, default 0.50.'],
                        ['Ws Repeat', '1 control', 'Repeats 1 to 16, default 3.'],
                        ['Ws Reverse', 'none', 'Nothing to set.'],
                        ['Ws Multiply', '1 control', 'Multiply Factor 2 to 16, default 3.'],
                        ['Ws Divide', '1 control', 'Divide Factor 2 to 16, default 2.'],
                        ['Ws Average', '1 control', 'Group Size 2 to 16, default 2.'],
                        ['Codec Starve',
                         '4 controls',
                         'Bands Kept 1 to 24, default 5; Levels 1 to 16, default 4; Bandwidth (kHz) 2.0 to 20.0, default 14.0; Frame Size (1024 / '
                         '512 / 2048).'],
                        ['Rate Crush', '2 controls', 'Rate Divide 2 to 32, default 8; Clock Jitter 0.00 to 1.00, default 0.35.'],
                        ['Slew Rubber', '2 controls', 'Max Slew 0.001 to 0.200, default 0.012; Dry/Wet Mix 0.00 to 1.00, default 1.00.']]},
              {'title': 'Time processors (18)',
               'rows': [['Reverse', 'none', 'Nothing to set.'],
                        ['Ring Mod',
                         '3 controls',
                         'Freq (Hz) 20 to 5000, default 440; Mod Depth 0.00 to 1.00, default 0.50; Mod Rate (Hz) 0.1 to 20.0, default 2.0.'],
                        ['Feedback',
                         '3 controls',
                         'Freq (Hz) 30 to 4000, default 150; Feedback 0.10 to 0.99, default 0.85; Mix 0.00 to 1.00, default 0.50.'],
                        ['Tape Stop', '2 controls', 'Duration (s) 0.1 to 5.0, default 1.0; Curve 0.2 to 5.0, default 2.0.'],
                        ['Delay',
                         '3 controls',
                         'Time (ms) 10 to 2000, default 250; Feedback 0.00 to 0.90, default 0.50; Mix 0.00 to 1.00, default 0.50.'],
                        ['Reverb', '2 controls', 'Room Size 0.10 to 0.99, default 0.70; Mix 0.00 to 1.00, default 0.40.'],
                        ['Shimmer Delay',
                         '4 controls',
                         'Delay Time (ms) 50 to 1000, default 190; Pitch Shift (Semitones) -12 to 12, default -12; Feedback 0.00 to 0.95, default '
                         '0.85; Dry/Wet Mix 0.00 to 1.00, default 0.60.'],
                        ['Phase Scramble',
                         '3 controls',
                         'Filter Cascade Stages 2 to 12, default 6; Feedback Gain (g) 0.05 to 0.95, default 0.65; Delay Line Multiplier 1 to 10, '
                         'default 4.'],
                        ['Self-FM Mod',
                         '3 controls',
                         'Modulation Index 0.1 to 20.0, default 1.5; Feedback Amount 0.00 to 1.00, default 0.20; Slope Modulate (Slope (High pass) / '
                         'Direct Amplitude).'],
                        ['Logistic Chaos',
                         '3 controls',
                         'Chaos (r) 3.50 to 4.00, default 3.80; Iterations 1 to 8, default 3; Dry/Wet Mix 0.00 to 1.00, default 0.50.'],
                        ['Karplus-Strong',
                         '3 controls',
                         'Pitch (Hz) 40 to 1000, default 110; Resonance / Decay 0.50 to 0.99, default 0.95; Dry/Wet Mix 0.00 to 1.00, default 0.60.'],
                        ['Granular Stretch', '2 controls', 'Stretch Factor 1.5 to 10.0, default 2.0; Grain Size (ms) 10 to 200, default 50.'],
                        ['Granular Pitch', '2 controls', 'Pitch (Semitones) -24 to 24, default -12; Grain Size (ms) 10 to 200, default 50.'],
                        ['Granular Freeze', '2 controls', 'Freeze Size (ms) 10 to 500, default 100; Jitter (%) 0 to 100, default 15.'],
                        ['Beat Roll',
                         '4 controls',
                         'Tempo (BPM) 40 to 300, default 120; Step (1/8 / 1/16 / 1/4); Chance 0.00 to 1.00, default 0.30; Roll Decay 0.00 to 1.00, '
                         'default 0.40.'],
                        ['Tape Echo',
                         '6 controls',
                         'Tempo (BPM) 40 to 300, default 120; Echo Time (3/16 (dotted 1/8) / 1/8 / 1/4 / 1/16 / 3/8); Feedback 0.00 to 0.95, default '
                         '0.72; Tone 0.05 to 1.00, default 0.45; Wobble 0.00 to 1.00, default 1.00; Dry/Wet Mix 0.00 to 1.00, default 0.60.'],
                        ['Ping-Pong',
                         '4 controls',
                         'Tempo (BPM) 40 to 300, default 120; Echo Time (1/8 / 3/16 (dotted 1/8) / 1/4 / 1/16); Feedback 0.00 to 0.95, default 0.62; '
                         'Dry/Wet Mix 0.00 to 1.00, default 0.80.'],
                        ['Doppler', '2 controls', 'Speed (m/s) 5 to 100, default 30; Closest (m) 0.5 to 20.0, default 2.5.']]},
              {'title': 'Spectral processors (9)',
               'rows': [['Block Smear',
                         '3 controls',
                         'Window Size 256 to 4096, default 1024; Jitter 0.00 to 1.00, default 0.50; Mix 0.00 to 1.00, default 0.70.'],
                        ['Filter',
                         '3 controls',
                         'Type (1=LP,-1=HP) -1 to 1, default 1; Freq (Hz) 50 to 15000, default 2000; Q 0.1 to 30.0, default 1.0.'],
                        ['Formant Vowel',
                         '3 controls',
                         'Vowel Formant (A (Father) / E (Red) / I (See) / O (Over) / U (Blue)); Filter Resonance (Q) 2 to 25, default 16; Dry/Wet '
                         'Mix 0.00 to 1.00, default 1.00.'],
                        ['Spectral Freeze',
                         '4 controls',
                         'Window Size (2048 / 512 / 1024 / 4096 / 8192); Hold (ms) 20 to 5000, default 400; Phase Jitter 0.00 to 1.00, default 0.05; '
                         'Dry/Wet Mix 0.00 to 1.00, default 1.00.'],
                        ['Spectral Blur',
                         '4 controls',
                         'Window Size (2048 / 512 / 1024 / 4096 / 8192); Time (ms) 0 to 2000, default 200; Frequency (bins) 0 to 64, default 2; '
                         'Dry/Wet Mix 0.00 to 1.00, default 1.00.'],
                        ['Spectral Gate',
                         '4 controls',
                         'Window Size (2048 / 512 / 1024 / 4096 / 8192); Threshold (dB) -80 to -1, default -30; Keep (Loud Bins / Quiet Bins); '
                         'Dry/Wet Mix 0.00 to 1.00, default 1.00.'],
                        ['Partial Swap',
                         '4 controls',
                         'Window Size (2048 / 512 / 1024 / 4096 / 8192); Partials 2 to 64, default 40; Reshuffle Chance 0.00 to 1.00, default 0.15; '
                         'Dry/Wet Mix 0.00 to 1.00, default 1.00.'],
                        ['Harmonic Snap',
                         '4 controls',
                         'Root (C / C# / D / D# / E / F / F# / G / G# / A / A# / B); Octave 0 to 5, default 2; Dry/Wet Mix 0.00 to 1.00, default '
                         '1.00; Frame Size (4096 / 2048 / 8192).'],
                        ['Saw Vocoder',
                         '5 controls',
                         'Root (C / C# / D / D# / E / F / F# / G / G# / A / A# / B); Octave 0 to 4, default 1; Chord (Power (1 5 8) / Minor / Major '
                         '/ Octaves); Smoothing (bins) 1 to 24, default 6; Dry/Wet Mix 0.00 to 1.00, default 1.00.']]},
              {'title': 'Wavelet processors (10)',
               'rows': [['Chaos Engine',
                         '4 controls',
                         'Wavelet Basis (Haar (Blocky) / Daubechies-4 / Daubechies-8 / Sine-Basis (Tonal)); Dropout 0.00 to 1.00, default 0.10; '
                         'Phase Corruption 0.00 to 1.00, default 0.20; Packet Shuffle 0.00 to 1.00, default 0.50.'],
                        ['Scale Corruptor',
                         '4 controls',
                         'Wavelet Basis (Haar (Blocky) / Daubechies-4 / Daubechies-8 / Sine-Basis (Tonal)); Subband Dropout 0.00 to 1.00, default '
                         '0.10; Quantize Bits 1 to 16, default 6; Scale Jitter 0.00 to 1.00, default 0.20.'],
                        ['Tree Disruptor',
                         '3 controls',
                         'Wavelet Basis (Haar (Blocky) / Daubechies-4 / Daubechies-8 / Sine-Basis (Tonal)); Pruning Threshold 0.00 to 1.00, default '
                         '0.05; Coefficient Smear 0.00 to 1.00, default 0.50.'],
                        ['Chrono-Split',
                         '3 controls',
                         'Wavelet Basis (Haar (Blocky) / Daubechies-4 / Daubechies-8 / Sine-Basis (Tonal)); Target Level 1 to 8, default 1; Dry/Wet '
                         'Mix 0.00 to 1.00, default 1.00.'],
                        ['Resolution Split',
                         '3 controls',
                         'Wavelet Basis (Haar (Blocky) / Daubechies-4 / Daubechies-8 / Sine-Basis (Tonal)); Target Band (1=Highs, 0=Lows) 0 to 1, '
                         'default 1; Bit Depth 2 to 16, default 2.'],
                        ['Entropy Injector',
                         '3 controls',
                         'Wavelet Basis (Haar (Blocky) / Daubechies-4 / Daubechies-8 / Sine-Basis (Tonal)); Coefficient Flip 0.00 to 1.00, default '
                         '0.30; Entropy Injection 0.00 to 1.00, default 0.02.'],
                        ['Waveset K-Means',
                         '4 controls',
                         'Segmentation (Wavesets (Zero-Crossings) / FFT Windows / Wavelet Windows); Clustering Algorithm (K-Means++ / Fuzzy C-Means '
                         '/ BIRCH (Fast) / OPTICS (Density) / Spectral Approximation); Clusters per Sec 1 to 20, default 8; Feature Weight 0.0 to '
                         '2.0, default 1.0.'],
                        ['JPEG Spectrogram', '2 controls', 'JPEG Quality 1 to 100, default 50; Frame Size (1024 / 512 / 2048).'],
                        ['Wavelet Hold',
                         '3 controls',
                         'Wavelet Basis (Haar (Blocky) / Daubechies-4 / Daubechies-8 / Sine-Basis (Tonal)); Levels Held 1 to 8, default 5; Hold '
                         '(coefficients) 2 to 256, default 64.'],
                        ['Sign Crush',
                         '4 controls',
                         'Wavelet Basis (Haar (Blocky) / Daubechies-4 / Daubechies-8 / Sine-Basis (Tonal)); Levels 1 to 8, default 6; Window 8 to '
                         '256, default 32; Floor 0.00 to 1.00, default 0.15.']]}],
 'banks': [{'name': 'Bend',
            'encoders': ['Slice', 'Span', 'Processor', 'Ctl 1', 'Ctl 2', 'Ctl 3', 'Ctl 4', 'Scope'],
            'buttons': ['Apply', 'Undo', 'Redo', 'Dice', 'Save', 'Hear', 'Screen'],
            'note': 'The buttons are the same in every bank: **Apply** (button 2), **Undo** (3), **Redo** (4), **Dice** (5), **Save** (6), **Hear** '
                    '(7), **Screen** (8).'},
           {'name': 'More',
            'encoders': ['Ctl 5', 'Ctl 6', 'Grid', 'Dice From', 'Hear Mode', 'Keep Length', 'Stereo', 'Edges'],
            'buttons': ['Apply', 'Undo', 'Redo', 'Dice', 'Save', 'Hear', 'Screen']},
           {'name': 'Play',
            'encoders': ['Pads', 'Transpose', 'Fine', 'Attack', 'Release', 'Mode', 'Velocity', 'Volume'],
            'buttons': ['Apply', 'Undo', 'Redo', 'Dice', 'Save', 'Hear', 'Screen']},
           {'name': 'Setup',
            'encoders': ['Pad Selects', 'Save To', '-', '-', '-', '-', '-', '-'],
            'buttons': ['Apply', 'Undo', 'Redo', 'Dice', 'Save', 'Hear', 'Screen']}],
 'workflow': [{'title': 'how it is built',
               'text': "A Node script inside the device holds the sound and the undo history and runs Databend's library. After every change it "
                       "writes a work file, which the pads' sampler (a small gen~ engine) loads. Pad notes go straight to the sampler, not through "
                       'the script, so timing does not depend on the editor.'},
              {'title': 'audition',
               'text': 'The bent selection is rendered into a second small buffer with its own voice, so it neither disturbs the pads nor waits for '
                       'the sample to reload. The audition and the Apply that follows use the same random choices, so what you heard is what you '
                       'get.'},
              {'title': 'off the grid',
               'text': 'Four processors can change the length of what they are given: Ws Repeat and Granular Stretch (longer), Ws Average and '
                       'Waveset K-Means (slightly shorter). Others keep the length but move the hits inside the selection (Reverse, Shredder, Beat '
                       'Roll, Tape Stop, the delays and the granular ones). Keep Length deals with the first kind; the second is the processor doing '
                       'its job.'},
              {'title': 'push 3 screen',
               'text': "The sample with its slices and the selection in the colour of the processor's family, playheads for the pads and the "
                       'audition, the processor with its six controls by their real names and values, what was last done, SAVED or UNSAVED, the undo '
                       'step, and the bottom strip for the current bank.'}],
 'gotchas': ['Bends you have not saved are lost when the Set is closed. The screen shows UNSAVED in amber until you save.',
             'Save To Project needs the Set to have been saved first; until then the file goes to the library and the screen says so.',
             "On Push the project's copy is written (Live's browser on a computer shows it) but does not appear in Push's own Current Project "
             'browser (20 Dec 2026). The library copy does.',
             'Parity has no warping: it plays and saves the sample at its own speed.',
             'MP3 is refused. AIFF with compression is refused, apart from the plain kinds.',
             'Long samples take memory: every undo step of a long stereo file is large. A 10 minute file used 1.6 GB in an offline test.',
             'The audition is always of the selection, whatever Scope says.',
             'After swapping in a new version on Push, restart Push or use a fresh track.'],
 'extra_images': [{'file': 'parity-more', 'caption': 'Push, More bank: an audition playing (Hear Mode on Auto, Keep Length on)'},
                  {'file': 'parity-play', 'caption': 'Push, Play bank, after Save'},
                  {'file': 'parity-transients', 'caption': 'Push: Grid on Transients'},
                  {'file': 'parity-face', 'caption': 'The picture panel on the Live face (offline render)'}],
 'sections': [{'label': 'rebuilding',
               'type': 'notes',
               'data': ['`python3 make_engine.py && python3 build_parity.py` in the sources folder (needs the Push Screen Kit beside it). The '
                        "WebAssembly core: `cargo build --release --target wasm32-unknown-unknown` in `wasm/`, with Databend 2.1.0's source. Tests: "
                        '`node tests/test_node.js` (155 checks), `test_restart.js` (6), `test_ctl.js` (54), `test_engine.js` (38), and '
                        '`native_cmp.js` (all 51 processors bit for bit against the native build).']},
              {'label': 'sources',
               'type': 'plain',
               'data': ['DATABEND 2.1.0 by Spacekid Labs: https://databend.spacekidlabs.com/ and its source at '
                        'https://github.com/SpacekidLabs/data-bend (read 18 to 20 Dec 2026). Published under the ISC licence, Copyright (c) 2026 '
                        'DATABEND Lab; the full notice is in the READ ME beside the device.',
                        'v0.1 (20 Dec 2026) the editor and the pads; v0.2 (20 Dec) audition before Apply, Keep Length and Save To, all asked for by '
                        'Simon after trying v0.1 on Push.']}]})

# Appended to site_data.py on 22 Dec 2026: Relais v0.4 (device 78).
# Banks and ranges come from rl_params.py.
ITEMS.append({'slug': 'relais',
 'name': 'Relais',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.5 · complete (Simon, 23 Dec 2026)',
 'folder': 'Relais Device',
 'tagline': 'A 1950s-studio event network: clocks, a word generator, tone generators and logic set each other off through pins you place on the '
            'pads.',
 'blurb': 'One thing triggers another. Eight modules, after the test equipment of the 1950s electronic studios, pass events to each other through an '
          "8 x 8 pin grid that you patch on Push's pads. Each event carries a value that can retune what it reaches, and each module waits its own "
          'Delay before passing it on, so short chains of pins make rhythms, arpeggios and chain reactions in the bleep-and-blip style of the '
          'Cologne studio.',
 'facts': {'based on': 'the idea of the 1950s studios (NWDR Cologne): pulse and sine generators, noise, relays and counters wired together; the '
                       "Studie II scale (5^(1/25), from Stockhausen's Studie II, 1954)",
           'push screen': 'custom (Live 13 / Max 9.2)',
           'version': '0.5',
           'modules': '8',
           'pins': '64 (one per pad)',
           'presets': '14'},
 'quickstart': ['Put `Relais v0.5.amxd` on a MIDI track. Erste Studie plays straight away.',
                'Press **Patch** (button 3). The pads are now the grid: **rows send**, **columns receive**, in the order Takt A, Takt B, Wort, '
                'Sinus, Puls, Rauschen, Zufall, Zaehler.',
                'Choose **Pin Kind** and **Pin Chance** on the Patch bank, then tap a pad to place a pin. Tap it again to remove it; hold it and '
                'turn an encoder to change it.',
                'Load **Leer** (the empty preset) and try **Takt A -> Sinus, Fire** with A Rate 1/4: a four-to-the-floor kick.',
                'Everything stopped? Press **Restart** (button 5).'],
 'controls': [{'title': 'Buttons',
               'intro': 'The same in every bank except Memories.',
               'rows': [['Run', 'button 2', 'Starts and stops both clocks.'],
                        ['Patch',
                         'button 3',
                         'Turns the 64 pads into the patch grid (Relais must be the selected device). The screen shows PADS = PATCH GRID.'],
                        ['Kick', 'button 4', 'Sets off the Kick To module once, by hand.'],
                        ['Restart',
                         'button 5',
                         'Everything stopped? Opens every module, puts pitches, word, counter and clock speeds back to the start and fires both '
                         'clocks. Pins are kept.'],
                        ['Clear', 'button 7', 'Removes every pin. Only works while Patch is on.'],
                        ['Screen', 'button 8', 'The custom Push screen on or off.']]},
              {'title': 'Network',
               'intro': 'The whole network: scale, density, echo, hall, output.',
               'rows': [['Scale',
                         'Free / Semitone / Whole Tone / Studie II / Harmonic',
                         'The steps that Range counts in. **Free**: smooth, semitone-sized but not rounded. **Semitone**. **Whole Tone**. **Studie '
                         "II**: 5^(1/25), about 1.11 semitones, the scale of Stockhausen's Studie II (1954). **Harmonic**: the harmonic series above "
                         "each voice's Pitch."],
                        ['Density', '0 - 100 %', "Scales every pin's chance at once. Lower = sparser network."],
                        ['Echo Time', '1/16 ... 1 Bar (7 choices)', 'Ping-pong tape echo time, in beats.'],
                        ['Echo Feedback', '0 - 95 %', 'How long the echoes last.'],
                        ['Echo Mix', '0 - 100 %', 'Echo level.'],
                        ['Hall', '0 - 100 %', 'Hall reverb level.'],
                        ['Hall Size', '0 - 100 %', 'Hall size and length.'],
                        ['Output', '-24 - 6 dB', 'Output level.']]},
              {'title': 'Patch',
               'intro': 'Pins and how the pads behave.',
               'rows': [['Pin Kind',
                         'Fire / Play / Pitch / Gate / Reset',
                         "The kind new pins get: **Fire** (set it off), **Play** (retune with the sender's value, then set off), **Pitch** (retune "
                         'only; on a clock: speed x1/4 to x4; on Zufall: its chance; on Zaehler: N), **Gate** (shut it, or open it again; a shut '
                         'module shows AUS), **Reset** (back to its start, and open).'],
                        ['Pin Chance',
                         '0 - 100 %',
                         'The chance new pins get. Hold a lit pad and turn Pin Kind or Pin Chance to change just that pin.'],
                        ['Kick To', 'Takt A ... Zaehler (8 choices)', 'The module the Kick button sets off.'],
                        ['Keys',
                         'Off / Fire / Play Word / Play Sine / Play Pulse / Play Noise',
                         'With Patch off, what the pads do. **Off**. **Fire**: white keys set off modules 1 to 8. **Play Word / Sine / Pulse / '
                         'Noise**: notes play that voice at their pitch and start its chain.'],
                        ['Grid Colours',
                         'Off / Rows / Columns',
                         'Dull module colours on the empty pads and the screen grid, so rows and columns are easy to find (Takt yellow, Wort red, '
                         'Sinus orange, Puls green, Rauschen blue, Zufall violet, Zaehler pink). **Rows**: by sender. **Columns**: by receiver. '
                         '**Off**: dark pads. Not stored in presets.']]},
              {'title': 'Clocks',
               'intro': 'Takt A and Takt B, the two clocks (TAKT = clock).',
               'rows': [['A Rate', '4 Bars ... 5/8 (15 choices)', "Takt A's tick rate, following Live's tempo. Its first tick comes at once."],
                        ['A Jitter', '0 - 100 %', "Loosens Takt A's timing."],
                        ['A Delay', '1 - 2000 ms', 'How long Takt A waits before passing its tick on.'],
                        ['B Rate',
                         '4 Bars ... 5/8 (15 choices)',
                         "Takt B's tick rate, including odd divisions (3/16, 5/16, 7/16, 5/8) for cross-rhythms."],
                        ['B Jitter', '0 - 100 %', "Loosens Takt B's timing."],
                        ['B Delay', '1 - 2000 ms', 'How long Takt B waits before passing its tick on.']]},
              {'title': 'Word',
               'intro': 'Wort, the word generator: a 16-bit pattern that is also a rhythm.',
               'rows': [['Bits 1-4',
                         '.... ... XXXX (16 choices)',
                         'Four bits of the 16-bit word (X = 1, dot = 0). Each Fire steps one bit; only a 1 sounds and passes the event on.'],
                        ['Bits 5-8', '.... ... XXXX (16 choices)', 'The next four bits.'],
                        ['Bits 9-12', '.... ... XXXX (16 choices)', 'The next four bits.'],
                        ['Bits 13-16', '.... ... XXXX (16 choices)', 'The last four bits.'],
                        ['Word Length', '1 - 16', 'How many bits the word uses before it starts again.'],
                        ['Word Delay', '1 - 2000 ms', 'How long Wort waits before passing an event on.']]},
              {'title': 'Word Tone',
               'intro': 'How Wort sounds when a 1 bit plays.',
               'rows': [['Word Pitch',
                         '20 - 8000 Hz',
                         "The voice's base pitch (for Noise: the band centre). Play and Pitch pins retune upwards from here."],
                        ['Word Range',
                         '0 - 24 steps',
                         "How many Scale steps an incoming value of 1 retunes the voice by. Takt A's 8-step staircase with Range 7 = one step per "
                         'tick.'],
                        ['Word Decay', '5 - 4000 ms', 'How long each blip rings.'],
                        ['Word Level', '0 - 100 %', 'Voice level.'],
                        ['Word Pan', 'L100 - R100', 'Stereo position.']]},
              {'title': 'Sine',
               'intro': 'Sinus, the sine voice.',
               'rows': [['Sine Pitch',
                         '20 - 8000 Hz',
                         "The voice's base pitch (for Noise: the band centre). Play and Pitch pins retune upwards from here."],
                        ['Sine Range',
                         '0 - 24 steps',
                         "How many Scale steps an incoming value of 1 retunes the voice by. Takt A's 8-step staircase with Range 7 = one step per "
                         'tick.'],
                        ['Sine Decay', '5 - 4000 ms', 'How long each blip rings.'],
                        ['Tube', '0 - 100 %', 'Tube-style warmth on the sine.'],
                        ['Glide', '0 - 1000 ms', 'Glide time between pitches.'],
                        ['Sine Level', '0 - 100 %', 'Voice level.'],
                        ['Sine Pan', 'L100 - R100', 'Stereo position.'],
                        ['Sine Delay', '1 - 2000 ms', 'How long the voice waits after sounding before passing the event on.']]},
              {'title': 'Pulse',
               'intro': 'Puls, the pulse voice.',
               'rows': [['Pulse Pitch',
                         '20 - 8000 Hz',
                         "The voice's base pitch (for Noise: the band centre). Play and Pitch pins retune upwards from here."],
                        ['Pulse Range',
                         '0 - 24 steps',
                         "How many Scale steps an incoming value of 1 retunes the voice by. Takt A's 8-step staircase with Range 7 = one step per "
                         'tick.'],
                        ['Pulse Decay', '5 - 4000 ms', 'How long each blip rings.'],
                        ['Width', '3 - 50 %', 'Pulse width.'],
                        ['Ring', '0 - 100 %', 'Ring-modulates the pulse by the sine.'],
                        ['Pulse Level', '0 - 100 %', 'Voice level.'],
                        ['Pulse Pan', 'L100 - R100', 'Stereo position.'],
                        ['Pulse Delay', '1 - 2000 ms', 'How long the voice waits after sounding before passing the event on.']]},
              {'title': 'Noise',
               'intro': 'Rauschen, noise through a band filter.',
               'rows': [['Noise Pitch',
                         '20 - 8000 Hz',
                         "The voice's base pitch (for Noise: the band centre). Play and Pitch pins retune upwards from here."],
                        ['Noise Range',
                         '0 - 24 steps',
                         "How many Scale steps an incoming value of 1 retunes the voice by. Takt A's 8-step staircase with Range 7 = one step per "
                         'tick.'],
                        ['Noise Decay', '5 - 4000 ms', 'How long each blip rings.'],
                        ['Band', '0 - 100 %', 'How narrow the noise band is (higher = more pitched).'],
                        ['Noise Level', '0 - 100 %', 'Voice level.'],
                        ['Noise Pan', 'L100 - R100', 'Stereo position.'],
                        ['Noise Delay', '1 - 2000 ms', 'How long the voice waits after sounding before passing the event on.']]},
              {'title': 'Logic',
               'intro': 'Zufall (random relay) and Zaehler (counter).',
               'rows': [['Random Chance', '0 - 100 %', 'How often Zufall passes an event on. It sends a fresh random value each time.'],
                        ['Random Delay', '1 - 2000 ms', 'How long Zufall waits before passing an event on.'],
                        ['Count Steps', '1 - 16', 'Zaehler (counter) passes on every Nth event; this is N.'],
                        ['Count Delay', '1 - 2000 ms', 'How long Zaehler waits before passing an event on.']]}],
 'banks': [{'name': 'Network',
            'encoders': ['Scale', 'Density', 'Echo Time', 'Echo Feedback', 'Echo Mix', 'Hall', 'Hall Size', 'Output'],
            'buttons': ['Run', 'Patch', 'Kick', 'Restart', '-', 'Clear', 'Screen'],
            'note': 'The buttons are the same in every bank except Memories: **Run** (button 2), **Patch** (3), **Kick** (4), **Restart** (5), **Clear** (7), '
                    '**Screen** (8).'},
           {'name': 'Patch',
            'encoders': ['Pin Kind', 'Pin Chance', 'Kick To', 'Keys', 'Grid Colours', '-', '-', '-'],
            'buttons': ['Run', 'Patch', 'Kick', 'Restart', '-', 'Clear', 'Screen']},
           {'name': 'Clocks',
            'encoders': ['A Rate', 'A Jitter', 'A Delay', 'B Rate', 'B Jitter', 'B Delay', '-', '-'],
            'buttons': ['Run', 'Patch', 'Kick', 'Restart', '-', 'Clear', 'Screen']},
           {'name': 'Word',
            'encoders': ['Bits 1-4', 'Bits 5-8', 'Bits 9-12', 'Bits 13-16', 'Word Length', 'Word Delay', '-', '-'],
            'buttons': ['Run', 'Patch', 'Kick', 'Restart', '-', 'Clear', 'Screen']},
           {'name': 'Word Tone',
            'encoders': ['Word Pitch', 'Word Range', 'Word Decay', 'Word Level', 'Word Pan', '-', '-', '-'],
            'buttons': ['Run', 'Patch', 'Kick', 'Restart', '-', 'Clear', 'Screen']},
           {'name': 'Sine',
            'encoders': ['Sine Pitch', 'Sine Range', 'Sine Decay', 'Tube', 'Glide', 'Sine Level', 'Sine Pan', 'Sine Delay'],
            'buttons': ['Run', 'Patch', 'Kick', 'Restart', '-', 'Clear', 'Screen']},
           {'name': 'Pulse',
            'encoders': ['Pulse Pitch', 'Pulse Range', 'Pulse Decay', 'Width', 'Ring', 'Pulse Level', 'Pulse Pan', 'Pulse Delay'],
            'buttons': ['Run', 'Patch', 'Kick', 'Restart', '-', 'Clear', 'Screen']},
           {'name': 'Noise',
            'encoders': ['Noise Pitch', 'Noise Range', 'Noise Decay', 'Band', 'Noise Level', 'Noise Pan', 'Noise Delay', '-'],
            'buttons': ['Run', 'Patch', 'Kick', 'Restart', '-', 'Clear', 'Screen']},
           {'name': 'Logic',
            'encoders': ['Random Chance', 'Random Delay', 'Count Steps', 'Count Delay', '-', '-', '-', '-'],
            'buttons': ['Run', 'Patch', 'Kick', 'Restart', '-', 'Clear', 'Screen']},
           {'name': 'Presets',
            'encoders': ['Preset', '-', '-', '-', '-', '-', '-', '-'],
            'buttons': ['Run', 'Patch', 'Kick', 'Restart', '-', 'Clear', 'Screen']}],
 'workflow': [{'title': 'modules',
               'text': '**TAKT A / TAKT B** (clock): tick at their Rate and send a staircase 0 to 1 in 8 steps. **WORT** (word): a 16-bit word; each '
                       'Fire steps a bit, only a 1 sounds and passes on, so the word is a rhythm; it sends its next 3 bits as a value. **SINUS** '
                       '(sine), **PULS** (pulse), **RAUSCHEN** (noise): voices that sound when set off and send their own pitch on. **ZUFALL** '
                       '(random): passes on at Random Chance with a fresh random value. **ZAEHLER** (counter): passes on every Nth event.'},
              {'title': 'pins',
               'text': 'One pin per pad, with a kind and a chance. **Fire** red, **Play** orange, **Pitch** blue, **Gate** green, **Reset** violet: '
                       'the same colours on the pads, the screen grid and the arcs. A pad flashes when its row fires.'},
              {'title': 'retuning',
               'text': 'A Play or Pitch pin moves the receiver up by value x Range steps of the Scale, rounded to whole steps (except Free). Range '
                       'belongs to the receiving voice, so every pin into it shares it.'},
              {'title': 'push 3 screen',
               'text': 'The eight modules as boxes (German name, English word, icon), every pin drawn as an arc coloured by kind, flashing as events '
                       'pass, AUS on a shut module, a mini grid mirroring the pads, and the values of the current bank.'},
              {'title': 'presets',
               'text': 'Erste Studie, Kettenreaktion, Zaehlwerk, Impulse, Studie II, Rueckkopplung, Telegraf, Gatter, Funkenflug, Elektronenhirn, '
                       'Echokammer, Morsezeichen, Obertoene, Leer. Each one sets all 64 pins. Leer is empty, for patching from scratch.'}],
 'gotchas': ['Patch only takes the pads while Relais is the selected device; select another device and the pads go back to notes.',
             'With Patch on, the track gets no notes from the pads.',
             'A Gate pin can shut a whole chain down (AUS). Restart opens everything again.',
             "Grid Colours uses dull entries from Push's fixed pad palette, picked from a photo; how dim they look on the pads is untested.",
             'Pins are saved with the Set and in Push device presets, and every built-in preset replaces all 64.'],
 'extra_images': [{'file': 'relais-patch', 'caption': 'Push, Patch bank with Patch on: arcs for every pin and the mini grid in Grid Colours Rows'},
                  {'file': 'relais-chain', 'caption': 'Push: the Kettenreaktion preset, a chain of arcs'},
                  {'file': 'relais-logic', 'caption': 'Push, Logic bank (Zufall and Zaehler in focus)'},
                  {'file': 'relais-face', 'caption': 'The Live face: grid (click a cell for a pin, drag for chance) and the arcs (offline render)'}],
 'sections': [{'label': 'rebuilding',
               'type': 'notes',
               'data': ['`python3 make_engine.py && python3 make_presets.py && python3 build_relais.py` in the sources folder (needs the Push Screen '
                        'Kit and late70s-shared beside it). Tests: `node tests/test_engine.js` (48) and `node tests/test_ctl.js` (35).']},
              {'label': 'sources',
               'type': 'plain',
               'data': ['Studie II scale: Wikipedia, "Studie II" (81 pitches from 100 Hz, ratio 5^(1/25)).',
                        'v0.1 (21 Dec 2026) first build; v0.2 Restart; v0.3 Grid Colours; v0.4 English words and icons on the module boxes; v0.5 patch memories. All '
                        'asked for by Simon after trying it on Push. An illustrated A4 patching guide (PDF) is beside the device.']}]})

# Appended to site_data.py on 22 Dec 2026: Messwand v0.2 (device 79).
# Banks and ranges come from mw_params.py.
ITEMS.append({'slug': 'messwand',
 'name': 'Messwand',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.2 · played by Simon (Dec 2026); the v0.2 Loop step is untested',
 'folder': 'Messwand Device',
 'tagline': "Hainbach's wall of test equipment as one effect: sine and word generators, a scanner, tube amp, stepped filters, lock-in and event "
            'recorder, with feedback round the lot.',
 'blurb': '"Messwand" means measuring wall. Hainbach makes music from old laboratory and broadcast test equipment patched together with BNC cables. '
          'Messwand puts eight of those units in one fixed patch with a feedback cable round the whole wall, because on Push the fun is in the '
          'connections and the feedback between them. The Scanner is the patch bay: its 8 steps pick which source plays, in time with Live.',
 'facts': {'based on': "the units on Hainbach's test-equipment wall, as he describes them in interviews and video notes (see sources); all internal "
                       'numbers are my settings, no manuals were found',
           'push screen': 'custom (Live 13 / Max 9.2)',
           'version': '0.2',
           'units': '8',
           'presets': '24',
           'in / out': 'mono in, stereo out'},
 'quickstart': ['Put `Messwand v0.2.amxd` on an audio track. **Clean Wall** passes audio through unchanged.',
                'Raise **Sine** on the Wall bank to hear the Tone Generator (440 Hz).',
                'Try the presets: **Self Oscillation**, **Octave Pings** (press **Ping**), **Lock-in Beats** (Lissajous figures on the scope), '
                '**Scanner Steps** (with the transport running).',
                'Set **Scan** and the eight Scanner channels to build your own patch; turn on units with their On switches.',
                'Keep your monitors down when Feedback and Amp gain are both high.'],
 'controls': [{'title': 'Buttons',
               'intro': 'The same in every bank.',
               'rows': [['Ping', 'button 2', 'Sends a short click into the wall, which makes the filters ring.'],
                        ['Hold', 'button 3', "Freezes the Event Recorder's memory."],
                        ['Screen', 'button 8', 'The custom Push screen on or off.']]},
              {'title': 'Wall',
               'intro': 'The sources, the Scanner speed, the feedback loop and the output.',
               'rows': [['Input', '0 - 100 %', "Level of the track's audio into the wall."],
                        ['Sine Level', '0 - 100 %', 'Level of the Tone Generator.'],
                        ['Words Level', '0 - 100 %', 'Level of the Word Generator.'],
                        ['Noise Level', '0 - 100 %', 'Level of the noise source.'],
                        ['Scan Rate',
                         'Off / 1/32 / 1/16 / 1/8 / 1/4 / 1/2 / 1 Bar / 2 Bars',
                         "How long each Scanner step lasts, locked to Live's beat (free-running when the transport stops). **Off**: no scanning, all "
                         'four sources are mixed at their levels.'],
                        ['Feedback',
                         '0 - 110 %',
                         "How much of the wall's output goes back into the start (the blue cable). Above 100 % on purpose. Loud with the Amp: watch "
                         'your monitors.'],
                        ['Mix', '0 - 100 %', 'Dry / wet.'],
                        ['Output', '-24 - 12 dB', 'Output level.']]},
              {'title': 'Sine',
               'intro': 'Tone Generator (tube sine generator).',
               'rows': [['Sine Mode',
                         'Fixed / Beat / Wobble',
                         '**Fixed**. **Beat**: beat-frequency-oscillator style, six times the drift, and below 60 Hz the waveform bends. **Wobble**: '
                         'swept up and back in time with Live.'],
                        ['Frequency', '10 - 20000 Hz', 'Tone Generator pitch.'],
                        ['Fine', '-100 - 100', 'Fine tune.'],
                        ['Drift', '0 - 100 %', 'Slow tube-style pitch drift.'],
                        ['Tube', '0 - 100 %', 'Tube warmth.'],
                        ['Sweep Range', '0 - 10', 'How far Wobble sweeps.'],
                        ['Sweep Rate', '1/16 / 1/8 / 1/4 / 1/2 / 1 Bar / 2 Bars / 4 Bars / 8 Bars', 'How fast Wobble sweeps, in time with Live.'],
                        ['Square', '0 - 100 %', 'Blends towards a square wave.']]},
              {'title': 'Words',
               'intro': 'Word Generator (HP 8006A style).',
               'rows': [['Bits 1-4', '16 patterns (.... to XXXX)', 'Four bits of the 16-bit word (X = on).'],
                        ['Bits 5-8', '16 patterns (.... to XXXX)', 'The next four bits.'],
                        ['Bits 9-12', '16 patterns (.... to XXXX)', 'The next four bits.'],
                        ['Bits 13-16', '16 patterns (.... to XXXX)', 'The last four bits.'],
                        ['Word Length', '1 - 16', 'How many bits before the word repeats.'],
                        ['Clock',
                         '1/64 ... 10 kHz (14)',
                         'Bit rate: note values synced to Live, or audio rates (20 Hz to 10 kHz) where the word becomes a buzzy pitched tone.'],
                        ['Pulse Width', '2 - 100 %', 'Width of each pulse.'],
                        ['Pulse Mode', 'RZ / NRZ / Bipolar', '**RZ** (return to zero), **NRZ** (held), **Bipolar** (+ and -).']]},
              {'title': 'Scanner',
               'intro': 'The 8-step multiplexer: the patch bay of the wall.',
               'rows': [['Channel 1', 'Skip / Off / Input / Sine / Words / Noise / Mix / Loop', 'What plays on step 1.'],
                        ['Channel 2', 'Skip / Off / Input / Sine / Words / Noise / Mix / Loop', 'What plays on step 2.'],
                        ['Channel 3', 'Skip / Off / Input / Sine / Words / Noise / Mix / Loop', 'What plays on step 3.'],
                        ['Channel 4', 'Skip / Off / Input / Sine / Words / Noise / Mix / Loop', 'What plays on step 4.'],
                        ['Channel 5', 'Skip / Off / Input / Sine / Words / Noise / Mix / Loop', 'What plays on step 5.'],
                        ['Channel 6', 'Skip / Off / Input / Sine / Words / Noise / Mix / Loop', 'What plays on step 6.'],
                        ['Channel 7', 'Skip / Off / Input / Sine / Words / Noise / Mix / Loop', 'What plays on step 7.'],
                        ['Channel 8', 'Skip / Off / Input / Sine / Words / Noise / Mix / Loop', 'What plays on step 8.'],
                        ['Choices',
                         '',
                         '**Skip** removes the step (shorter pattern). **Off**: a silent step. **Input / Sine / Words / Noise**: that source at its '
                         "Wall level (a source at 0 % is silent). **Mix**: all four. **Loop**: the wall's own output back in at full strength, so "
                         'the previous step carries on and the Amp, filters and Recorder keep reworking it.']]},
              {'title': 'Amp',
               'intro': 'Tube Selective Amplifier.',
               'rows': [['Amp', 'Off / On', 'Selective Amplifier on / off.'],
                        ['Amp Gain', '0 - 60 dB', 'Up to +60 dB.'],
                        ['Amp Freq', '20 - 16000 Hz', 'Centre or corner frequency.'],
                        ['Resonance', '0 - 100 %', 'Push it high and the amp self-oscillates; the UEBERSTEUERT (overload) lamp lights.'],
                        ['Amp Mode', 'Band / Low / High', 'Band, low or high pass.'],
                        ['Amp Tube', '0 - 100 %', 'Tube overdrive.'],
                        ['Amp Level', '-24 - 12 dB', 'Level after the amp.']]},
              {'title': 'Octaves',
               'intro': 'Octave Filter set (B&K 1613 style).',
               'rows': [['Octaves', 'Off / On', 'Octave Filter on / off.'],
                        ['Band', '31.5 ... 16k (10)', 'The octave band, 31.5 Hz to 16 kHz.'],
                        ['Impedance', '0 - 100 %', 'How sharply the band rings.'],
                        ['Clicks', '0 - 100 %', 'Level of the switch clicks when the band changes.'],
                        ['Band Step',
                         'Hold / Up / Down / Random / Bounce',
                         '**Hold**, or step the band **Up**, **Down**, **Random** or **Bounce** in time with Live.'],
                        ['Step Rate', '1/32 / 1/16 / 1/8 / 1/4 / 1/2 / 1 Bar', 'How often Band Step moves.'],
                        ['Octave Level', '-24 - 24 dB', 'Level after the filter.']]},
              {'title': 'Filters',
               'intro': 'Stepped High / Low Pass (Wandel & Goltermann style).',
               'rows': [['Filters', 'Off / On', 'High / Low Pass on / off.'],
                        ['Highpass', '20 ... 20k (31)', 'Stepped in 31 third-octave steps, 20 Hz to 20 kHz.'],
                        ['Lowpass', '20 ... 20k (31)', 'The same steps.'],
                        ['Ring', '0 - 100 %', 'How much the dials ring at their pitch.'],
                        ['Slope', '12 dB / 24 dB / 48 dB', '12, 24 or 48 dB per octave.']]},
              {'title': 'Lock-in',
               'intro': 'Lock-in Amplifier.',
               'rows': [['Lock-in', 'Off / On', 'Lock-in Amplifier on / off.'],
                        ['Reference',
                         'Internal / Sine Gen / Words',
                         'What the signal is multiplied by: **Internal** oscillator, the **Sine Gen**, or the **Words**.'],
                        ['Ref Freq',
                         '0.1 - 16000 Hz',
                         'Internal reference frequency. 0.1 to 5 Hz gives a barber-pole drift with Shift; above about 50 Hz it turns clangorous.'],
                        ['Phase', '0 - 360', 'Reference phase.'],
                        ['Time Constant',
                         '0.01 - 1000 ms',
                         'How much the output is smoothed. Short (0.1 to 1 ms) for choppy effects, long for slow sweeps.'],
                        ['Lock Output',
                         'X / Y / Magnitude / Phase / Shift Up / Shift Down',
                         '**X / Y** (stereo, draws Lissajous figures), **Magnitude**, **Phase**, **Shift Up** or **Shift Down** (frequency '
                         'shifting).'],
                        ['Sensitivity', '0 - 40 dB', 'Input gain into the lock-in.'],
                        ['Lock Mix', '0 - 100 %', 'Lock-in dry / wet.']]},
              {'title': 'Recorder',
               'intro': 'Event Recorder (B&K 7502 style).',
               'rows': [['Recorder', 'Off / On', 'Event Recorder on / off.'],
                        ['Rec Time', '1/32 ... 4 s (16)', 'Delay time: synced note values or 50 ms to 4 s.'],
                        ['Rec Feedback', '0 - 100 %', 'Echo repeats.'],
                        ['Rec Pitch', '-24 - 24 st', 'Pitch heads, plus or minus 24 semitones.'],
                        ['Sample Rate', '1000 - 48000 Hz', '1 to 48 kHz.'],
                        ['Rec Bits', '2 - 16', '2 to 16 bits.'],
                        ['Rec Mix', '0 - 100 %', 'Recorder level.']]}],
 'banks': [{'name': 'Wall',
            'encoders': ['Input', 'Sine Level', 'Words Level', 'Noise Level', 'Scan Rate', 'Feedback', 'Mix', 'Output'],
            'buttons': ['Ping', 'Hold', '-', '-', '-', '-', 'Screen'],
            'note': 'The buttons are the same in every bank: **Ping** (button 2), **Hold** (3), **Screen** (8).'},
           {'name': 'Sine',
            'encoders': ['Sine Mode', 'Frequency', 'Fine', 'Drift', 'Tube', 'Sweep Range', 'Sweep Rate', 'Square'],
            'buttons': ['Ping', 'Hold', '-', '-', '-', '-', 'Screen']},
           {'name': 'Words',
            'encoders': ['Bits 1-4', 'Bits 5-8', 'Bits 9-12', 'Bits 13-16', 'Word Length', 'Clock', 'Pulse Width', 'Pulse Mode'],
            'buttons': ['Ping', 'Hold', '-', '-', '-', '-', 'Screen']},
           {'name': 'Scanner',
            'encoders': ['Channel 1', 'Channel 2', 'Channel 3', 'Channel 4', 'Channel 5', 'Channel 6', 'Channel 7', 'Channel 8'],
            'buttons': ['Ping', 'Hold', '-', '-', '-', '-', 'Screen']},
           {'name': 'Amp',
            'encoders': ['Amp', 'Amp Gain', 'Amp Freq', 'Resonance', 'Amp Mode', 'Amp Tube', 'Amp Level', '-'],
            'buttons': ['Ping', 'Hold', '-', '-', '-', '-', 'Screen']},
           {'name': 'Octaves',
            'encoders': ['Octaves', 'Band', 'Impedance', 'Clicks', 'Band Step', 'Step Rate', 'Octave Level', '-'],
            'buttons': ['Ping', 'Hold', '-', '-', '-', '-', 'Screen']},
           {'name': 'Filters',
            'encoders': ['Filters', 'Highpass', 'Lowpass', 'Ring', 'Slope', '-', '-', '-'],
            'buttons': ['Ping', 'Hold', '-', '-', '-', '-', 'Screen']},
           {'name': 'Lock-in',
            'encoders': ['Lock-in', 'Reference', 'Ref Freq', 'Phase', 'Time Constant', 'Lock Output', 'Sensitivity', 'Lock Mix'],
            'buttons': ['Ping', 'Hold', '-', '-', '-', '-', 'Screen']},
           {'name': 'Recorder',
            'encoders': ['Recorder', 'Rec Time', 'Rec Feedback', 'Rec Pitch', 'Sample Rate', 'Rec Bits', 'Rec Mix', '-'],
            'buttons': ['Ping', 'Hold', '-', '-', '-', '-', 'Screen']},
           {'name': 'Presets', 'encoders': ['Preset', '-', '-', '-', '-', '-', '-', '-'], 'buttons': ['Ping', 'Hold', '-', '-', '-', '-', 'Screen']}],
 'workflow': [{'title': 'signal path',
               'text': 'Input, Tone Generator, Word Generator and Noise -> Scanner (8 steps) -> Selective Amp -> Octave Filter -> High / Low Pass -> '
                       'Lock-in -> Event Recorder -> out, with Feedback from the end back to the start. Every unit after the Scanner has its own On '
                       'switch.'},
              {'title': 'the units',
               'text': "**Tone Generator**: after the Rohde & Schwarz-style tube sine generator (Hainbach's first purchase) · **Word Generator**: "
                       'after the HP 8006A word generator · **Scanner**: after the Brüel & Kjær 2811 multiplexer · **Selective Amplifier**: after '
                       'the Rohde & Schwarz tube measuring amplifiers (his "crown jewels") · **Octave Filter**: after the Brüel & Kjær 1613 octave '
                       'filter set · **High / Low Pass**: after the Wandel & Goltermann Hoch/Tiefpass filters · **Lock-in Amplifier**: after the '
                       'cyclotron-lab lock-in behind Joranalogue x Hainbach Collide 4 · **Event Recorder**: after the Brüel & Kjær 7502 digital '
                       'event recorder.'},
              {'title': 'push 3 screen',
               'text': 'Page 1 shows the whole wall (eight units with BNC cables and moving dots, the blue feedback cable) and a green oscilloscope. '
                       'Pages 2-9 show one unit large with the scope: sine dial and readout, 16 bit switches with LEDs, VU meter with overload lamp, '
                       'rotary band selector, red LED recorder display. Page 10 is the preset list. In X / Y mode the lock-in draws Lissajous '
                       'figures.'},
              {'title': 'presets',
               'text': 'Clean Wall, Warm-Up Sine, Beat Frequency, Wobble Sweep, Word Rhythm, Microsound, Octave Pings, Ringing Dials, Lock-in Beats, '
                       'Shift Up, Barber Down, Magnitude Fuzz, Nuclear Hum, Scanner Steps, Feedback Tones, Self Oscillation, Event Echo, Pitch Echo '
                       'Up, Tape Of Dots, Noise Bands, Telemetry, Chopper Lock, Cyclotron, Totem.'}],
 'gotchas': ['High Feedback with high Amp gain is loud on purpose (held under about +9 dB by saturation). Watch your monitor level.',
             'A Scanner step plays its source at the Wall-bank level: if Sine is at 0 %, a Sine step is silent.',
             'Feedback is added on every Scanner step, not only on Loop steps.',
             'When the transport stops, the Scanner and synced units keep going on a free-running clock.',
             "Mono in, stereo out (the lock-in's X / Y gives the stereo)."],
 'extra_images': [{'file': 'messwand-scanner', 'caption': 'Push, Scanner bank'},
                  {'file': 'messwand-words', 'caption': 'Push, Words bank (preset Word Rhythm)'},
                  {'file': 'messwand-octaves', 'caption': 'Push, Octaves bank (preset Octave Pings)'},
                  {'file': 'messwand-lockin', 'caption': 'Push, Lock-in bank: X / Y Lissajous on the scope'},
                  {'file': 'messwand-recorder', 'caption': 'Push, Recorder bank (preset Event Echo)'},
                  {'file': 'messwand-face', 'caption': 'The Live face: the wall with live cables and the oscilloscope (offline render)'}],
 'sections': [{'label': 'recipes',
               'type': 'notes',
               'data': ['**Gate sequencer.** Scan 1/16, Input 100 %. Ch 1 Input, Ch 2 Off, Ch 3 Input, Ch 4 Input, Ch 5 Off, Ch 6 Input, Ch 7-8 '
                        'Skip: a 6-step chopper, 3 against 4.',
                        '**Tone and hiss.** Sine and Noise about 60 %. Ch 1 Sine, Ch 2 Noise, rest Skip, Scan 1/8. Amp on: Band, Reso 85-95 %, Gain '
                        '+20 dB, Freq a fifth above the sine. The noise steps make the amp ring its own note.',
                        '**Random octave pings.** Ch 1 Noise, Ch 2-4 Off, Scan 1/8. Octaves on, Band Step Random, Step Rate 1/16, Impedance high. '
                        'Add Filters Ring for more.',
                        '**Lock-in chopper.** Scanner Off, Input up. Lock-in on, Ref Words, Output X / Y, Time Constant 0.1-1 ms. Words like X.X. / '
                        "XX.. at Clock 1/16: the bits flip your audio's polarity in rhythm, a hard stereo chop.",
                        '**Frequency-shifted drums.** Lock-in on, Ref Internal, Output Shift Up or Down. Ref Freq 0.1-5 Hz: barber-pole drift; above '
                        'about 50 Hz: clangorous, like ring mod with a pitch offset.',
                        '**Kicked self-oscillation.** Feedback 60-80 %, Amp Gain about +30 dB, Reso about 95 % (it sings by itself). Input on one '
                        'step in four, Off on the others; Octaves Band Step Up. Monitors down.',
                        '**Data tones.** Words 70 %, Clock at an audio rate (200 Hz-2 kHz): the bits become a pitched buzz. Alternate Words and Sine '
                        'steps at 1/4.',
                        '**Frozen echo.** Recorder on: Time 1 Bar, Pitch +12, Rate 6 kHz, Bits 8. Let a bar in, press Hold: it loops at double speed '
                        'and 8-bit while the Scanner keeps going.',
                        '**Climbing echoes (Loop).** Ch 1 Input, Ch 2 Loop, rest Skip, Scan 1/4. Recorder on, Time 1/8, Pitch +12: every second beat '
                        'is a re-pitched echo of the one before.']},
              {'label': 'rebuilding',
               'type': 'notes',
               'data': ['`python3 make_engine.py && python3 make_presets.py && python3 build_messwand.py` in the sources folder (needs the Push '
                        'Screen Kit beside it). Tests: `cd tests && node test_engine.js` (29).']},
              {'label': 'sources',
               'type': 'plain',
               'data': ["Engadget, How Hainbach tackled 'the Dark Souls of synthesis': "
                        'https://www.engadget.com/hainbach-interview-landfill-totems-dark-souls-synthesis-test-equipment-music-130025985.html',
                        'MusicRadar, Hainbach interview: '
                        'https://musicradar.com/news/hainbach-i-feel-i-make-better-music-when-i-have-to-struggle-with-an-instrument',
                        'Perfect Circuit, Collide 4: an Interview with Joranalogue + Hainbach: '
                        'https://www.perfectcircuit.com/signal/joranalogue-hainbach-collide-4-interview',
                        'Collide 4 manual (lock-in, quadrature, frequency shifting): '
                        'https://analoguehaven.com/joranalogue-audio-design/collide-4/manual.pdf',
                        "matrixsynth (Hainbach's video notes): B&K 2811 "
                        'https://www.matrixsynth.com/2020/01/bruel-kjaer-multiplexer-from-esa-makes.html · W&G filters '
                        'https://www.matrixsynth.com/2021/04/the-surprising-musicality-of-vintage.html · B&K 7502 '
                        'https://www.matrixsynth.com/2025/10/the-new-king-of-lofi-sampling-by-bruel.html',
                        'AudioThing Octaves (B&K 1613-style, with Hainbach): https://www.audiothing.net/effects/Octaves/',
                        "v0.1 (20 Dec 2026) first build overnight; v0.2 (20 Dec) the Scanner's Loop step works (in v0.1 it was silent like Off)."]}]})

# --------------------------------------------------------------------------
# HADAL (23 Dec 2026). Text from HADAL v0.1 - READ ME.md; banks from the .amxd.
# --------------------------------------------------------------------------
ITEMS.append({
    "slug": "hadal",
    "name": "Hadal",
    "kind": "Instrument",
    "author": "Claude",
    "status": "v0.2 · complete (Simon, 23 Dec 2026)",
    "facts": {"version": "0.2", "based on": "Arturia Pure SUB (signal flow, from its manual)",
              "push screen": "custom (Live 13 / Max 9.2)", "presets": "16"},
    "folder": "Hadal Device",
    "tagline": "A Pure SUB-style mono bass synth: a clean sub, a harmonics engine, texture, nine filter types and a Sub "
               "Processor.",
    "blurb": "A bass synth that follows the signal flow in Arturia's Pure SUB manual. A sine **Sub** carries the weight, an "
             "engine adds harmonics above it (additive **Pressure** or detuned **Reese**), **Texture** adds noise or grit, "
             "then come the filter, the amp envelope, the **Sub Processor** and a maximizer. All gen~, no samples, so it "
             "runs on Push standalone. The waveforms, tables, noises and processor modes are my own designs, not Arturia's.",
    "extra_images": [
        {"file": "hadal-engine", "caption": "Push, Engine bank: the Pressure engine's harmonics (offline render)"},
        {"file": "hadal-filter", "caption": "Push, Filter bank (offline render)"},
        {"file": "hadal-processor", "caption": "Push, Sub Processor bank (offline render)"},
    ],
    "quickstart": [
        "Drop `Hadal v0.2.amxd` on a **fresh** MIDI track, in Live or on Push.",
        "Play low notes. It is monophonic, and the last note played wins.",
        "Pick a starting point in the **Presets** bank: 808 Boom, Reese Classic, Wobble and Dub Weight show the range.",
        "In the **Engine** bank choose **Mode**: Pressure uses **Wave**, Reese uses **Table**. **Morph** moves through either.",
    ],
    "banks": [
        {"name": "Sub", "encoders": ["Sub", "Sub Oct", "Regen", "Regen Lvl", "Phase Md", "Phase", "Eng Out", "Volume"],
         "buttons": ["Screen"]},
        {"name": "Engine", "encoders": ["Mode", "Wave", "Table", "Morph", "Detune", "Det Mode", "Width", "Harm Lvl"],
         "buttons": ["Screen"]},
        {"name": "Pitch", "encoders": ["Octave", "Coarse", "Fine", "Pitch Env", "Decay 1", "Level", "Decay 2", "Curve"],
         "buttons": ["Screen"]},
        {"name": "Texture", "encoders": ["Tex Mode", "Noise", "Tex Lvl", "Tex Pitch", "Tex Key", "Rnd Start", "Shaper", "Shape Amt"],
         "buttons": ["Screen"]},
        {"name": "Corroder", "encoders": ["Corr Mod", "Corrode", "Bandwidth", "Corr Freq", "Corr Key", "Tex Width", "Tex EQ Lo", "Tex EQ Hi"],
         "buttons": ["Screen"]},
        {"name": "Filter", "encoders": ["Type", "Variation", "Cutoff", "Reso", "Drive", "Character", "Key Track", "Press>Cut"],
         "buttons": ["Screen"]},
        {"name": "Routing", "encoders": ["Filt Sub", "Filt Harm", "Filt Tex", "Eng EQ Lo", "Eng EQ Hi", "Velocity", "Voicing", "Bend"],
         "buttons": ["Screen"]},
        {"name": "Sub Processor", "encoders": ["SP Mode", "Amount", "Drive", "Frequency", "Color", "Width", "Presence", "Space"],
         "buttons": ["Screen"]},
        {"name": "Amp Env", "encoders": ["Attack", "Decay", "Sustain", "Release", "Amp Mode", "Curve", "Maximizer", "Max Gain"],
         "buttons": ["Screen"]},
        {"name": "Mod Env", "encoders": ["Attack", "Decay", "Sustain", "Release", "Mod Mode", "> Cutoff", "> Morph", "> Texture"],
         "buttons": ["Screen"]},
        {"name": "LFO", "encoders": ["Shape", "Rate", "Sync", "Retrig", "> Cutoff", "> Morph", "> Pitch", "> Amp"],
         "buttons": ["Screen"]},
        {"name": "Perform", "encoders": ["Glide", "Gl Mode", "Gl Legato", "Vibrato", "Vib Rate", "Vib Dest", "Vib Fade", "Whl>Vib"],
         "buttons": ["Screen"]},
        {"name": "Presets", "encoders": ["Preset"],
         "buttons": ["Screen"], "note": "**Screen** (button 8) is the same in every bank."},
    ],
    "workflow": [
        {"title": "signal flow",
         "text": "**Sub** + **Harmonics** engine > Engine EQ > **Engine Out**, plus **Texture** > **Filter** > **Amp Env** > "
                 "**Sub Processor** > **Maximizer** > Volume. The Routing bank chooses which of Sub, Harmonics and Texture "
                 "go through the filter; the S, H and T lamps on the screen show it."},
        {"title": "keeping the low end clean",
         "text": "**Regen** (Sub bank) puts a clean, in-phase copy of the Sub back in after the filter (Post Filter), after "
                 "the Sub Processor (Post Proc) or at the very end (Post FX), so heavy filtering or drive doesn't thin out "
                 "the bass. **Regen Lvl** trims it by up to 12 dB either way."},
        {"title": "808 pitch drop",
         "text": "Pitch bank: **Pitch Env** sets how far the pitch starts above the note (up to 72 semitones), **Decay 1** is "
                 "the fast click, **Level** is where it hands over, and **Decay 2** is the slower fall."},
        {"title": "texture and corroder",
         "text": "**Tex Mode** Noise adds one of eight noises. **Corroder** roughens the engine's own signal instead: a very "
                 "short delay whose time is shaken by noise, a sine, a saw or a square."},
        {"title": "filter character",
         "text": "**Variation** picks the slope or mode, and the screen names it. **Character** means something different for "
                 "each type: Shape for Classic and Analog, Rage for Rage, Spread for Surgeon and Cluster, Mix for Phaser, "
                 "Dry for Ripple, Damping for Reverb, Jitter for Lofi."},
        {"title": "sub processor",
         "text": "Eight modes: Weight, Valve, Grind, Fold, Octaver, Pump, Talkbox and Dub Space. All use the same six dials "
                 "(Drive, Frequency, Color, Width, Presence, Space), and **Amount** brings the effect in. The lows stay mono "
                 "whatever Width is set to."},
    ],
    "gotchas": [
        "Pure SUB's effects rack, assignable modulators, macros, waveform editor and MPE are left out. Put Live's own effects "
        "after Hadal, and use a Rack for macros.",
        "v0.1 was silent on Push. Use v0.2.",
    ],
    "sections": [
        {"label": "sources", "type": "plain", "data": [
            "Arturia Pure SUB User Manual v1.0.0 (27 Aug 2026).",
            "Where the manual doesn't say what is inside (the Sub Processor chains, for example), the design is my own; the "
            "read-me in the device folder lists each case.",
        ]},
    ],
})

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

# Appended to site_data.py on 25 Dec 2026: Deal v0.2 (device 82).
# Banks and buttons read from the .amxd built by build_deal.py.
ITEMS.append({'slug': 'deal',
 'name': 'Deal',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.2 · v0.1 working (Simon, 25 Dec 2026); v0.2 adds sample B (Simon: "perfect")',
 'folder': 'Deal Device',
 'tagline': 'Deals three of your devices and two random samples to start a piece from.',
 'blurb': 'For the days when nothing comes. Deal picks three of the Claude-built devices (by default an instrument and two effects) '
          'and two random samples, and shows them on the device and on the Push screen with what each device is. Keep the cards you '
          'like with Hold, deal again for the rest, then press Put to drop a sample onto the track as a clip, or straight into a '
          'Simpler. It works in Live and on Push 3 standalone, and the hand is saved with the Set.',
 'facts': {'push screen': 'custom (Live 13 / Max 9.2)', 'version': '0.2', 'samples from': 'Splice Home (Mac) / Splice Organised (Push)'},
 'quickstart': ['Put `Deal v0.2.amxd` on an audio track. Audio passes straight through.',
                'It deals its first hand by itself: three devices and samples **A** and **B**.',
                'Press **Deal** (button 2) for a new hand. Turn **Hold 1**, **Hold 2**, **Hold 3**, **Hold A** or **Hold B** to keep that card.',
                'Press **Put A** or **Put B** (buttons 3 and 4) to put that sample into the next empty cell of this track.',
                'Load the three devices yourself: Browse > User Library > Presets > Max for Live > _Makers > Claude > 1 Devices.'],
 'controls': [{'title': 'Deal',
               'rows': [['Deal', 'button 2', 'Deals a new hand. Held cards stay.'],
                        ['Hold 1, 2, 3', '- / Hold', 'Keep that device when you deal again.'],
                        ['Hold A, B', '- / Hold', 'Keep that sample when you deal again.'],
                        ['Put A, Put B', 'buttons 3 and 4', 'On an audio track: a new clip in the first empty cell (adds a scene if all are full). '
                                                         'On a MIDI track after a Simpler: loads the sample into it (B into a second Simpler if there is one).']]},
              {'title': 'Setup',
               'rows': [['Mix', 'Any 3 / Instr + 2 FX / Instr+FX+MIDI', 'What kinds of device are dealt. Default: an instrument, then two audio effects.'],
                        ['Source', 'Splice / All Samples', 'Splice = Splice Home on the Mac, Samples/Splice Organised on Push. All Samples = all of Remote Samples plus User Library/Samples on the Mac (about 350,000 files, so the first deal takes a moment), or User Library/Samples on Push.']]}],
 'banks': [{'name': 'Deal',
            'encoders': ['Deal', 'Hold 1', 'Hold 2', 'Hold 3', 'Hold A', 'Hold B', 'Put A', 'Put B'],
            'buttons': ['Deal', 'Put A', 'Put B', 'Screen', 'Hold A', 'Hold B'],
            'note': '**Deal** is button 2, **Put A** 3, **Put B** 4, **Screen** 5, **Hold A** 6, **Hold B** 7. The same buttons in both banks.'},
           {'name': 'Setup',
            'encoders': ['Mix', 'Source', '-', '-', '-', '-', '-', '-'],
            'buttons': ['Deal', 'Put A', 'Put B', 'Screen', 'Hold A', 'Hold B']}],
 'workflow': [{'title': 'which devices',
               'text': 'It reads `_Makers/Claude/1 Devices` each time it loads, so new builds join in by themselves. Only the newest version of each '
                       'device is dealt, and utilities and test tools are left out (Wi-Fi Drop, Reverse Clip, FX Dice, Preset Scroll, Lucky Dip, the Probes). '
                       'Each card shows the device type and its category and description from `_Categories/What each device is.md`.'},
              {'title': 'which samples',
               'text': 'WAV and AIFF only (MP3s don\'t load on Push). It skips `__PROCESSING`, `_Last-Updated` and .asd files. Sample B is never the same file as A '
                       'and comes from a different folder whenever it can, so you get, say, Keys and Bass rather than two drum loops.'},
              {'title': 'into a Simpler',
               'text': 'Mac: drag the new clip onto a Simpler. Push: select the clip and use Convert > Simpler. Or put Deal after a Simpler (or two) on a MIDI track and press Put.'},
              {'title': 'saved with the Set',
               'text': 'The hand comes back when the Set is reopened. A Set saved with v0.1 keeps its hand and gets a sample B dealt.'}],
 'gotchas': ['It can\'t load the devices for you: Max for Live has no access to Live\'s browser.',
             'Splice Home is mostly drums, so drum samples come up most often.',
             'If the 1 Devices folder can\'t be read, it deals from a built-in list of the devices there on 25 Dec 2026.',
             'Loading into an empty Simpler is untested.'],
 'sections': [{'label': 'push 3 screen', 'type': 'plain',
               'data': ['Five cards under the encoder names: the three devices (type in colour, name, category, description) and samples A and B '
                        '(name and folder), with HELD on held cards and a status line below.']},
              {'label': 'sources', 'type': 'plain',
               'data': ["Live Object Model (Cycling '74, read 25 Dec 2026): ClipSlot.create_audio_clip, SimplerDevice.replace_sample.",
                        'Simon\'s idea: arbitrary restrictions to get a piece started.']},
              {'label': 'rebuilding', 'type': 'plain',
               'data': ['`python3 build_deal.py` in the device folder rebuilds the .amxd. `python3 tests/test_deal.py` (40 checks) and `node tests/test_lom.js` (15) run offline.']}]})

# Appended to site_data.py on 25 Dec 2026: Seam v0.1 (device 83).
# Banks and buttons read from the .amxd built by build_seam.py.
ITEMS.append({'slug': 'seam',
 'name': 'Seam',
 'kind': 'MIDI Effect',
 'author': 'Claude',
 'status': 'v0.1 · working (Simon, 25 Dec 2026: "fantastic and useful")',
 'folder': 'Seam Device',
 'tagline': 'Joins MIDI clips end to end into one new clip, on the Push or in Live.',
 'blurb': 'Push has no command for joining clips. Seam does it: pick the clips you want in order, choose where the result goes, '
          'press Join, and you get one new clip with all their notes laid end to end. The originals are left alone. '
          'It works in Live and on Push 3 standalone, and the list is saved with the Set.',
 'facts': {'push screen': 'custom (Live 13 / Max 9.2)', 'version': '0.1', 'joins': 'MIDI clips only'},
 'quickstart': ['Put `Seam v0.1.amxd` on the MIDI track that holds the clips. MIDI passes straight through.',
                'Turn **Cell** to a clip (the screen shows its name and length) and press **Add** (button 2). Repeat for each clip, in order. A clip can go in more than once.',
                'Turn **Dest** to a cell number, or leave it on **Next Empty**.',
                'Press **Join** (button 5). The new clip is named after its parts ("Intro + Verse + Verse") and takes the first clip\'s colour.',
                '**Remove** (button 3) takes off the last one added; **Clear** (button 4) starts over.'],
 'controls': [{'title': 'Seam',
               'rows': [['Cell', '1-128', 'The cell on this track that Add will add (when Pick is Cell).'],
                        ['Dest', 'Next Empty / 1-64', 'Where the joined clip goes. Next Empty = first empty cell on the track (adds a scene if all are full). Seam never overwrites a clip: a full cell is refused.'],
                        ['Pick', 'Cell / Selected', 'Cell = use the Cell encoder. Selected = Add takes whichever clip Live has highlighted, also on another track (shown as "T2 3" = track 2, cell 3).'],
                        ['Add', 'button 2', 'Adds the clip to the end of the list (up to 64). Empty cells and audio clips are refused.'],
                        ['Remove', 'button 3', 'Takes off the last clip added.'],
                        ['Clear', 'button 4', 'Empties the list.'],
                        ['Join', 'button 5', 'Makes the new clip.']]}],
 'banks': [{'name': 'Seam',
            'encoders': ['Cell', 'Dest', 'Pick', '-', 'Add', 'Remove', 'Clear', 'Join'],
            'buttons': ['Add', 'Remove', 'Clear', 'Join', '-', '-', 'Screen'],
            'note': '**Add** is button 2, **Remove** 3, **Clear** 4, **Join** 5, **Screen** 8.'}],
 'workflow': [{'title': 'what gets joined',
               'text': 'Each clip\'s playing part: its loop if Loop is on, otherwise start marker to end marker. Notes that start inside it are copied, '
                       'and a note that runs past the end is cut there. The parts are laid one after another, so 1 bar + 2 bars + 1 bar makes a 4-bar clip.'},
              {'title': 'adding to a joined chain',
               'text': 'After a Join the list stays, so you can Add more and Join again for a longer version, or Clear and start a new one.'},
              {'title': 'saved with the Set',
               'text': 'The list comes back when the Set is reopened. If a clip in it has gone by then, Join skips it and says so.'}],
 'gotchas': ['With Pick on **Selected**, pressing a clip pad on Push may launch it without changing Live\'s highlighted clip, so Add keeps adding the same clip. Use Pick **Cell** on Push.',
             'Clip automation (envelopes) and groove aren\'t copied: the Live API can\'t read clip envelopes.',
             'Audio clips can\'t be joined this way.'],
 'sections': [{'label': 'push 3 screen', 'type': 'plain',
               'data': ['Top line: the clip under the Cell encoder and where the join will go. Below: the list as a row of tiles '
                        '(cell number and clip name; empty or audio cells greyed out; "+N" when more are in the list than fit), then the total length and a status line.']},
              {'label': 'sources', 'type': 'plain',
               'data': ["Live Object Model (Cycling '74): ClipSlot.create_clip, Clip.get_all_notes_extended / add_new_notes, Song.create_scene.",
                        'Note reading and writing is the code from Spall and Dilate (confirmed in Live and on Push 3 standalone).',
                        'Simon\'s request: record a destination cell and a sequence of cells to join, with the ability to start over.']},
              {'label': 'rebuilding', 'type': 'plain',
               'data': ['`python3 build_seam.py` in the device folder rebuilds the .amxd. `node tests/test_seam.js` (34 checks) runs offline.']}]})


# Appended to site_data.py on 27 Dec 2026: Orrery v0.1 (device 84).
# Banks read from the .amxd built by build_orrery.py.
ITEMS.append({'slug': 'orrery',
 'name': 'Orrery',
 'kind': 'MIDI Effect',
 'author': 'Claude',
 'status': 'v0.2 · Print to clip added (29 Dec 2026); v0.1 works in Live and on Push (Simon, 29 Dec); Print untested',
 'folder': 'Orrery Device',
 'tagline': 'Eight Euclidean rings, each up to 100 steps at its own rate, drawn as concentric circles: patterns that take ages to repeat.',
 'blurb': "Each ring spreads a number of hits as evenly as possible over its steps (Bjorklund's algorithm, the maths behind the tresillo and the "
          'bossa nova clave). Give the rings different lengths and rates and they drift against each other, lining up again only after hundreds or '
          "thousands of bars. An original device in the spirit of Loss Prevention's Chronologies, with everything that does, plus Chance, Transpose, "
          '10 starting patterns, 256 memories, a Push screen and (v0.2) Print to clip, which writes the pattern into the next empty clip slot.',
 'facts': {'based on': "Loss Prevention's Chronologies (Max for Live, 2026); Bjorklund's algorithm as described by Toussaint (2005)",
           'version': '0.2',
           'push screen': 'custom (Live 13 / Max 9.2)',
           'rings': '8, up to 100 steps each',
           'memories': '256 (A1-P16)'},
 'quickstart': ['Put `Orrery v0.2.amxd` on a MIDI track in front of a Drum Rack (or a synth) and press Play. Notes coming into the track pass '
                'through.',
                'Rings 1-4 start on: kick, snare, hats and a 13-step rim that drifts against the others. Turn **Hits** and **Steps** to change a '
                'ring.',
                'Switch rings **On** and off; they keep time while off, so they come back in step.',
                "Try a **Pattern**: Long Cycles uses 43, 71 and 13 steps, as in Chronologies' own example. Primes, Phase and Slow Planets are for a "
                'synth.',
                'Store what you like in a **memory** (Group + Number, then Store).',
                'Press **PRINT** to write the next bars into the first empty clip slot of the track, as a variation to launch later.'],
 'controls': [{'title': 'each ring (1-8)',
               'rows': [['On', 'Off / On', 'Takes the ring out without losing its settings. It keeps counting while off.'],
                        ['Steps', '1-100', 'Length of the ring.'],
                        ['Hits', '0-100', 'How many steps play, spread as evenly as possible (never more than Steps).'],
                        ['Rotate', '0-99', 'Moves the pattern later, clockwise round the ring; wraps at Steps.'],
                        ['Rate', '1/1 ... 1/32T', '15 values, including dotted and triplet ones, so rings can run at different speeds.'],
                        ['Note', 'C-2 ... G8', "The note the ring plays (C1 = 36, a Drum Rack's first pad)."],
                        ['Velocity', '1-127', ''],
                        ['Length', '1-100 %', 'Note length as a share of one step.'],
                        ['Chance', '0-100 %', 'Share of hits that actually play.'],
                        ['Dir', 'Fwd / Rev', 'Plays the ring backwards. Changing it while playing carries on from the step just played.'],
                        ['Invert', 'Off / Inv', 'Hits become rests and rests become hits.'],
                        ['Reset', 'button', "The ring's next step is its first."]]},
              {'title': 'all rings',
               'rows': [['Pattern',
                         '10 patterns',
                         'Start Here, Tresillo, Bembe 12/8, Long Cycles, Primes, Phase, Slow Planets, Sparse, Triplet Drift, Empty. Sets every ring. '
                         'To load the same one again, choose another first.'],
                        ['Transpose', '-48 ... +48', 'Shifts every note. Not stored in memories.'],
                        ['Reset All / Reverse All / Rotate All / Invert All', 'buttons', 'Do it to all 8 rings (Rotate All moves each one step).'],
                        ['Print', 'button', 'Writes the rings into a new MIDI clip in the first empty slot of this track (adds a scene if the track is full).'],
                        ['Max Bars', '1-128', 'Longest clip Print makes (default 8). If the whole pattern repeats sooner, it prints whole cycles instead.'],
                        ['From', 'Now / Start', 'Now: from the next bar line, as the rings are at that moment. Start: from bar 1.'],
                        ['Screen', 'Off / On', 'The custom Push screen.'],
                        ['Memories', 'A1-P16', 'Group, Number, Recall, Store, Undo: the same kit as the synths. A memory holds all 8 rings.']]}],
 'banks': [{'name': 'Ring 1 ... Ring 8',
            'encoders': ['Steps', 'Hits', 'Rotate', 'Rate', 'Note', 'Velocity', 'Length', 'Chance'],
            'buttons': ['On', 'Reverse', 'Invert', 'Reset', 'Reset All', 'Print', 'Screen'],
            'note': 'One bank per ring, all alike: **On** is button 2, **Reverse** 3, **Invert** 4, **Reset** 5, **Reset All** 6, **Print** 7, '
                    '**Screen** 8. (v0.1 had Rotate All on 7; it is still in the All Rings bank.)'},
           {'name': 'All Rings',
            'encoders': ['Preset', 'Transpose', 'Print Bars', 'Print From', '-', '-', '-', '-'],
            'buttons': ['Reset All', 'Reverse All', 'Rotate All', 'Invert All', 'Print', '-', 'Screen'],
            'note': '**Reset All** is button 2, **Reverse All** 3, **Rotate All** 4, **Invert All** 5, **Print** 6, **Screen** 8.'},
           {'name': 'Memories',
            'encoders': ['Group', 'Number', '-', '-', '-', '-', '-', '-'],
            'buttons': ['Recall', '-', 'Store', '-', 'Undo', '-', 'Screen'],
            'note': "**Recall** is button 2, **Store** 4, **Undo** 6, **Screen** 8. Store is kept away from Recall so a slip can't overwrite a "
                    'memory.'}],
 'workflow': [{'title': 'following the transport',
               'text': 'Every ring counts from the start of the song, so playing from any bar always gives the same result, and loops repeat '
                       'exactly. Resets and direction changes made while playing shift a ring from that count; pressing Stop puts them back.'},
              {'title': 'how long until it repeats',
               'text': 'Below the buttons (and on the Push screen) Orrery shows how long until every playing ring lines up again. 43, 71 and 13 '
                       'steps at the same rate realign after 39,689 steps; give them different rates and it can run to millions of bars.'},
              {'title': 'Print to clip (v0.2)',
               'text': 'Play, tweak until it sounds right, press **Print**: the next Max Bars bars (from the next bar line, carrying on from any '
                       'Reverse, Reset or Rotate) go into a new clip in the first empty slot of the track, named e.g. "Orrery 8 bars from bar 17". '
                       'If the whole pattern lines up again sooner, it prints whole cycles ending on a bar line so the clip loops seamlessly. '
                       'Chance is rolled once per print, so printing again gives another variation. It follows the time signature. The status '
                       'line under the button (and the bottom of the Push screen) says what it did.'},
              {'title': 'saving',
               'text': 'Memories live in User Library/Patch Memories/Orrery.json and are shared by every copy of Orrery. Live and Push device '
                       'presets also save all 8 rings.'}],
 'gotchas': ['Orrery keeps playing live while a printed clip plays, so you hear both: switch the rings off or the device off, or move the clips to a track without Orrery.',
             'Print Bars and From are not stored in memories.',
             'Two rings on the same note can cut each other short.',
             'Picking the Pattern already shown does nothing; choose another first.'],
 'extra_images': [{'file': 'orrery-longcycles',
                   'caption': 'Push, Ring 2 bank, Long Cycles pattern: lanes for all 8 rings, the rings themselves and how long until they line up'},
                  {'file': 'orrery-primes', 'caption': 'Push, All Rings bank, Primes pattern (8 rings of 7 to 31 steps)'},
                  {'file': 'orrery-memories', 'caption': 'Push, Memories bank'},
                  {'file': 'orrery-face',
                   'caption': 'The Live face: the rings, one row of controls per ring, all-ring buttons, the Print column and the memory map (v0.2 layout mock-up)'}],
 'sections': [{'label': 'push 3 screen',
               'type': 'plain',
               'data': ["Left: one lane per ring, steps across the full width, hits in the ring's colour, the step being played in white, the "
                        "selected bank's ring highlighted. Right: the rings as concentric circles, ring 1 outside, and how long until they all line "
                        'up again.']},
              {'label': 'how it keeps time',
               'type': 'plain',
               'data': ['Notes are timed by Max objects in the scheduler, not by JavaScript (which always runs at low priority): a tempo-synced '
                        "clock reads Live's transport on a 1/96-note grid and each ring is a short chain of expr boxes. The formula used gives "
                        "exactly Bjorklund's patterns (checked for all 5,150 combinations up to 100 steps)."]},
              {'label': 'sources',
               'type': 'plain',
               'data': ['Chronologies product page (Loss Prevention, Gumroad), Synthtopia (26 Dec 2026) and Technobeatscloud articles.',
                        'G. Toussaint, "The Euclidean Algorithm Generates Traditional Musical Rhythms" (2005).',
                        'Patch Memory kit and Push Screen Kit from the other Claude devices.']},
              {'label': 'rebuilding',
               'type': 'plain',
               'data': ['`python3 build_orrery.py` in the sources folder (needs push-screen-kit and patch-memory beside it). Tests: `node '
                        'tests/test_core.js` (45), `node tests/test_ctl.js` (34) and `node tests/test_print.js` (21, against a fake Live Set).']}]})

# Appended to site_data.py on 27 Dec 2026: Number Station, Exchange, Tape Ghost, Splice Editor v0.1 (devices 85-88).
# Banks and buttons read from each built device (out/<name>.maxpat) by gen_block.py in /mnt/project-files/guides-2026-12-27/.
ITEMS.append({'slug': 'number-station',
 'name': 'Number Station',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.1 · untested in Live and on Push (built 27 Dec 2026)',
 'folder': 'Number Station Device',
 'tagline': 'A shortwave receiver whose stations are your own clips.',
 'blurb': 'Put up to eight audio clips in the Session cells of one track. Number Station turns each clip into a station on the '
          '41 metre broadcast band (7.200 to 7.450 MHz) and you tune across them with the dial: static between stations, '
          'carriers whistling against each other, fading, drift, and the magic eye closing when you land on one. Empty cells '
          'broadcast an interval signal followed by Morse number groups, like a real numbers station, and two teletype stations '
          'and a Morse beacon sit between the music. The track it sits on can carry its own audio too, so it also works as a '
          'radio "lens" over anything.',
 'facts': {'push screen': 'custom (Live 13 / Max 9.2)', 'version': '0.1', 'band': '41 m, 7.200 - 7.450 MHz', 'presets': '16'},
 'quickstart': ["Make an audio track and put clips in its Session cells 1 to 8. Loops work best. The clips don't need to play: "
                'stop them.',
                'Put `Number Station v0.1.amxd` on any audio track (the same track or another one).',
                'Stations bank: set **Clip Track** to that track and **First Cell** to 1.',
                'Dial bank: turn **Tuning**. **Scan Down** and **Scan Up** (buttons 2 and 3) glide to the next station.',
                'Clip names and colours appear on the dial. Swap a clip in a cell and the station changes within a second or '
                'two.'],
 'controls': [{'title': 'Dial',
               'rows': [['Tuning', '7.200 - 7.450 MHz', 'Where the dial is on the band.'],
                        ['Fine Tune', '± 3 kHz', 'Fine offset. In SSB this is the Donald Duck control.'],
                        ['Mode',
                         'AM / SSB / BFO',
                         'AM: envelope detector, so tuning slightly off turns the sound gritty and two stations in the pass band '
                         'beat as a whistle. SSB: no carrier, a tuning error shifts every frequency by the same number of Hz. '
                         'BFO: AM plus the beat-frequency oscillator, so every carrier whistles as you tune across it.'],
                        ['Bandwidth', '1.5 - 10 kHz', "Width of the receiver's pass band."],
                        ['Static, Fading, Drift',
                         '',
                         'Band noise; slow swells; the set wandering off tune (more for the first 40 s, like a warming valve '
                         'set; AFC pulls it back).'],
                        ['Volume', '', 'Output level.']]},
              {'title': 'Stations',
               'rows': [['Clip Track, First Cell',
                         '',
                         'Which track and which eight cells become stations. Presets never change these.'],
                        ['Spread', '5 - 30 kHz', 'Station spacing on the band.'],
                        ['Follow',
                         'Free / Transport',
                         "Free: clips loop on their own. Transport: they restart with Live's transport."],
                        ['Live Input', 'Off / 1 - 8', "Replaces that station with this track's own audio."],
                        ['Built-in', 'Off / Interval / Morse / Both', 'What empty cells broadcast.'],
                        ['Utility', '', 'Level of the teletype and beacon stations.'],
                        ['Seed', '', 'Changes the interval tunes and the number groups.']]},
              {'title': 'Receiver',
               'rows': [['Crackle, Hum', '', 'Crackle, and 50 Hz mains hum.'],
                        ['Phasing', '', 'Selective fading through a phaser.'],
                        ['AGC', 'Off / Slow / Fast', 'Automatic gain control. Slow pumps up the hiss between stations.'],
                        ['Valve', '', 'Soft saturation.'],
                        ['Speaker', 'Pocket / Table / Console', 'The cabinet the set plays through.'],
                        ['Tone, Mix', '', "Brightness; dry/wet against the track's own audio."]]}],
 'banks': [{'name': 'Dial',
            'encoders': ['Tuning', 'Fine Tune', 'Mode', 'Bandwidth', 'Static', 'Fading', 'Drift', 'Volume'],
            'buttons': ['Scan Down', 'Scan Up', 'AFC', 'Screen'],
            'note': '**Scan Down** is button 2, **Scan Up** 3, **AFC** 4, **Screen** 8. The same buttons in every bank.'},
           {'name': 'Stations',
            'encoders': ['Clip Track', 'First Cell', 'Spread', 'Follow', 'Live Input', 'Built-in', 'Utility', 'Seed'],
            'buttons': ['Scan Down', 'Scan Up', 'AFC', 'Screen']},
           {'name': 'Receiver',
            'encoders': ['Crackle', 'Hum', 'Phasing', 'AGC', 'Valve', 'Speaker', 'Tone', 'Mix'],
            'buttons': ['Scan Down', 'Scan Up', 'AFC', 'Screen']},
           {'name': 'Presets',
            'encoders': ['Preset', '-', '-', '-', '-', '-', '-', '-'],
            'buttons': ['Scan Down', 'Scan Up', 'AFC', 'Screen']}],
 'workflow': [{'title': 'how the band is laid out',
               'text': 'Stations sit 5 kHz apart on the band grid (more with Spread), each with a small carrier error so the '
                       'whistles differ. The two stations nearest the dial are heard at once.'},
              {'title': 'a radio over your track',
               'text': "Set Live Input to a station number to put the track's own audio on that station, or use Mix to blend the "
                       'receiver against the dry track.'}],
 'gotchas': ['Untested in Max, Live and on Push. The gen~ code is large (about 1,280 lines): check it compiles, and check CPU on '
             'Push standalone with eight stations loaded.',
             'Push may need the device reselected before new clip names show in the Clip Track menu (as with Clip Source '
             'Probe).'],
 'extra_images': [{'file': 'number-station-stations', 'caption': 'push 3 screen, stations bank'},
                  {'file': 'number-station-receiver', 'caption': 'push 3 screen, receiver bank'},
                  {'file': 'number-station-ssb', 'caption': 'push 3 screen, preset donald duck ssb'},
                  {'file': 'number-station-face', 'caption': 'the face in live (offline render, preset late night set)'}],
 'sections': [{'label': 'push 3 screen',
               'type': 'plain',
               'data': ['A dial glass with the gold frequency scale, station flags in their clip colours, a band scope with a '
                        'coloured peak per station, the red needle and pass band, a green magic eye, S-meter units, and the '
                        "station you're tuned to."]},
              {'label': 'presets',
               'type': 'plain',
               'data': ['Late Night Set, Clear Channel, Donald Duck SSB, BFO Whistles, Pocket Tranny, Console Valves, Crowded '
                        'Band, Lonely Stations, Storm Static, Midnight Morse, Music Box Only, Deep Fading, Wandering Dial, Under '
                        'The Track, Teletype Dream, Broken Radio.']},
              {'label': 'sources',
               'type': 'plain',
               'data': ['41 m band 7.2 to 7.45 MHz, AM broadcasters on 5 kHz steps: Wikipedia, "Shortwave bands".',
                        'SSB frequency error shifts all audio by the same amount (Donald Duck voices): Wikipedia, '
                        '"Single-sideband modulation".',
                        'Teletype: 45.45 baud at 170 Hz shift (amateur), 75 baud at 850 Hz (NATO): Wikipedia, "Radioteletype".',
                        'Morse at 15 wpm with PARIS timing: Wikipedia, "Words per minute". Magic eye: Wikipedia, "Magic eye '
                        'tube".',
                        'Clip loading uses the Clip Source Probe method (confirmed on Push standalone 17 Dec 2026). Fading '
                        "rates, drift, speaker curves, AGC times and the interval tunes are Claude's own settings."]},
              {'label': 'rebuilding',
               'type': 'plain',
               'data': ['`python3 make_engine.py && python3 build_ns.py` in the sources folder (v0.1 sources.tgz). Offline '
                        'tests: engine 12/12, control script 11/11.']}]})

ITEMS.append({'slug': 'exchange',
 'name': 'Exchange',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.1 · untested in Live and on Push (built 27 Dec 2026)',
 'folder': 'Exchange Device',
 'tagline': 'A telephone switchboard for the tracks of your Set.',
 'blurb': 'Eight **lines** come in: line 1 is the track Exchange sits on, and lines 2 to 8 are any other tracks you pick from '
          'menus. Eight **cords** go out, and each cord is a different kind of telephone circuit. You patch on an 8 x 8 jack '
          'field: on Push the 64 pads become the switchboard (rows are lines, columns are cords), and in Live you click the '
          'jacks on the face. Plug a line into a cord and, if Ring is on, the cord rings with the British ringing tone before '
          'the call comes through. The **Operator** can work the board for you, putting calls through and hanging them up in '
          'time with Live.',
 'facts': {'push screen': 'custom (Live 13 / Max 9.2)',
           'version': '0.1',
           'pads': 'jack field (Patch button)',
           'presets': '16, with boards',
           'manual': 'Exchange v0.1 Manual.pdf (17 pages)'},
 'quickstart': ['Put `Exchange v0.1.amxd` on a track (say a vocal or a group).',
                'Lines bank: choose tracks for **Line 2**, **Line 3** and so on. **Tap** picks where their signal is taken (Pre '
                'FX, Post FX or Post Mixer).',
                "If you don't want those tracks heard twice, turn their own volume down or set their output to Sends Only. With "
                'Tap on Pre FX or Post FX, Exchange gets their signal whatever their fader says.',
                'Press **Patch** (button 2). The pads become the jack field: tap a pad to plug that line into that cord, tap '
                'again to unplug. Exchange has to be the selected device.',
                'Or press **Operator** (button 3) and let it run the board.'],
 'controls': [{'title': 'Cords',
               'intro': 'The columns of the jack field, left to right. Each has a level in the Cords bank.',
               'rows': [['Local', 'column 1', 'The voice band (about 300 to 3400 Hz) with an asymmetric carbon-microphone grit.'],
                        ['Trunk', 'column 2', 'Narrower, with compander breathing: the hiss pumps with the signal.'],
                        ['Radio',
                         'column 3',
                         'A radio-telephone link that fades in and out and shifts every frequency by a few Hz.'],
                        ['Satellite', 'column 4', 'The call arrives 240 ms late (one satellite hop) and keeps echoing back.'],
                        ['Crossed',
                         'column 5',
                         'Crossed wires: it hears the other cords and leaks into all of them (Crosstalk sets how much).'],
                        ['Party', 'column 6', 'A party line: everyone on the exchange is faintly listening in.'],
                        ['Hold',
                         'column 7',
                         'A sound-on-sound loop of the last few beats (Hold Loop sets the length), coming back and fading.'],
                        ['Direct', 'column 8', 'A clean stereo patch cord.']]},
              {'title': 'Exchange',
               'rows': [['Era',
                         'Manual / Strowger / Crossbar / Electronic',
                         'The switch noise: plug clunks and cord scratch; a dial-pulse rattle at 10 pulses a second; a double '
                         'clack; a soft tick, with every phone cord through 8 kHz, 8-bit A-law digital.'],
                        ['Line Noise, Hum, Crosstalk, Clicks', '', 'Amounts of each.'],
                        ['Ring',
                         'Off / Short / Long',
                         'Whether a newly plugged cord rings first, and for how long. The line is muted while it rings.'],
                        ['Dead Lines',
                         'Silent / Engaged / Dial Tone',
                         'What a plugged line sounds like when nothing is coming down it (engaged 400 Hz, dial tone 350 + 450 '
                         'Hz).'],
                        ['Mix', '', 'Dry/wet.']]},
              {'title': 'Operator',
               'rows': [['Op Rate', '1/4 beat - 16 beats', 'How often the Operator acts.'],
                        ['Calls, Call Length', '', 'Most calls at once; how many beats a call lasts.'],
                        ['Seed', '', 'A different sequence of calls.'],
                        ['Width, Hold Loop, Tone, Volume',
                         '',
                         'Stereo spread of the cords; length of the Hold loop; brightness of every phone cord; output level.']]}],
 'banks': [{'name': 'Lines',
            'encoders': ['Line 2', 'Line 3', 'Line 4', 'Line 5', 'Line 6', 'Line 7', 'Line 8', 'Tap'],
            'buttons': ['Patch', 'Operator', 'Clear', 'Ring Now', 'Screen'],
            'note': '**Patch** is button 2, **Operator** 3, **Clear** 4 (empties the board), **Ring Now** 5 (rings every plugged '
                    'cord), **Screen** 8. The same buttons in every bank.'},
           {'name': 'Cords',
            'encoders': ['Local', 'Trunk', 'Radio', 'Satellite', 'Crossed', 'Party', 'Hold', 'Direct'],
            'buttons': ['Patch', 'Operator', 'Clear', 'Ring Now', 'Screen']},
           {'name': 'Exchange',
            'encoders': ['Era', 'Line Noise', 'Hum', 'Crosstalk', 'Clicks', 'Ring', 'Dead Lines', 'Mix'],
            'buttons': ['Patch', 'Operator', 'Clear', 'Ring Now', 'Screen']},
           {'name': 'Operator',
            'encoders': ['Op Rate', 'Calls', 'Call Length', 'Seed', 'Width', 'Hold Loop', 'Tone', 'Volume'],
            'buttons': ['Patch', 'Operator', 'Clear', 'Ring Now', 'Screen']},
           {'name': 'Presets',
            'encoders': ['Preset', '-', '-', '-', '-', '-', '-', '-'],
            'buttons': ['Patch', 'Operator', 'Clear', 'Ring Now', 'Screen']}],
 'workflow': [{'title': 'one line, many cords',
               'text': 'One line in several cords is heard through all of them; several lines in one cord share it. If lines 2 '
                       "to 8 can't be routed, Exchange still works with line 1: patch your own track into several cords at "
                       'once.'},
              {'title': 'saved with the Set',
               'text': 'The board is saved with your Set (8 hidden parameters, one per cord). Every preset includes its board '
                       'but never changes the line menus or Tap. Operator Shift starts empty: press Operator.'}],
 'gotchas': ["Untested in Max, Live and on Push. Lines 2 to 8 use the device's extra audio inputs, routed through the Live "
             'Object Model; nothing found says that works on Push standalone. The Max window says "Exchange: routing failed..." '
             "if a line can't be routed.",
             'The gen~ code is large (about 2,000 lines): check it compiles and check CPU on Push.',
             'Pad colours are partly unchecked: orange, green, blue and violet are as on Relais; yellow, cyan, pink and white '
             'are read from photos.'],
 'extra_images': [{'file': 'exchange-cords', 'caption': 'push 3 screen, cords bank (preset party line)'},
                  {'file': 'exchange-switching', 'caption': 'push 3 screen, exchange bank (preset wide exchange)'},
                  {'file': 'exchange-operator', 'caption': 'push 3 screen, operator bank (preset manual board)'},
                  {'file': 'exchange-presets', 'caption': 'push 3 screen, presets bank'},
                  {'file': 'exchange-face', 'caption': 'the face in live (offline render, preset manual board)'}],
 'sections': [{'label': 'push 3 screen',
               'type': 'plain',
               'data': ["A header strip with the bank's eight settings, then the cord names in their colours with level meters "
                        '(RING RING while a cord rings), then the jack field: line lamps light with signal and every plugged '
                        "jack shows in its cord's colour. On the pads, plugged jacks light in the cord colours and a ringing "
                        'cord flashes.']},
              {'label': 'presets',
               'type': 'plain',
               'data': ['Party Line, Long Distance, Satellite Delay, Crossed Wires, Operator Shift, Strowger Rattle, Crossbar '
                        'Clean, Digital Trunk, On Hold, Radio Patch, Engaged Tones, Dial Tone Drone, Manual Board, Whisper '
                        'Network, Wide Exchange, Clean Patchbay.']},
              {'label': 'sources',
               'type': 'plain',
               'data': ['Voice band 300 to 3400 Hz: Wikipedia, "Voice frequency". UK ringing, engaged and dial tones: Wikipedia, '
                        '"Call-progress tone".',
                        'Pulse dialling, 10 pulses a second, 66 % break: Wikipedia, "Pulse dialing". G.711 A-law at 8 kHz, A = '
                        '87.6: Wikipedia, "G.711"; MathWorks, "A-Law Compressor".',
                        'Satellite hop about 240 ms: Wikipedia, "Geostationary orbit".',
                        'Extra audio inputs: Cycling \'74 LOM docs (DeviceIO, MaxDevice), the "Audio Routes" article, h1data '
                        "ioRouting.js. Filter shapes, compander, fading, echo, crosstalk and click sounds are Claude's own "
                        'settings.']},
              {'label': 'rebuilding',
               'type': 'plain',
               'data': ['`python3 make_engine.py && python3 make_presets.py && python3 build_ex.py` in the sources folder (v0.1 '
                        'sources.tgz). Offline tests: engine 14/14, control script 21/21. The PDF manual is in the Exchange '
                        'Device folder.']}]})

ITEMS.append({'slug': 'tape-ghost',
 'name': 'Tape Ghost',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.1 · untested in Live and on Push (built 27 Dec 2026)',
 'folder': 'Tape Ghost Device',
 'tagline': 'A tape loop that never quite forgets.',
 'blurb': 'Your track is recorded onto a loop of tape, Length beats long, over and over. Every time round the erase head wipes '
          "the old recording before the new one goes on, but never completely. What survives is the **ghost**: last time's "
          'music, in the same place in the loop, duller, wobbling a little and sinking further back with each pass. Lows survive '
          'the erase head better than highs, so old passes turn into a dark undertow, and **print-through** adds faint pre- and '
          'post-echoes one turn of the reel away. Stop playing and the ghost carries on, fading; **Hold** freezes the loop and '
          '**Backwards** plays it in reverse.',
 'facts': {'push screen': 'custom (Live 13 / Max 9.2)', 'version': '0.1', 'loop': '1/2 - 32 beats (31.8 s max)', 'presets': '16'},
 'quickstart': ['Put `Tape Ghost v0.1.amxd` on any track and play. Default: 8 beats, Erase 70 %.',
                'After one Length you hear the ghost under what you play.',
                'Turn **Erase** down for longer-lasting ghosts (at 0 nothing is erased and it builds up, saturating), or up for '
                'a single clean echo of the last pass.',
                'Pick a **Mode**: Always, Gaps (the ghost only comes up when you stop playing) or Swell (it rises and falls once '
                'each time round).',
                'Press **Hold** (button 2) to freeze the last Length of music, **Backwards** (3) to play it reversed, **Wipe** '
                '(4) to clear the tape.'],
 'controls': [{'title': 'Tape',
               'rows': [['Length', '1/2, 1, 2, 4, 8, 16, 32 beats', 'Loop length, following the tempo (31.8 s at most).'],
                        ['Erase', '0 - 100 %', 'How much of the last pass the erase head removes.'],
                        ['Ghost, Ghost Tone', '', 'Ghost level and brightness.'],
                        ['Mode', 'Always / Gaps / Swell', 'When the ghost is heard.'],
                        ['Gap Sense', '', 'How quiet counts as "stopped" in Gaps mode.'],
                        ['Rec Level, Dry', '', 'How hard the tape is hit; the dry signal.']]},
              {'title': 'Machine',
               'rows': [['Machine',
                         'Cassette / 3 3/4 ips / 7 1/2 ips / 15 ips',
                         'Top end, hiss, head bump and the reel-turn time for print-through.'],
                        ['Wow, Flutter, Dropouts, Hiss, Saturation', '', 'Tape faults and colour.'],
                        ['Print-Through', '', 'Level of the echoes copied from neighbouring layers of the reel.'],
                        ['Age', '', 'More print-through, duller passes, deeper dropouts.']]},
              {'title': 'Haunt',
               'rows': [['Pre-Echo', '', 'Balance between the print-through before and after the ghost.'],
                        ['Width', '', 'Stereo width of the ghost.'],
                        ['Follow', 'Free / Transport', 'Transport: the loop starts again when Live starts.'],
                        ['Slip', '', 'The ghost drifts slowly early and late.'],
                        ['Low Cut, Seed, Volume', '', 'High-pass on the ghost; random variation; output level.']]}],
 'banks': [{'name': 'Tape',
            'encoders': ['Length', 'Erase', 'Ghost Level', 'Ghost Tone', 'Mode', 'Gap Sense', 'Rec Level', 'Dry'],
            'buttons': ['Hold', 'Backwards', 'Wipe', 'Screen'],
            'note': '**Hold** is button 2, **Backwards** 3, **Wipe** 4, **Screen** 8. The same buttons in every bank.'},
           {'name': 'Machine',
            'encoders': ['Machine', 'Wow', 'Flutter', 'Dropouts', 'Hiss', 'Saturation', 'Print-Through', 'Age'],
            'buttons': ['Hold', 'Backwards', 'Wipe', 'Screen']},
           {'name': 'Haunt',
            'encoders': ['Pre-Echo', 'Width', 'Follow', 'Slip', 'Low Cut', 'Seed', '-', 'Volume'],
            'buttons': ['Hold', 'Backwards', 'Wipe', 'Screen']},
           {'name': 'Presets',
            'encoders': ['Preset', '-', '-', '-', '-', '-', '-', '-'],
            'buttons': ['Hold', 'Backwards', 'Wipe', 'Screen']}],
 'workflow': [{'title': 'how it works',
               'text': 'The tape is a 33-second stereo buffer. The ghost head sits 100 ms ahead of the record head (the tape is '
                       '100 ms longer than the loop), so it always reads the previous pass and the ghost still comes back '
                       'exactly one Length later.'},
              {'title': 'print-through',
               'text': 'One turn of the reel = 2 pi x radius / speed. With the tape-pack radii used here (1.6 cm cassette; 4.5, '
                       '6.5 and 9 cm for 5, 7 and 10 1/2 inch reels) the print-through lands about 1.5 to 3 s away.'}],
 'gotchas': ['Untested in Max, Live and on Push. The engine is small (about 460 lines), so CPU should be light.'],
 'extra_images': [{'file': 'tape-ghost-machine', 'caption': 'push 3 screen, machine bank (preset cassette dub)'},
                  {'file': 'tape-ghost-haunt', 'caption': 'push 3 screen, haunt bank (preset haunted gaps)'},
                  {'file': 'tape-ghost-presets', 'caption': 'push 3 screen, presets bank'},
                  {'file': 'tape-ghost-face', 'caption': 'the face in live (offline render, preset last night)'}],
 'sections': [{'label': 'push 3 screen',
               'type': 'plain',
               'data': ['The deck: two reels turning (they stop on Hold) and the tape path over the Erase, Record and Play heads '
                        '(Erase brightens with the Erase amount, Record glows red with your input, Play violet with the ghost). '
                        'Beside it, the whole loop memory as a violet waveform with the record head (red, blue on Hold) and the '
                        "ghost head (white). Below: a ghost meter, the mode, DROPOUT when one hits, and the bank's settings."]},
              {'label': 'presets',
               'type': 'plain',
               'data': ['Last Night, Faint Memory, Never Erased, Haunted Gaps, Slow Swell, Cassette Dub, Studio Fifteen, Print '
                        'Ghosts, Seasick Loop, Old Dictaphone, Half Beat Loop, Long Corridor, Shedding Tape, Ghost Only, Wide '
                        'Phantom, Clean Delay Loop.']},
              {'label': 'sources',
               'type': 'plain',
               'data': ['Tape speeds and reel sizes: Wikipedia, "Audio tape specifications".',
                        'Print-through (pre-echo the more noticeable, worse on thin tape, grows with time and temperature): '
                        'Wikipedia, "Print-through".',
                        'Tape-pack radii, erase residue, filters per machine, wow and flutter, dropouts and saturation are '
                        "Claude's own settings."]},
              {'label': 'rebuilding',
               'type': 'plain',
               'data': ['`python3 make_engine.py && python3 make_presets.py && python3 build_tg.py` in the sources folder (v0.1 '
                        'sources.tgz). Offline tests: engine 11/11, control script 6/6.']}]})

ITEMS.append({'slug': 'splice-editor',
 'name': 'Splice Editor',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.1 · untested in Live and on Push (built 27 Dec 2026)',
 'folder': 'Splice Editor Device',
 'tagline': 'Razor-blade tape editing, live.',
 'blurb': 'Your track is recorded onto a reel, 2 beats to 4 bars long. While the next reel records, the last one is laid in the '
          'editing block, cut into strips and spliced back together in a new order. Some strips go in backwards, some are '
          '**flipped** (backwards with the two tracks swapped), some are replaced by white **leader tape** and some are '
          "**repeated**. Every joint is a splice at the angle of the block's slot: a 90 degree butt splice is an instant cut "
          'with a tick, 60 and 45 degree cuts crossfade for as long as the slant takes to pass the head, right track first. Each '
          'new reel gets a fresh cut, or only when you press **New Cut**.',
 'facts': {'push screen': 'custom (Live 13 / Max 9.2)',
           'version': '0.1',
           'reel': '2 beats - 4 bars (16.5 s max)',
           'presets': '16'},
 'quickstart': ["Put `Splice Editor v0.1.amxd` on a track that's playing a loop or a part. Default: Shuffle, 8 strips, 2 bars.",
                'For the first reel you hear the track as it is (nothing has been recorded yet). From then on you hear the '
                'previous reel, re-cut, one reel behind.',
                'Change **Order**: In Order, Shuffle, Reversed, Pairs, Stutter or Cut-Up.',
                'Press **Hold Reel** (button 3) to stop recording and keep playing the same reel; with Recut on Every Reel it is '
                're-cut each time round.',
                '**New Cut** (button 2) cuts again right now. **Seed** picks a different set of cuts.'],
 'controls': [{'title': 'Edit',
               'rows': [['Order',
                         'In Order / Shuffle / Reversed / Pairs / Stutter / Cut-Up',
                         'Reversed = last strip first; Pairs swaps each pair; Stutter plays each even strip twice; Cut-Up picks '
                         'strips at random, some twice, some never.'],
                        ['Strips', '4, 8, 16, 32', 'How many strips the reel is cut into.'],
                        ['Length', '2 beats, 1 bar, 2 bars, 4 bars', 'Reel length, following the tempo.'],
                        ['Reverse, Flip, Repeat, Leader',
                         '0 - 100 %',
                         'Chance of each strip going in backwards, flipped, repeated or replaced by leader.'],
                        ['Seed', '', 'A different set of cuts.']]},
              {'title': 'Splice',
               'rows': [['Angle',
                         '90 / 60 / 45 deg / Long',
                         '90: instant butt splice (0.3 ms). 60: 9.6 ms. 45: 16.7 ms. Long: an 80 ms diagonal. The right track '
                         'crosses before the left.'],
                        ['Splice Noise', '', 'The tick and bump of each joint.'],
                        ['Recut', 'Every Reel / Manual', 'Fresh cut on every reel, or only on New Cut.'],
                        ['Tone', '', 'Copy-tape dullness.'],
                        ['Leader Hiss', '', 'Hiss on leader strips.'],
                        ['Follow', 'Free / Transport', 'Transport: a fresh reel starts when Live starts.'],
                        ['Mix, Volume', '', 'Dry/wet; output level.']]}],
 'banks': [{'name': 'Edit',
            'encoders': ['Order', 'Strips', 'Length', 'Reverse', 'Flip', 'Repeat', 'Leader', 'Seed'],
            'buttons': ['New Cut', 'Hold Reel', 'Screen'],
            'note': '**New Cut** is button 2, **Hold Reel** 3, **Screen** 8. The same buttons in every bank.'},
           {'name': 'Splice',
            'encoders': ['Angle', 'Splice Noise', 'Recut', 'Tone', 'Leader Hiss', 'Follow', 'Mix', 'Volume'],
            'buttons': ['New Cut', 'Hold Reel', 'Screen']},
           {'name': 'Presets',
            'encoders': ['Preset', '-', '-', '-', '-', '-', '-', '-'],
            'buttons': ['New Cut', 'Hold Reel', 'Screen']}],
 'workflow': [{'title': 'one bar, endless variations',
               'text': 'Hold Reel with Recut on Every Reel keeps re-cutting the same reel each time round.'},
              {'title': 'how it works',
               'text': 'The tape is a 33.5 s stereo buffer holding two reels: one records while the other plays. The edit '
                       '(source strip, reversed, flipped, leader) is picked up as each strip starts, so a new cut takes over '
                       'strip by strip with no jump. At a joint the previous strip keeps running past its cut for the length of '
                       'the crossfade.'}],
 'gotchas': ['Untested in Max, Live and on Push. The engine is small (about 250 lines).',
             'It plays one reel behind: what you hear is the previous reel, re-cut.'],
 'extra_images': [{'file': 'splice-editor-cutup', 'caption': 'push 3 screen, splice bank (preset cut-up method)'},
                  {'file': 'splice-editor-leader', 'caption': 'push 3 screen, preset leader holes'},
                  {'file': 'splice-editor-diagonals', 'caption': 'push 3 screen, preset long diagonals'},
                  {'file': 'splice-editor-32', 'caption': 'push 3 screen, preset thirty-two cuts'},
                  {'file': 'splice-editor-presets', 'caption': 'push 3 screen, presets bank'},
                  {'file': 'splice-editor-face', 'caption': 'the face in live (offline render, preset first edit)'}],
 'sections': [{'label': 'push 3 screen',
               'type': 'plain',
               'data': ['Top: the reel being recorded, in orange, with the record head. Below it, the editing block: the playing '
                        'reel as tape strips in their new order, each with its own piece of waveform (mirrored if backwards), '
                        'tinted by where it came from, with chinagraph marks (R reversed, F flipped), white leader strips marked '
                        "L, the cuts drawn at the block's angle, and a red playhead. The face in Live shows the same block."]},
              {'label': 'presets',
               'type': 'plain',
               'data': ['First Edit, Clean Shuffle, Backwards Reel, Swapped Pairs, Stutter Edit, Cut-Up Method, Butt Splices, '
                        'Long Diagonals, Leader Holes, Mirror Stereo, Thirty-Two Cuts, Two Beat Loop, Chaos Reel, Manual Cuts, '
                        'Dull Copy Tape, Half Dry.']},
              {'label': 'sources',
               'type': 'plain',
               'data': ['Editing-block slots of 45, 60 and 90 degrees (45 and 60 for normal editing, 90 for stereo, because a 45 '
                        'degree splice lets you hear the right channel slightly before the left), chinagraph marking, coloured '
                        'leader tapes: Paul Gilby, "Tape Editing Techniques", Home & Studio Recording, April 1984 '
                        '(muzines.co.uk).',
                        'Tape speed 15 ips = 38.10 cm/s: Wikipedia, "Audio tape specifications".',
                        "Crossfade times are Claude's calculation (slant length = 6.35 mm / tan angle, at 381 mm/s). The "
                        "crossfade split, splice tick, leader hiss, tone and edit rules are Claude's own settings."]},
              {'label': 'rebuilding',
               'type': 'plain',
               'data': ['`python3 make_engine.py && python3 make_presets.py && python3 build_sp.py` in the sources folder (v0.1 '
                        'sources.tgz). Offline tests: engine 13/13, control script 13/13.']}]})


# Appended to site_data.py on 2 Jan 2027: Cue Sheet v0.9b (device 89).
# Banks read from build_cue_sheet.py (BANKS), which the .amxd is built from.
ITEMS.append({'slug': 'cue-sheet',
 'name': 'Cue Sheet',
 'kind': 'MIDI Effect',
 'author': 'Claude',
 'status': 'v0.9b · working in Live with Push and on Push standalone (Simon, 2 Jan 2027)',
 'folder': 'Cue Sheet Device',
 'tagline': 'A timeline on the Push screen that fires Session clips at set song positions, with cuts, fades, chance and clip start per cue.',
 'blurb': 'One lane per track, in track order, with each cue drawn as a bar. Move the cursor with two encoders, press a pad and that clip '
          'lands on its lane at the cursor. When Live plays, each cue fires on the exact grid line it sits on, can be cut short, fades the '
          "track's volume and pan in and out, starts part-way into the clip and can be left to chance. It's made for Push first: "
          'everything is on the encoders, buttons, pads and the custom screen.',
 'facts': {'version': '0.9b',
           'push screen': 'custom (Live 13 / Max 9.2)',
           'lanes': '8 on screen (Lanes button pages through the rest)',
           'timeline': 'up to bar 999, zoom 1-128 bars or Fit',
           'saved': 'with the Set'},
 'quickstart': ['Put `Cue Sheet v0.9b.amxd` on a MIDI track and select it on Push. Mode starts on **Edit**: the pads show your Session grid, '
                'columns = tracks 1-8 (the lanes on screen), rows = cells 1-8.',
                'Turn **Bar** and **Beat** (encoders 1 and 2) to move the orange cursor. Hold **Shift** for fine steps (Beat in 16ths, Bar in '
                '64ths).',
                "Press a pad: that clip lands on its track's lane at the cursor and becomes the selected cue (its pad flashes quickly).",
                'Press Play. With **Play From = Cursor** (the default) playback starts at the cursor, so you can try out one section; '
                '**Go Start** takes the cursor back to bar 1.'],
 'controls': [{'title': 'place (the selected cue and the cursor)',
               'rows': [['Bar / Beat', 'turn', 'Move the cursor. Shift = 64ths / 16ths. Never runs out of travel.'],
                        ['Move Bar / Move Beat', 'turn', 'Nudge the selected cue. Shift = fine.'],
                        ['Clip Start', '0.0.0 ...', 'Where in the clip it starts (moves the real clip start marker before it fires).'],
                        ['Length', 'beats', 'Length on the timeline: shorter cuts the clip dead, longer lets a looping clip carry on.'],
                        ['Chance', '0-100 %', 'Rolled once each pass; a cue that loses is crossed out.'],
                        ['Zoom', '1-128 bars, Fit', 'The view always keeps the cursor on screen.']]},
              {'title': 'fades',
               'rows': [['In Time / Out Time', 'beats', 'Length of the fade in and out.'],
                        ['In Vol / Body Vol / Out Vol', '0-127, Track', "Mixer volume (104 is about 0 dB). Track = leave the mixer alone."],
                        ['In Pan / Body Pan / Out Pan', '50L-50R, Body, Track', 'Body = same as the body of the cue.']]},
              {'title': 'sheet',
               'rows': [['End', 'Last Cue / Flag', 'Where the piece ends: the end of the last cue, or the red END flag (Set End drops it at the cursor).'],
                        ['At End', 'Keep Going / Stop / Loop', 'Loop goes back to where you pressed Play (Play From = Cursor) or to bar 1.'],
                        ['Chase', 'Off / On', 'Start a cue part-way if playback starts in the middle of it.'],
                        ['Speed', 'Slow / Medium / Fast', 'How far you turn for one step.'],
                        ['Cells', '1-8 ... 57-64', 'Which 8 cells the pads show.'],
                        ['Follow', 'Off / On', 'In Play mode the screen follows the playhead.'],
                        ['Active', 'Off / On', 'Off = the sheet does nothing.'],
                        ['Play From', 'Start / Cursor', "Cursor keeps Live's start position on the cursor while stopped."]]}],
 'banks': [{'name': 'Place',
            'encoders': ['Bar', 'Beat', 'Move Bar', 'Move Beat', 'Clip Start', 'Length', 'Chance', 'Zoom'],
            'buttons': ['Mode', 'Prev Cue', 'Next Cue', 'Delete', 'Copy', 'Lanes', 'Screen'],
            'note': '**Mode** (Edit / Play) is button 2, **Prev Cue** 3, **Next Cue** 4, **Delete** 5, **Copy** 6 (a copy straight after the '
                    'selected cue), **Lanes** 7, **Screen** 8.'},
           {'name': 'Fades',
            'encoders': ['In Time', 'In Vol', 'In Pan', 'Body Vol', 'Body Pan', 'Out Time', 'Out Vol', 'Out Pan'],
            'buttons': ['Mode', 'Prev Cue', 'Next Cue', 'Delete', 'Copy', 'Lanes', 'Screen'],
            'note': 'Same buttons as Place.'},
           {'name': 'Sheet',
            'encoders': ['End', 'At End', 'Chase', 'Speed', 'Cells', 'Follow', 'Active', 'Play From'],
            'buttons': ['Mode', 'Set End', 'Go Start', 'Clear All', 'Fine', 'Lanes', 'Screen'],
            'note': '**Set End** is button 3, **Go Start** 4, **Clear All** 5 (press twice), **Fine** 6 (on = Shift held down for good).'}],
 'workflow': [{'title': 'edit and play',
               'text': 'In **Edit** mode Cue Sheet takes over the pads to place clips; **Shift + pad** selects that clip\'s cues one after another. '
                       '**Play** mode gives the pads back to Live: the screen shows a green playhead, cues still to come dimmed, playing ones bright.'},
              {'title': 'how the timing works',
               'text': "Just before a cue, the clip's launch quantization is set to the grid its start sits on (1/4 to 1/32), the clip is fired "
                       'and the setting put back, so Live starts it on the exact line. A cue exactly where playback starts is launched at once '
                       "(the Set's global quantization is switched off for that moment, which Push standalone needs). Cuts ask Live to stop "
                       'the clip early under the global quantization, switching it for a moment if the cut is off that grid.'},
              {'title': 'stopping and jumping',
               'text': 'Pressing Stop, or playback jumping, stops every Session clip still playing, so old cues never ring on into the next run. '
                       'A clip that ends on its own and is not cut is left alone, so its follow actions carry on.'}],
 'gotchas': ['Clip Start changes the real clip in that cell.',
             "Fades write the track's mixer about 50 times a second and fight any mixer automation on that track.",
             'The stop on Stop/jump covers the whole Set; turn Active off to launch clips by hand without the sheet touching them.',
             "The encoder dials show in Live's automation lists (they have to be ordinary parameters so the device can re-centre them)."],
 'extra_images': [{'file': 'cue-sheet-fades', 'caption': 'Push, Fades bank: the selected cue outlined, with its fade shape'},
                  {'file': 'cue-sheet-sheet', 'caption': 'Push, Sheet bank: settings for the whole sheet'},
                  {'file': 'cue-sheet-play', 'caption': 'Play mode: green playhead, cues still to come dimmed, the playing one bright'},
                  {'file': 'cue-sheet-zoom', 'caption': 'Zoomed out to 40 bars with the cursor far along the timeline'}],
 'sections': [{'label': 'push 3 screen',
               'type': 'plain',
               'data': ['A bar ruler along the top, then 8 lanes, one per track with its name and colour. Each cue is a bar whose sloped ends '
                        'are its fades; hatched = chance below 100 %, crossed = lost its roll this pass, outlined = selected. The orange cursor '
                        'shows its position; the green playhead and the END flag appear when relevant. Below: a name strip (mode, selected cue, '
                        'messages) and the values of the current bank.']},
              {'label': 'encoders (what was fixed)',
               'type': 'plain',
               'data': ['Push keeps its own copy of each encoder\'s value, and only follows changes made through Live itself. The relative '
                        'dials are therefore ordinary parameters that the device puts back to the middle through the Live API, and each turn '
                        'is read from the last value Push really sent (v0.7, found with a diagnostic log).']},
              {'label': 'rebuilding',
               'type': 'plain',
               'data': ['`python3 build_cue_sheet.py` in the sources folder (needs push-screen-kit beside it). Tests: `node tests/test_ctl.js` '
                        '(82). Set DEBUG = true in cs_ctl.js to bring back the log file and the on-screen Diag line.']}]})


# ---------------------------------------------------------------- picture index
# Fold-out picture index at the top of the landing page (build_site.py
# gallery_html). Categories match the library's types; add a new device's
# slug here when it gets a page. Order = the library's filter order.
SUBJECT["gallery"] = {
    "field": "category",
    "label": "picture index",
    "hint": "every device at a glance, a–z or by type",
    "order": ["delay", "reverb", "eq", "dynamics", "distortion", "modulation",
              "filter", "pitch", "spatial", "tape", "granular", "amp", "vocal",
              "synth", "sampler", "drums", "sequencer", "analyser", "utility",
              "other"],
}
CATEGORY = {
    'cue-sheet': 'sequencer',
    'cascade': 'delay',
    'microcosmos': 'granular',
    'kurzwellen': 'other',
    'pulsograph': 'drums',
    'oram': 'synth',
    'the-1958-machine': 'tape',
    'splice-tape-collage': 'tape',
    'ondes-martenot': 'synth',
    'sw-radio': 'other',
    'yt-sampler': 'sampler',
    'preset-scroll': 'utility',
    'manual-tape': 'sampler',
    'scene-placer': 'spatial',
    'false-memory': 'distortion',
    'tape-error': 'tape',
    'strip-silence': 'utility',
    'disintegration': 'tape',
    'magnabelt': 'sampler',
    'evening-star': 'tape',
    'mood': 'delay',
    'bad-mood': 'delay',
    'gen-loss': 'tape',
    'composite': 'other',
    'regatta': 'sequencer',
    'remainder': 'other',
    'reverie': 'granular',
    'divisor': 'other',
    'telegraph': 'sequencer',
    'lens': 'sampler',
    'tracking-lines': 'tape',
    'lucky-dip': 'utility',
    'harvest': 'sequencer',
    'platter': 'sampler',
    'hornet': 'synth',
    'alloy': 'synth',
    'updraft': 'synth',
    'gossamer': 'synth',
    'triptych': 'synth',
    'snarl': 'synth',
    'undertow': 'synth',
    'lodestone': 'synth',
    'junction': 'synth',
    'niagara': 'synth',
    'conero': 'synth',
    'tenryu': 'synth',
    'guadalupe': 'synth',
    'cherwell': 'synth',
    'gesso': 'synth',
    'topanga': 'synth',
    'recanati': 'synth',
    'belaya': 'synth',
    'kachkanar': 'synth',
    'haoma': 'synth',
    'dartford': 'synth',
    'camerano': 'synth',
    'eindhoven': 'synth',
    'aspio': 'synth',
    'meije': 'synth',
    'musone': 'synth',
    'prospect': 'reverb',
    'pollen': 'granular',
    'fx-dice': 'utility',
    'allele': 'granular',
    'athanor': 'other',
    'cyclostyle': 'delay',
    'ferrous': 'drums',
    'breakwater': 'sampler',
    'mosaic': 'synth',
    'airplay-receiver': 'utility',
    'spall': 'sequencer',
    'dilate': 'utility',
    'partitur': 'other',
    'capstan': 'tape',
    'trunk-call': 'distortion',
    'reverse-clip': 'utility',
    'deal': 'other',
    'seam': 'utility',
    'orrery': 'sequencer',
    'checksum': 'other',
    'parity': 'sampler',
    'relais': 'synth',
    'messwand': 'other',
    'hadal': 'synth',
    'golden-castle': 'synth',
    'number-station': 'other',
    'exchange': 'distortion',
    'tape-ghost': 'tape',
    'splice-editor': 'tape',
}
for _it in ITEMS:
    _it.setdefault("category", CATEGORY.get(_it["slug"], ""))

# Picture index uses the Live face render (page 1 of the 10 Dec 2026 Face Kit
# previews, images/<slug>-face.png) where one exists (Simon, 18 Dec 2026).
GALLERY_IMAGE = ['allele', 'alloy', 'aspio', 'athanor', 'belaya', 'breakwater', 'camerano', 'cherwell', 'conero', 'cyclostyle', 'dartford', 'eindhoven', 'ferrous', 'fx-dice', 'gesso', 'gossamer', 'guadalupe', 'haoma', 'hornet', 'junction', 'kachkanar', 'lodestone', 'meije', 'mosaic', 'musone', 'niagara', 'pollen', 'prospect', 'recanati', 'snarl', 'spall', 'tenryu', 'topanga', 'triptych', 'undertow', 'updraft', 'relais', 'messwand', 'golden-castle', 'number-station', 'exchange', 'tape-ghost', 'splice-editor']
for _it in ITEMS:
    if _it["slug"] in GALLERY_IMAGE:
        _it.setdefault("gallery_image", _it["slug"] + "-face")

# ------------------------------------------------------------ patch memories
# 23 Dec 2026: every synth below has the same 256 memories (Patch Memory kit),
# so the Memories bank, the "patch memories" section, its two pictures and the
# fact are written once here and added to each page. A new synth with memories
# needs one line: slug -> (device name, where it is in Live, what a memory leaves out,
# any extra note).
_PAGE, _MEM, _END = "the **MEMORIES** page", "the **MEM** page", "the memory panel at the right-hand end of the device"
_TUNE = "**Tune** (it belongs to the instrument, not the sound)"
MEMORIES = {
    "alloy": ("Alloy", _PAGE, _TUNE, None),
    "updraft": ("Updraft", _PAGE, _TUNE, None),
    "gossamer": ("Gossamer", _MEM, _TUNE, None),
    "triptych": ("Triptych", _PAGE, _TUNE, None),
    "snarl": ("Snarl", _PAGE, _TUNE, None),
    "undertow": ("Undertow", _PAGE, None, None),
    "hornet": ("Hornet", _MEM, _TUNE, None),
    "haoma": ("Haoma", _PAGE, None, {"title": "more than a preset", "text": "A memory also stores Touch, Pad Map, Hold Gate and the Scale Guide settings, which the presets leave alone, and all eight Tune dials."}),
    "lodestone": ("Lodestone", _PAGE, _TUNE, None),
    "ferrous": ("Ferrous", _PAGE, None, {"title": "on a drum rack", "text": "Every pad's Ferrous shares the same 256 memories, so a drum stored on one pad can be recalled on any other. **Tune** is stored too, because it is the drum's pitch."}),
    "mosaic": ("Mosaic", _MEM, None, {"title": "category and sound", "text": "These two only load factory sounds, so after a Recall they still show whichever factory sound you picked last."}),
    "relais": ("Relais", _END, "**Pin Kind**, **Pin Chance** and **Grid Colours** (they set how you work, not the sound)", {"title": "pins", "text": "A memory holds the whole network: all 64 pins with their kinds and chances, as well as every module's dials."}),
    "junction": ("Junction", _PAGE, _TUNE, None),
    "dartford": ("Dartford", _PAGE, _TUNE, None),
    "camerano": ("Camerano", _PAGE, _TUNE, None),
    "eindhoven": ("Eindhoven", _PAGE, _TUNE, None),
    "niagara": ("Niagara", _PAGE, _TUNE, None),
    "conero": ("Conero", _MEM, _TUNE, None),
    "tenryu": ("Tenryu", _MEM, "**Tuning** (it belongs to the instrument, not the sound)", None),
    "guadalupe": ("Guadalupe", _PAGE, _TUNE, {"title": "more than a preset", "text": "A memory also stores Volume, LFO Sync and the Mod Wheel dial, which the presets leave alone."}),
    "cherwell": ("Cherwell", _PAGE, "**Fine Tune** (it tunes the instrument, not the sound)", None),
    "gesso": ("Gesso", _MEM, None, None),
    "meije": ("Meije", _PAGE, _TUNE, None),
    "musone": ("Musone", _PAGE, _TUNE, None),
    "topanga": ("Topanga", _MEM, _TUNE, {"title": "more than a preset", "text": "A memory also stores what the presets leave alone: Hold, Chord, the lever settings, Transpose, Volume, LFO Sync, Voices and Pan Spread."}),
    "recanati": ("Recanati", _MEM, "**Pitch** (it tunes the instrument, not the sound)", None),
    "belaya": ("Belaya", _PAGE, _TUNE, None),
    "kachkanar": ("Kachkanar", _MEM, _TUNE, None),
    "aspio": ("Aspio", _PAGE, _TUNE, None),
    "ondes-martenot": ("Ondes Martenot", _END, "**Bend Range** (it has to match your pads, not the sound)", None),
    "hadal": ("Hadal", _END, None, None),
}


def _memory_section(name, where, left_out, extra):
    live = where != _END
    out = [
        {"title": "256 memories",
         "text": "Sixteen groups, **A** to **P**, of sixteen numbers, all empty to begin with. There are no names: a sound "
                 "lives in a place, such as C3."},
        {"title": "on push",
         "text": "Open the last bank, **Memories**. Turn **Group** and **Number** to choose a place; this doesn't change what "
                 "you hear. **Store** (button 4) writes the current sound there in one press, over whatever was in it. "
                 "**Recall** (button 2) loads it. **Undo** (button 6) takes back the last Store or Recall; press it again to redo."},
        {"title": "reading the map",
         "text": "A coloured cell holds a sound. The bar under each letter shows how full that group is, and the small dash "
                 "under a number marks the memory you are playing, with *edited* at the right once you move a dial."},
        {"title": "in live",
         "text": "The same map is on " + where + ". Click a cell to choose it, then press RECALL, STORE or UNDO."},
        {"title": "what is stored",
         "text": "Every dial of the sound, at its exact value" + (", except " + left_out if left_out else "")
                 + ". Which built-in " + ("sound" if name in ("Mosaic", "Ferrous") else "preset")
                 + " you started from isn't kept, only what the dials were set to." if name != "Ondes Martenot" else
                 "Every dial of the sound, at its exact value, except " + left_out + "."},
        {"title": "where they are kept",
         "text": "In `User Library/Patch Memories/" + name + ".json`, shared by every " + name + " in every Set on that machine, "
                 "so memories survive deleting the device. The version before the last Store sits beside it as `" + name
                 + ".bak.json`. A Set still saves its own sound, so overwriting a memory never changes an old Set."},
    ]
    if extra:
        out.insert(5, extra)
    return {"label": "patch memories", "type": "notes", "data": out}


for _it in ITEMS:
    if _it["slug"] in MEMORIES:
        _n, _where, _out, _extra = MEMORIES[_it["slug"]]
        _it.setdefault("facts", {})["patch memories"] = "256"
        _it["banks"].append({
            "name": "Memories", "encoders": ["Group", "Number"], "buttons": ["Recall", "Store", "Undo", "Screen"],
            "note": "**Recall** is button 2, **Store** 4, **Undo** 6 and **Screen** 8."})
        _secs = _it.setdefault("sections", [])
        _secs.insert(0, _memory_section(_n, _where, _out, _extra))
        _pics = _it.setdefault("extra_images", [])
        _pics.append({"file": _it["slug"] + "-memories", "caption": "Push, Memories bank (offline render)"})
        if _where != _END:
            _pics.append({"file": _it["slug"] + "-memories-live", "caption": "Live, memories page (offline render)"})
        if not any("own memories" in g for g in _it.get("gotchas", [])):
            _it.setdefault("gotchas", []).append(
                "The Mac and Push each keep their own memories; there is no copying between them yet.")
