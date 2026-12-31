# The Equivalence Principle: check script

Python 3 with numpy.

| File | What it checks | Run | Result |
|---|---|---|---|
| `fall.py` | How far apart two objects end up after falling from the Earth's distance to the Sun, if they differ by the satellite's limit. Done with a formula and again step by step. | `python3 fall.py` | 12.0 mm for 7 parts in 10^15, 9.4 mm for two standard deviations. Multiplying the limit by the distance gives only 1 mm, which is wrong. |
| `fall.results.txt` | Output of the script | | |

This is the calculation behind the real error in the report, made on the first cut of the film.

**Checked by hand, so no script exists:** the lean of the balloon and the strength of gravity at the space station.
