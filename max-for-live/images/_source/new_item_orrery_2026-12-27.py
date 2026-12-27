
# Appended to site_data.py on 27 Dec 2026: Orrery v0.1 (device 84).
# Banks read from the .amxd built by build_orrery.py.
ITEMS.append({'slug': 'orrery',
 'name': 'Orrery',
 'kind': 'MIDI Effect',
 'author': 'Claude',
 'status': 'v0.1 · new (27 Dec 2026); not yet tried on Push',
 'folder': 'Orrery Device',
 'tagline': 'Eight Euclidean rings, each up to 100 steps at its own rate, drawn as concentric circles: patterns that take ages to repeat.',
 'blurb': "Each ring spreads a number of hits as evenly as possible over its steps (Bjorklund's algorithm, the maths behind the tresillo and the "
          'bossa nova clave). Give the rings different lengths and rates and they drift against each other, lining up again only after hundreds or '
          "thousands of bars. An original device in the spirit of Loss Prevention's Chronologies, with everything that does, plus Chance, Transpose, "
          '10 starting patterns, 256 memories and a Push screen.',
 'facts': {'based on': "Loss Prevention's Chronologies (Max for Live, 2026); Bjorklund's algorithm as described by Toussaint (2005)",
           'version': '0.1',
           'push screen': 'custom (Live 13 / Max 9.2)',
           'rings': '8, up to 100 steps each',
           'memories': '256 (A1-P16)'},
 'quickstart': ['Put `Orrery v0.1.amxd` on a MIDI track in front of a Drum Rack (or a synth) and press Play. Notes coming into the track pass '
                'through.',
                'Rings 1-4 start on: kick, snare, hats and a 13-step rim that drifts against the others. Turn **Hits** and **Steps** to change a '
                'ring.',
                'Switch rings **On** and off; they keep time while off, so they come back in step.',
                "Try a **Pattern**: Long Cycles uses 43, 71 and 13 steps, as in Chronologies' own example. Primes, Phase and Slow Planets are for a "
                'synth.',
                'Store what you like in a **memory** (Group + Number, then Store).'],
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
                        ['Screen', 'Off / On', 'The custom Push screen.'],
                        ['Memories', 'A1-P16', 'Group, Number, Recall, Store, Undo: the same kit as the synths. A memory holds all 8 rings.']]}],
 'banks': [{'name': 'Ring 1 ... Ring 8',
            'encoders': ['Steps', 'Hits', 'Rotate', 'Rate', 'Note', 'Velocity', 'Length', 'Chance'],
            'buttons': ['On', 'Reverse', 'Invert', 'Reset', 'Reset All', 'Rotate All', 'Screen'],
            'note': 'One bank per ring, all alike: **On** is button 2, **Reverse** 3, **Invert** 4, **Reset** 5, **Reset All** 6, **Rotate All** 7, '
                    '**Screen** 8.'},
           {'name': 'All Rings',
            'encoders': ['Preset', 'Transpose', '-', '-', '-', '-', '-', '-'],
            'buttons': ['Reset All', 'Reverse All', 'Rotate All', 'Invert All', '-', '-', 'Screen'],
            'note': '**Reset All** is button 2, **Reverse All** 3, **Rotate All** 4, **Invert All** 5, **Screen** 8.'},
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
              {'title': 'saving',
               'text': 'Memories live in User Library/Patch Memories/Orrery.json and are shared by every copy of Orrery. Live and Push device '
                       'presets also save all 8 rings.'}],
 'gotchas': ["Pressing Play from bar 1 should sound the first downbeat; this depends on Max's tempo-synced clock and is untested.",
             'Two rings on the same note can cut each other short.',
             'Picking the Pattern already shown does nothing; choose another first.'],
 'extra_images': [{'file': 'orrery-longcycles',
                   'caption': 'Push, Ring 2 bank, Long Cycles pattern: lanes for all 8 rings, the rings themselves and how long until they line up'},
                  {'file': 'orrery-primes', 'caption': 'Push, All Rings bank, Primes pattern (8 rings of 7 to 31 steps)'},
                  {'file': 'orrery-memories', 'caption': 'Push, Memories bank'},
                  {'file': 'orrery-face',
                   'caption': 'The Live face: the rings, one row of controls per ring, all-ring buttons and the memory map (layout mock-up)'}],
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
                        'tests/test_core.js` (45) and `node tests/test_ctl.js` (34).']}]})
