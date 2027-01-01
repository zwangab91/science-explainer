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
