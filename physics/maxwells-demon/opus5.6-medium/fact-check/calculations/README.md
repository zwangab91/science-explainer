# Fact-check calculations: Maxwell's demon
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 with numpy (run with Python 3.13, numpy 2.5).

PATH below is the film's unpacked source folder, which holds `web/sim/*.bin`.

- `labels.py`: small numbers printed on screen, the energy to erase a bit, a mosquito's energy and air speed. Run `python3 labels.py PATH`. Result: 2.8e-21 joules a bit, 2.2e-8 joules a terabyte, 471 m/s. Output in `labels-result.txt`.
- `sim_and_erasure.py`: temperatures and energy read from the film's saved molecules, a count of flap crossings, and a separate simulation of erasing one bit. Run `python3 sim_and_erasure.py PATH`. Result: energy steady to 1 part in 10 million; 16 through and 15 back at 30 s; erasing costs 3.6, 1.89 and 1.22 times the limit at 5, 25 and 100 s. Output in `sim_and_erasure-result.txt`.
- `sorted_share.py`: how well sorted the box is around 0:54. Run `python3 sorted_share.py PATH`. Result: 62 to 70% of the fast half on the right, 57 to 65% of the slow half on the left. Output in `sorted_share-result.txt`.
- `open_door.py`: temperatures after the door stays open. Run `python3 open_door.py PATH`. Result: swings to 71 and -24 °C at 79.5 s. Output in `open_door-result.txt`.

As first run, with file paths turned into arguments.
