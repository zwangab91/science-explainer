# Entanglement and Bell's theorem: check scripts

Python 3, standard library only. Split from one longer script used on five films. The arithmetic is unchanged, and the results match the original run.

| File | What it checks | Run | Result |
|---|---|---|---|
| `recalculation.py` | Chance of luck in Delft 2015 and Zurich 2023, the 85% limit, match rates by angle, light travel time over 1,280 m, the photon record as a score | `python3 recalculation.py` | 0.0391; about 10^-108.5; 85.36%; 96.0% and 16.5%; 4.27 µs; 85.34% |
| `plans.py` | How many lamp combinations each of the 16 fixed plans wins | `python3 plans.py` | 8 plans win three of four, 8 win one of four, none wins four |
| `*.results.txt` | Output of each script | | |

**Checked by hand, so no script exists:** the ticks on the plans table and the 15-round sample list, the detector angles, the light travel time to the Moon, and the argument about hidden influences.
