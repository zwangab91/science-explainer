# Fact-check calculations: laser cooling
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 with numpy (run with Python 3.13, numpy 2.5).

- `numbers_and_cooling.py`: recoil, number of hits, Doppler limit, boats, fountain clock, the drop test at 40 and 240 millionths, a separate 3D cooling simulation and the hit counters. Run `python3 numbers_and_cooling.py`. Result: 33,944 hits, at least 1.10 ms, limit 235 millionths of a degree; the simulation ends near 230. The drop test uses the film's own random seed on purpose. Output in `numbers_and_cooling-result.txt`.
- `cooling_from_film_start.py`: the same simulation started like the film's 400 atoms. Run `python3 cooling_from_film_start.py`. Result: about 19 thousandths of a degree at 19 microseconds, 230 millionths at 227, then steady. Output in `cooling_from_film_start-result.txt`.

As first run, with one fix: `cooling_from_film_start.py` first divided the printed temperature by 3 twice. The report used the corrected values.
