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

