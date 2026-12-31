# Calculations: Twin Paradox

Written for the fact-check. The six relativity films were first checked by one script; `calc.py` is this film's part of it, split out unchanged. The split parts give the same output as the original.

- `calc.py`: ages, Doppler factors, when each twin receives the other's flashes, the years skipped at the seam, and the CERN muon lifetime. Run: `python3 calc.py` (needs numpy). Result: factor 1.667, ten flashes against six, seam 6.4 years, 64.4 millionths of a second. All agree with the film.
- `calc-output.txt`: the output.
- `three_maps.py`: the revised 4:59 cut. Ages on three maps, clocks started by a flash from the middle, the 6.4-year jump, what Ada sees against what she works out, and where the clocks are drawn at 3:24. Run: `python3 three_maps.py` (no extra packages). Result: every number agrees with the film, but the star's clock passes Ada reading 0.46 instead of 5.
- `three_maps-output.txt`: the output.
