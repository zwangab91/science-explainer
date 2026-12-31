# Fact-check calculations: Brownian motion
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 with numpy (run with Python 3.13, numpy 2.5).

- `recalculation.py`: jiggle of a speck, a pollen grain and a person, hits per second, push per hit, Perrin's 30-second jumps, and a person in a bath. Run `python3 recalculation.py`. Result: a 0.001 mm speck moves about 0.001 mm in a second, with 1.5 x 10^19 hits a second. Output in `recalculation-result.txt`.
- `person_in_bath.py`: the one number found wrong (2:04). It compares the simple formula with the exact answer for a body that needs hours to forget its motion. Run `python3 person_in_bath.py`. Result: about 0.000 000 01 mm in the first second, 170 to 250 times less than the simple formula gives. Output in `person_in_bath-result.txt`.

As first run, unchanged.
