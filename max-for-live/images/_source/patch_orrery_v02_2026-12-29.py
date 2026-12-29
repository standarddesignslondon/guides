# Updates the Orrery page in max-for-live/site_data.py for v0.2 (Print to clip). Refuses to run twice.
import shutil, sys
F = "site_data.py"
s = open(F).read()
if "Print to clip (v0.2)" in s:
    sys.exit("already patched")
shutil.copy(F, "images/_source/site_data_backup_2026-12-29.py")
R = [
("'status': 'v0.1 · new (27 Dec 2026); not yet tried on Push',",
 "'status': 'v0.2 · Print to clip added (29 Dec 2026); v0.1 works in Live and on Push (Simon, 29 Dec); Print untested',"),
("thousands of bars. An original device in the spirit of Loss Prevention's Chronologies, with everything that does, plus Chance, Transpose, \"\n          '10 starting patterns, 256 memories and a Push screen.',",
 "thousands of bars. An original device in the spirit of Loss Prevention's Chronologies, with everything that does, plus Chance, Transpose, \"\n          '10 starting patterns, 256 memories, a Push screen and (v0.2) Print to clip, which writes the pattern into the next empty clip slot.',"),
("           'version': '0.1',", "           'version': '0.2',"),
("['Put `Orrery v0.1.amxd` on", "['Put `Orrery v0.2.amxd` on"),
("                'Store what you like in a **memory** (Group + Number, then Store).'],",
 "                'Store what you like in a **memory** (Group + Number, then Store).',\n"
 "                'Press **PRINT** to write the next bars into the first empty clip slot of the track, as a variation to launch later.'],"),
("                        ['Screen', 'Off / On', 'The custom Push screen.'],",
 "                        ['Print', 'button', 'Writes the rings into a new MIDI clip in the first empty slot of this track (adds a scene if the track is full).'],\n"
 "                        ['Max Bars', '1-128', 'Longest clip Print makes (default 8). If the whole pattern repeats sooner, it prints whole cycles instead.'],\n"
 "                        ['From', 'Now / Start', 'Now: from the next bar line, as the rings are at that moment. Start: from bar 1.'],\n"
 "                        ['Screen', 'Off / On', 'The custom Push screen.'],"),
("            'buttons': ['On', 'Reverse', 'Invert', 'Reset', 'Reset All', 'Rotate All', 'Screen'],\n"
 "            'note': 'One bank per ring, all alike: **On** is button 2, **Reverse** 3, **Invert** 4, **Reset** 5, **Reset All** 6, **Rotate All** 7, '\n"
 "                    '**Screen** 8.'},",
 "            'buttons': ['On', 'Reverse', 'Invert', 'Reset', 'Reset All', 'Print', 'Screen'],\n"
 "            'note': 'One bank per ring, all alike: **On** is button 2, **Reverse** 3, **Invert** 4, **Reset** 5, **Reset All** 6, **Print** 7, '\n"
 "                    '**Screen** 8. (v0.1 had Rotate All on 7; it is still in the All Rings bank.)'},"),
("            'encoders': ['Preset', 'Transpose', '-', '-', '-', '-', '-', '-'],\n"
 "            'buttons': ['Reset All', 'Reverse All', 'Rotate All', 'Invert All', '-', '-', 'Screen'],\n"
 "            'note': '**Reset All** is button 2, **Reverse All** 3, **Rotate All** 4, **Invert All** 5, **Screen** 8.'},",
 "            'encoders': ['Preset', 'Transpose', 'Print Bars', 'Print From', '-', '-', '-', '-'],\n"
 "            'buttons': ['Reset All', 'Reverse All', 'Rotate All', 'Invert All', 'Print', '-', 'Screen'],\n"
 "            'note': '**Reset All** is button 2, **Reverse All** 3, **Rotate All** 4, **Invert All** 5, **Print** 6, **Screen** 8.'},"),
("              {'title': 'saving',",
 "              {'title': 'Print to clip (v0.2)',\n"
 "               'text': 'Play, tweak until it sounds right, press **Print**: the next Max Bars bars (from the next bar line, carrying on from any '\n"
 "                       'Reverse, Reset or Rotate) go into a new clip in the first empty slot of the track, named e.g. \"Orrery 8 bars from bar 17\". '\n"
 "                       'If the whole pattern lines up again sooner, it prints whole cycles ending on a bar line so the clip loops seamlessly. '\n"
 "                       'Chance is rolled once per print, so printing again gives another variation. It follows the time signature. The status '\n"
 "                       'line under the button (and the bottom of the Push screen) says what it did.'},\n"
 "              {'title': 'saving',"),
(" 'gotchas': [\"Pressing Play from bar 1 should sound the first downbeat; this depends on Max's tempo-synced clock and is untested.\",",
 " 'gotchas': ['Orrery keeps playing live while a printed clip plays, so you hear both: switch the rings off or the device off, or move the clips to a track without Orrery.',\n"
 "             'Print Bars and From are not stored in memories.',"),
("'caption': 'The Live face: the rings, one row of controls per ring, all-ring buttons and the memory map (layout mock-up)'}",
 "'caption': 'The Live face: the rings, one row of controls per ring, all-ring buttons and the memory map (v0.1 layout mock-up; v0.2 adds a Print column before the memories)'}"),
("Tests: `node '\n                        'tests/test_core.js` (45) and `node tests/test_ctl.js` (34).']}]})",
 "Tests: `node '\n                        'tests/test_core.js` (45), `node tests/test_ctl.js` (34) and `node tests/test_print.js` (21, against a fake Live Set).']}]})"),
]
i = s.index("ITEMS.append({'slug': 'orrery',")
j = s.index("ITEMS.append(", i + 10)
blk = s[i:j]
for a, b in R:
    if blk.count(a) != 1:
        sys.exit("not found once: " + a[:70])
    blk = blk.replace(a, b)
s = s[:i] + blk + s[j:]
open(F, "w").write(s)
print("patched")
