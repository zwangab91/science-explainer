# Weighing the Earth: check scripts

Python 3, standard library only.

| File | What it checks | Run | Result |
|---|---|---|---|
| `balance.py` | Cavendish's balance rebuilt from the measurements in his 1798 paper: the pull, the grain of sand, the distance and mass ratios, how far the arm moves, and the average of his 29 results | `python3 balance.py` | 1.52 x 10^-7 newtons, a grain 0.22 mm across; 47 million; 28.3 million; 7.7 mm from side to side; average 5.448, and 5.48 if 4.88 is read as 5.88 |
| `balance.results.txt` | Output of the script | | |
| `damping.py` | How fast the arm's swing died down in his readings of 6 September 1797 | `python3 damping.py` | About 5 to 6 percent lost per swing. The film's graph uses 14 percent. |
| `damping.results.txt` | Output of the script | | |

**Checked by hand, so no script exists:** the mug of sand (0.46 litres) and the size of the core in the cutaway, which was read in the film's own code.
