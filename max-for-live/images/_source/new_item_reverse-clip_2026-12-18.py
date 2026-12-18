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
