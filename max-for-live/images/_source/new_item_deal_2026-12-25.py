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
