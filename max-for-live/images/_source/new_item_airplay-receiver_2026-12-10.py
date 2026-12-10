# Appended to max-for-live/site_data.py on 10 Dec 2026: AirPlay Receiver v0.1.
# Bank from the built .amxd parameterbanks; text from its READ ME and Simon's test (10 Dec 00:16).

ITEMS.append({'slug': 'airplay-receiver',
 'name': 'AirPlay Receiver',
 'kind': 'Audio Effect',
 'author': 'Claude',
 'status': 'v0.1 · confirmed by Simon on Push 3 standalone (10 Dec 2026): plays cleanly, cover art shows',
 'facts': {'version': '0.1', 'based on': 'clean-room AirPlay 1 receiver (protocol from shairport-sync, MIT; ALAC decoder after David Hammerton)',
           'push screen': 'custom (Live 13 / Max 9.2)'},
 'folder': 'AirPlay Receiver Device',
 'tagline': 'Turns Push 3 into an AirPlay speaker: whatever the iPhone plays comes out of this track.',
 'blurb': 'An audio effect that makes the Push show up in the iPhone\'s AirPlay list. A Node script inside the device '
          'answers the AirPlay 1 handshake, decrypts the stream and decodes Apple Lossless in JavaScript; the audio '
          'then plays through a buffer~ ring and gen~, the same route as SW Radio Standalone. Whatever is already on '
          'the track passes through as well. No Pung or Push Hack code is used.',
 'quickstart': ['Put `AirPlay Receiver v0.1.amxd` on an audio track (empty is fine) and monitor the track. **Status** should say Waiting.',
                'On the iPhone, open AirPlay (Control Centre, or the AirPlay button in Music) and pick **Push 3**.',
                'Status goes Connected, then Playing. Set the level with **Gain**, or let the phone\'s volume buttons drive it.',
                'To record it: another audio track with Input Type = this track, Post FX, and record.'],
 'banks': [{'name': 'AirPlay', 'encoders': ['Listen', 'Gain', 'Phone Vol', 'Latency', 'Name', 'Status', None, None],
            'buttons': ['–', 'Listen', 'Screen', '–', '–', '–', '–', '–']}],
 'controls': [{'title': 'AirPlay', 'rows': [
     ['Listen', 'Off / On', 'On = the Push appears in the iPhone\'s AirPlay list; Off = it disappears.'],
     ['Gain', '-70 to +12 dB', 'Output level.'],
     ['Phone Vol', 'Follow / Ignore', 'Follow = the iPhone\'s volume buttons change the level here too.'],
     ['Latency', '100 - 2000 ms', 'Audio held in hand before playing (default 500 ms). Raise it if Wi-Fi drops cause clicks.'],
     ['Name', 'Push 3 / Push AirPlay / Ableton Push / Studio Push', 'The name shown on the iPhone.'],
     ['Status', 'read-out', 'Off, Waiting, Connected, Playing, Paused or Error.']]}],
 'workflow': [{'title': 'push screen',
               'text': 'Cover art (or a blue AirPlay mark), song title, artist and album, a progress bar with elapsed and '
                       'remaining time, the status, the receiver name, the packet rate (about 125 pkt/s) and a stereo level meter.'},
              {'title': 'on the mac',
               'text': 'macOS\'s own AirPlay Receiver holds port 5000, so in Live on the Mac the device uses 5001; macOS may '
                       'ask once to allow incoming connections.'}],
 'gotchas': ['AirPlay 1 only: no AirPlay 2 features (multi-room, Home app speaker groups). The iPhone treats it as an AirPlay 1 speaker.',
             'Phone and Push must be on the same Wi-Fi network.',
             'You hear it only if the track is monitored or armed.'],
 'sections': [{'label': 'sources', 'type': 'plain',
               'data': ['shairport-sync (Mike Brady, MIT): protocol details and the published AirPort Express key.',
                        'David Hammerton\'s ALAC decoder, ported to JavaScript (bit-exact against ffmpeg on test files).',
                        'AirPlay Probe v0.1 (9 Dec 2026): showed Node on Push standalone can listen on TCP 5000 and answer mDNS.']}]})
