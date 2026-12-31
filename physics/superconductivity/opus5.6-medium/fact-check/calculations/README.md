# Fact-check calculations: superconductivity
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 with numpy (run with Python 3.13, numpy 2.5).

- `recalculation.py`: life of the current in a copper ring, pair size and overlap, lead's magnetic limit, isotope slope, temperatures. Run `python3 recalculation.py`. Result: the ring's current fades in about 0.4 ms; 1,600 nm is about 5,600 aluminum atoms; lead resists 8.5 thousandths of a tesla at 6.8 K. Output in `recalculation-result.txt`.
- `floating_magnet.py`: a separate calculation of the magnet over the lead bowl, then a check of the film's saved field lines. Run `python3 floating_magnet.py PATH`, where PATH is the unpacked source folder that holds `src/cache/bowl.npz` and `ball.npz`. Result: it floats at 0.19 cm on the bowl's scale (film 0.196), is steady sideways, puts at most 8.4 thousandths of a tesla near the lead, and no field line passes through the lead. Output in `floating_magnet-result.txt`.

As first run, with file paths turned into arguments.
