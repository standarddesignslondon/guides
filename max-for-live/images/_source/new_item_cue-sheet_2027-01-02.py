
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
