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
