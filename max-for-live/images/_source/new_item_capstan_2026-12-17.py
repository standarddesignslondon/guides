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
