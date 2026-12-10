# Appended to max-for-live/site_data.py on 10 Dec 2026: Ferrous, Breakwater, Mosaic
# (ports of Pung/Schwung modules Sophie, Breakbeat, Amino). Banks taken from the built
# .amxd parameterbanks (Ferrous v0.1b, Breakwater v0.3, Mosaic v0.1h); text from each READ ME.

ITEMS.append({'slug': 'ferrous',
 'name': 'Ferrous',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.1b · confirmed by Simon in Live and on Push 3 standalone (10 Dec 2026)',
 'facts': {'version': '0.1b', 'based on': 'Sophie 0.6.0, a Pung/Schwung module (MIT, Matt Estela + digisophie)',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Ferrous Device',
 'tagline': 'Metallic FM percussion, one sound per device, made to sit on Drum Rack pads.',
 'blurb': 'A gen~ rebuild of Sophie\'s C sound engine: FM metal percussion with six models (Fuse, Stack, Split, '
          'Shard, Pipe, Boom), a crusher, drive, a multimode filter and a comb "ring". Sophie is one instrument '
          'with 16 pads; Ferrous is one sound per device, so it fits a Drum Rack and Push edits whichever pad is '
          'selected with its normal controls. The **Sound** menu offers Sophie\'s 16 factory pads.',
 'quickstart': ['Drop `Ferrous v0.1b.amxd` on a Drum Rack pad (or a MIDI track to try one sound).',
                'Pick a starting point with **Sound** (Sound bank, encoder 8): Kick, Snare, hats, cymbals, bells and so on.',
                'Shape it with **Model**, **Color**, **Metal**, **Feedback**, **Decay** and **Sweep**.',
                'Repeat on other pads to build a kit, then save the Drum Rack and send it to Push with Ferrous.'],
 'banks': [{'name': 'Sound', 'encoders': ['Model', 'Tune', 'Decay', 'Color', 'Metal', 'Feedback', 'Sweep', 'Sound'],
            'buttons': ['–', 'Hit', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Tone', 'encoders': ['Crush', 'Drive', 'Cutoff', 'Resonance', 'Filter Type', 'Level', 'Velocity Sensitivity', 'Key'],
            'buttons': ['–', 'Hit', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Ring', 'encoders': ['Ring Time', 'Ring Feedback', 'Ring Mix', 'Ring Tone', 'Metal Decay', 'Feedback Mode', 'Tail Mode', 'Body'],
            'buttons': ['–', 'Hit', '–', '–', '–', '–', '–', 'Screen'],
            'note': 'Hit (button 2) auditions the sound.'}],
 'controls': [{'title': 'Sound', 'rows': [
     ['Model', 'Fuse / Stack / Split / Shard / Pipe / Boom', 'The FM structure.'],
     ['Color', '0 - 100 %', 'Sets the modulator ratios.'],
     ['Feedback', '0 - 100 %', 'Operator feedback; Feedback Mode (Ring bank) picks Raw or Smooth.'],
     ['Sweep', '0 - 100 %', 'Pitch sweep at the start of each hit.'],
     ['Sound', '16 sounds', 'Loads one of Sophie\'s 16 factory pads (tuned as on Sophie).']]},
    {'title': 'Tone and Ring', 'rows': [
     ['Filter Type', 'LP / HP / Notch / DJ / BP', 'Multimode filter after the crusher and drive.'],
     ['Key', 'Fixed / Follow', 'Fixed (default) plays at its own tuning from any pad; Follow tracks the note, C1 = root.'],
     ['Ring Time / Feedback / Mix / Tone', '', 'A comb filter that rings after the hit.'],
     ['Tail Mode', 'Hit / Live', 'Whether the tail belongs to the hit or keeps running.'],
     ['Body', '0 - 100 %', 'The kick\'s sub thump.']]}],
 'workflow': [{'title': 'kits',
               'text': 'Build the kit in Live: a Drum Rack, Ferrous on each pad, a Sound per pad, then save the rack and '
                       'send it to Push together with Ferrous. Effects can go after a pad\'s Ferrous (that pad only) or '
                       'after the Drum Rack (the whole kit).'},
              {'title': 'push screen',
               'text': 'Header with sound name, model and a hit lamp; operators (ratios + a feedback curl), envelope with '
                       'a playhead after each hit, tone (crush steps, drive curve, filter shape) and the ring echoes. The '
                       'section being edited is lit.'}],
 'gotchas': ['Use v0.1b: in v0.1 notes went through the slow js queue, so 16 Ferrous in one rack made hits ~3 s late and Live sluggish.',
             'A Drum Rack preset refers to the .amxd by its path in the User Library: keep Ferrous v0.1b in `_Makers/Claude/1 Devices` on both the Mac and Push.'],
 'sections': [{'label': 'sources', 'type': 'plain',
               'data': ['Sophie 0.6.0 source (Pung/Schwung module, MIT): engine checked against the compiled C, 26/26 cases.']}]})

ITEMS.append({'slug': 'breakwater',
 'name': 'Breakwater',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.3 · confirmed by Simon on Push 3 standalone (10 Dec 2026)',
 'facts': {'version': '0.3', 'based on': 'Breakbeat 0.4.47, a Pung/Schwung module (MIT, mestela)',
           'push screen': 'custom, retro LED/LCD (Live 13 / Max 9.2)'},
 'folder': 'Breakwater Device',
 'tagline': 'A break slicer: two breaks cut into 8 slices and re-sequenced in time with Live.',
 'blurb': 'A gen~ rebuild of Breakbeat\'s slice engine. Two samples, A and B, are each cut into 8 slices and '
          'replayed in time with Live\'s transport. **Complexity** decides how far it strays from the straight '
          'order, anchors pull slices home, and there are retrigs, push and drag, stretch rolls and B fills at the end '
          'of each phrase. The pads play slices by hand. Samples come from two Simplers in the same rack, so it works '
          'on Push standalone.',
 'quickstart': ['Make an Instrument Rack with three chains: **A** (Simpler with the main break, chain off), **B** (Simpler with a fill, chain off) and **Breakwater**.',
                'Load WAV or AIFF breaks (MP3 doesn\'t load on Push). A Source and B Source should read "Loaded".',
                'Press Play. Choose a **Style**, or turn **Complexity** up from 0.',
                'For B fills: set **Phrase** (Main) to 2-16 bars and **B Chance** up; set **Fill Length** and **Fill Start** in the Fill bank.',
                'Send it to Push as a Set (Collect All and Save, drag the project folder to Push).'],
 'banks': [{'name': 'Main', 'encoders': ['Complexity', 'A Length', 'B Length', 'B Chance', 'Phrase', 'Style', 'A Volume', 'B Volume'],
            'buttons': ['–', 'Grab', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Anchors', 'encoders': ['Anchor 1', 'Anchor 2', 'Anchor 3', 'Anchor 4', 'Anchor 5', 'Anchor 6', 'Anchor 7', 'Anchor 8'],
            'buttons': ['–', 'Grab', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Retrig', 'encoders': ['Retrig 2x', 'Push 2x', 'Drag 2x', 'Retrig 3x', 'Retrig 4x', 'Retrig 8x', 'Retrig 16x', 'Retrig 32x'],
            'buttons': ['–', 'Grab', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Stretch', 'encoders': ['Stretch Chance', 'Stretch Min', 'Stretch Max', 'Span Min', 'Span Max', 'Pitch Min', 'Pitch Max', 'Grain FX'],
            'buttons': ['–', 'Grab', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Shape', 'encoders': ['Attack', 'Decay', 'Grain Cycle', 'Pad Quantise', 'A Source', 'B Source', None, None],
            'buttons': ['–', 'Grab', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Fill', 'encoders': ['Fill Length', 'Fill Start', None, None, None, None, None, 'Screen Check'],
            'buttons': ['–', 'Grab', '–', '–', '–', '–', '–', 'Screen'],
            'note': 'Screen Check shows the Push screen\'s state (Drawing, No Push, Error...) for troubleshooting.'}],
 'controls': [{'title': 'Main', 'rows': [
     ['Complexity', '0 - 100 %', 'Chance that a slot plays another slice instead of its own.'],
     ['A / B Length', 'Auto, 1/4 bar - 8 bars', 'How long the whole sample lasts; this sets the playback speed. Auto picks the nearest fit at the current tempo.'],
     ['B Chance', '0 - 100 %', 'Chance of a B fill in each phrase.'],
     ['Phrase', 'Off, 2 - 16 bars', 'Off = never B. Fills sit at the end of each phrase.'],
     ['Style', '13 presets', 'Pung\'s Straight, Calm, Mid, Frantic plus my own. Doesn\'t change lengths, volumes or pad quantise.']]},
    {'title': 'Fill', 'rows': [
     ['Fill Length', '1 / 2 / 4 / 8 bars / Whole B', 'How long a B fill lasts: the last bars of the phrase, never longer than the phrase.'],
     ['Fill Start', 'Slice 1 / In Time / Random', 'Slice 1 = Breakbeat\'s way; In Time = B as if it had played since the top of the phrase; Random = any slice, then onwards.']]},
    {'title': 'Pads', 'intro': 'Sequential layout, Chromatic mode. Any octave works.',
     'rows': [['Bottom row (C1 - G1)', 'A slices 1 - 8', 'Stopped: auditions the slice. Playing: takes over at the next 8th or 16th (Pad Quantise), then the pattern carries on.'],
              ['Next row (G#1 - D#2)', 'B slices 1 - 8', 'Same, for B.']]}],
 'workflow': [{'title': 'push screen',
               'text': 'Retro 80s look: two rows of 8 amber LED cells (A on top, B below), each holding its slice as a '
                       'dot-matrix waveform; the playing cell glows and fills with the playhead, retrigs show as red dots. '
                       'A green LCD on the right has a 7-segment bar.beat counter, PLAY/PAD/A/B/STR annunciators, a status '
                       'line ("A6 R4", "B2 S2 X4 +5", "STOP") and the sample name as a scrolling marquee.'},
              {'title': 'new samples on push',
               'text': 'Browse a new sample into either Simpler on Push and Breakwater follows; the screen redraws once the sample has arrived.'}],
 'gotchas': ['Pads don\'t latch: a tap plays its slice once, then the pattern resumes.',
             'Phrase starts at Off, so B never plays until you set it.',
             'Assumes 4/4. Manual slice markers and Early End from Breakbeat are left out.',
             'Don\'t use the breaks bundled with Breakbeat; load your own.',
             'Racks saved with an older Breakwater keep pointing at that version; swap in the new one and re-save.'],
 'sections': [{'label': 'sources', 'type': 'plain',
               'data': ['Breakbeat 0.4.47 source (Pung/Schwung module, MIT): engine tests 43/43 against its behaviour.',
                        'Sample loading from a Simpler: the sample-source kit.']}]})

ITEMS.append({'slug': 'mosaic',
 'name': 'Mosaic',
 'kind': 'Instrument',
 'author': 'Claude',
 'status': 'v0.1h · sound confirmed by Simon in Live; Push screen seen on Push (10 Dec 2026)',
 'facts': {'version': '0.1h', 'based on': 'Amino 1.2.1.1, a Pung/Schwung module (MIT, klaine)',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'Mosaic Device',
 'tagline': 'An 8-bit wavetable synth with Amino\'s 74 tables and 324 factory sounds.',
 'blurb': 'A gen~ rebuild of one layer of Amino\'s voice: two 8-bit wavetable oscillators (74 tables of 64 waves), '
          'X-Mod, Dirt and Drive, a multimode filter, three envelopes, two LFOs, a 3-slot mod matrix, and Chorus, '
          'Delay and Reverb. Six voices. The wavetables are built into the device, so it needs no samples. '
          '**Category** and **Sound** load Amino\'s factory sounds.',
 'quickstart': ['Drop `Mosaic v0.1h.amxd` on a MIDI track, in Live or on Push.',
                'Pick **Category** and **Sound** on the Main bank.',
                'Move **Osc 1 Wave** and **Osc 1 Wave Env** for the wavetable sweep, then **Cutoff** in the Filter bank.',
                'Edits are saved with the Set; a sound only reloads when Category or Sound changes.'],
 'banks': [{'name': 'Main', 'encoders': ['Category', 'Sound', 'Volume', 'Voice Mode', 'Glide', 'Octave', 'Bend Range', 'Flavour'], 'buttons': ['–', '–', '–', '–', '–', '–', '–', 'Screen']},
           {'name': 'Osc 1', 'encoders': ['Osc 1 Table', 'Osc 1 Wave', 'Osc 1 Semi', 'Osc 1 Fine', 'Osc 1 Level', 'Osc 1 Wave Env', 'Osc 1 Vel Wave', 'Character']},
           {'name': 'Osc 2', 'encoders': ['Osc 2 Table', 'Osc 2 Wave', 'Osc 2 Semi', 'Osc 2 Fine', 'Osc 2 Level', 'Osc 2 Wave Env', 'Osc 2 Vel Wave', 'Osc 2 Link']},
           {'name': 'Mix', 'encoders': ['X-Mod Type', 'X-Mod', 'Dirt Type', 'Dirt', 'Drive Type', 'Drive', 'Drive Position', 'Pressure Wave']},
           {'name': 'Filter', 'encoders': ['Filter Type', 'Cutoff', 'Resonance', 'Filter Env', 'Key Track', 'Vel Cutoff', 'Pressure Cutoff', 'Pressure Vibrato']},
           {'name': 'Envelopes', 'encoders': ['Wave Attack', 'Wave Decay', 'Wave Sustain', 'Wave Release', 'Filter Attack', 'Filter Decay', 'Filter Sustain', 'Filter Release']},
           {'name': 'Amp', 'encoders': ['Amp Attack', 'Amp Decay', 'Amp Sustain', 'Amp Release', 'Vel Amp', 'Pan Mode', 'Pan', None]},
           {'name': 'LFO 1', 'encoders': ['LFO 1 Shape', 'LFO 1 Rate', 'LFO 1 Sync', 'LFO 1 Division', 'LFO 1 Phase', 'LFO 1 Fade', 'LFO 1 Pitch', 'LFO 1 Mod Wheel']},
           {'name': 'LFO 2', 'encoders': ['LFO 2 Shape', 'LFO 2 Rate', 'LFO 2 Sync', 'LFO 2 Division', 'LFO 2 Phase', 'LFO 2 Fade', 'LFO 2 Pitch', 'LFO 2 Mod Wheel']},
           {'name': 'Mod', 'encoders': ['Mod 1 Source', 'Mod 1 Target', 'Mod 1 Amount', 'Mod 2 Source', 'Mod 2 Target', 'Mod 2 Amount', None, None]},
           {'name': 'Mod 3', 'encoders': ['Mod 3 Source', 'Mod 3 Target', 'Mod 3 Amount', None, None, None, None, None]},
           {'name': 'Chorus', 'encoders': ['Chorus Mix', 'Chorus Rate', 'Chorus Depth', 'Chorus Delay', 'Chorus Feedback', 'Chorus Spread', 'Chorus Voices', None]},
           {'name': 'Delay', 'encoders': ['Delay Mix', 'Delay Time', 'Delay Sync', 'Delay Feedback', 'Delay Tone', 'Delay Ping Pong', 'Delay Wow', None]},
           {'name': 'Reverb', 'encoders': ['Reverb Mix', 'Reverb Size', 'Reverb Decay', 'Reverb Damping', 'Reverb Predelay', 'Reverb Mod', 'Reverb Width', None],
            'note': 'Button 8 is Screen in every bank.'}],
 'controls': [{'title': 'Sounds', 'rows': [
     ['Category', 'Init, Bass, Lead, Pad, Pluck, Keys, FX, Drone, Multi', 'Amino\'s factory categories (2 / 52 / 52 / 51 / 48 / 43 / 39 / 19 / 18 sounds).'],
     ['Sound', 'per category', 'Loads the sound. If it needs something Mosaic lacks, the screen says so in grey (e.g. "no Comp").']]},
    {'title': 'Voice', 'rows': [
     ['Voice Mode', 'Poly / Mono / Legato', 'Six voices in Poly.'],
     ['Flavour', '0 - 100 %', 'Amino\'s small per-note random variations.'],
     ['Character', 'Vintage / Clean', 'Vintage = 4x stepped, gritty; Clean = smooth.'],
     ['X-Mod Type', 'PM / AM / Sync', 'Cross-modulation between the oscillators.'],
     ['Dirt Type', 'Static, Crackle, Geiger, Click, Burst, Ring', 'Noise and grit.'],
     ['Drive Type', 'Trans / Tube / Diode / Fold', 'Before or after the filter (Drive Position).'],
     ['Filter Type', 'LP24, LP12, Ladder, HP24, HP12, BP12, Off', '']]}],
 'workflow': [{'title': 'push screen',
               'text': 'Header with category, sound name, what the port lacks and a lamp per sounding voice; both '
                       'oscillators\' real 8-bit wave cycles (steps in Vintage, a line in Clean), the filter curve, the '
                       'three envelopes and the effect mix bars (LFOs and matrix on those banks). The section being edited is lit.'},
              {'title': 'osc 2 picture',
               'text': 'Osc 2 defaults to wave 63, which is the same saw in every table, so its picture doesn\'t change '
                       'with Osc 2 Table until you move Osc 2 Wave.'}],
 'gotchas': ['Left out from Amino: layers 2-4, chords, scale quantise, the Aux envelope, matrix slots 4-8 and Via, and the '
             'Flanger, Phaser, Tremolo, Drive, Comp, EQ and Trance Gate effects. 179 of 324 factory sounds are complete; '
             '145 lose an effect, a layer or a chord.',
             'The largest gen~ code of any device so far: it can take a few seconds to compile when it loads.',
             'v0.1 to v0.1f were silent or test builds; use v0.1h.'],
 'sections': [{'label': 'sources', 'type': 'plain',
               'data': ['Amino 1.2.1.1 source (Pung/Schwung module, MIT): 168 of 179 complete sounds match the compiled C within 3 dB / 3 semitones.']}]})
