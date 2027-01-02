# Calculations: Twin Paradox

Written for the fact-check. The six relativity films were first checked by one script; `calc.py` is this film's part of it, split out unchanged. The split parts give the same output as the original.

- `calc.py`: ages, Doppler factors, when each twin receives the other's flashes, the years skipped at the seam, and the CERN muon lifetime. Run: `python3 calc.py` (needs numpy). Result: factor 1.667, ten flashes against six, seam 6.4 years, 64.4 millionths of a second. All agree with the film.
- `calc-output.txt`: the output.
- `three_maps.py`: the earlier 4:59 cut. Ages on three maps, clocks started by a flash from the middle, the 6.4-year jump, what Ada sees against what she works out, and where the clocks are drawn at 3:24. Run: `python3 three_maps.py` (no extra packages). Result: every number agrees with the film, but the star's clock passes Ada reading 0.46 instead of 5.
- `three_maps-output.txt`: the output.
- `telescope.py`: the 10:01 cut. The whole chain of numbers from 4 light-years and 80% of light speed, the light's travel time on each of Ada's two maps (1.33 and 12 years), and 30 pairs of ages read off the screen. Run: `python3 telescope.py` (no extra packages). Result: every number agrees with the film, except that the sum printed at 4:26 gives 13.6, not 13.7.
- `telescope-output.txt`: the output.
- `head_start.py`: the 11:31 cut, mainly the new passages at 4:33 to 5:07 and 5:34 to 8:03. Ada's 97.6% and 22% worked out from the turn and the reunion themselves, the two races of light, the 3.2-year gap, whether the shortcut "speed times distance" always works, and ages read off the screen. Run: `python3 head_start.py` (no extra packages). Result: every number agrees with the film.
- `head_start-output.txt`: the output.
- `triangle.py`: the 12:17 cut, the new scene at 1:13 to 2:17. The film's chain of steps from 4 light-years and 80% of light speed to 3 years, a separate check that the same flash goes straight up on the ship, many small ticks adding up to one big triangle, and why motion cannot change heights. Run: `python3 triangle.py` (no extra packages). Result: every step agrees with the film.
- `triangle-output.txt`: the output.
- `restructured_cut.py`: the 11:08 cut. The film's numbers in its own order, "now" worked out from one flash of light and checked against the Lorentz transformation, the detour counter, ten ages read off the screen, and the two drawings that are not to one scale. Run: `python3 restructured_cut.py` (no extra packages). Result: every number agrees with the film.
- `restructured_cut-output.txt`: the output.

## The checks of 2 January 2027

These scripts measure the finished films. They are the ones used for the report. The file paths are now arguments, and some were joined or got a comment. I ran each one again before saving it, and the results are the same. The speeds, paces and comparisons in the report come from them. They need numpy and ffmpeg. The first 11:44 cut, the 12:49 cut and the 12:09 cut are not published, so those runs can't be repeated without the files.

- `light_tracker.py`: follows the flash of light frame by frame and fits a straight line through its places. The next three scripts use it.
- `light_speed_first_version.py`: the first 11:44 cut. Result: Ada's light 7.1% too fast at 1:43 and Ben's 5.5% too fast at 3:41. The last line (159.5) is not a speed of light: its window runs into the moment when the picture starts to move.
- `light_speed_first_version-output.txt`: the output.
- `light_speed_corrected.py`: the corrected 11:44 cut, both scenes, and the faster ball and the heart. Result: the same speed for both twins to within 0.1%.
- `light_speed_corrected-output.txt`: the output.
- `light_speed_way_home.py`: the corrected 11:44 cut, Ada's map of the way home at 10:08. New: written when these scripts were saved, to replace the failed line above. Result: 203.1 pixels a second, as the scale of the map asks.
- `light_speed_way_home-output.txt`: the output.
- `light_speed_12m49s.py`: the 12:49 cut. Result: 121 pixels a second for Ada's light and 132 for Ben's. The two lines for the ball have large errors and were not used.
- `light_speed_12m49s-output.txt`: the output.
- `compare_versions.py`: every frame of the two 11:44 cuts. Result: they differ only at the places that were corrected, and in single frames where a moving line or number comes a moment earlier or later.
- `compare_versions-output.txt`: the output.
- `compare_sound.py`: the two soundtracks. Result: new only at 6:57 to 7:04, 7:24 to 7:28 and 10:46 to 10:52. Everywhere else the same sound, at most half a thousandth of a second apart. The quiet ticks at 1:45 to 2:01, which moved with the clocks, are too soft to cross the script's limit.
- `compare_sound-output.txt`: the output.
- `pace.py`: how fast each sentence is spoken. Result: four key sentences went from 211 to 229 words a minute down to 195 to 209.
- `pace_first_version-output.txt`, `pace_corrected-output.txt`: the output for both 11:44 cuts.
- `flash_scan.py`: single frames that flash up, and dark frames, in the corrected 11:44 cut. Result: no flash. I looked at the strongest frame of each of the 56 stretches in the list, and all are small moving things.
- `flash_scan-output.txt`: the output.
- `caption_overlaps.py`: words and drawings that fade over each other, in the corrected 11:44 cut. Result: five short places, at 1:54, 3:07, 4:38, 4:50 and 10:52. The rest of the list is things that move or pulse. New in the report: the first version of the recheck named only the one at 1:54.
- `caption_overlaps-output.txt`: the output.
- `compare_with_published.py`: the 12:09 and 12:49 cuts against the published 11:33 film. Result: nothing changed before the new scene. After it, only small timing differences, blinks and moving dots.
- `compare_with_published_12m09s-output.txt`, `compare_with_published_12m49s-output.txt`: the output.

**Not saved:** the calculations for the 12:09, 12:49 and 11:44 sections were run once, without keeping the scripts. That covers the ball and light counts, the clocks on Ada's two maps, and the gentler turn.

- The counts can be repeated by hand. Take a ball at 0.9 ÷ √2 = 0.636 of light speed, whose count never fits exactly. On the ship, 10 trips of the ball last 15.71 trips of the light, so for everyone they end between the 15th and the 16th. For Ben each trip of the light takes 5/3 as long. So his time is between 15 × 5/3 ÷ 15.71 = 1.59 and 16 × 5/3 ÷ 15.71 = 1.70 times Ada's. After 1,000 trips (1,571.3 of the light) it is between 1.6663 and 1.6674.
- The clocks on Ada's two maps are also worked out in `three_maps.py` and `restructured_cut.py`.
- The speech recognition run is not saved either.
