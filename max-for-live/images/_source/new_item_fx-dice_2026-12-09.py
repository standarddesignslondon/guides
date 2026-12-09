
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
