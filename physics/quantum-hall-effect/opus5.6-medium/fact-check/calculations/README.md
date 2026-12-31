# Fact-check calculations: the quantum Hall effect
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 with numpy (run with Python 3.13, numpy 2.5).

- `edge_lanes.py`: how much of an electron wave gets past a flaw, with and without a magnetic field, by a different method from the film's (recursive Green's functions on a grid). Run `python3 edge_lanes.py`. Result: exactly 1, 2 and 3 lanes with the field, flaw or no flaw; 4.0 falls to 2.0 without it. Output in `edge_lanes-result.txt`.

As first run, unchanged. The code that counted the ribbon's turns (3:03 to 3:26) was not kept.
