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
