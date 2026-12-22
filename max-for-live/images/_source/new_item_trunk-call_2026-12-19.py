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
