# Maxwell's Equations: check scripts

Python 3 with numpy. These were typed into the shell during the check and saved as files afterwards, with the same arithmetic. The numbers printed match the original run.

| File | What it checks | Run | Result |
|---|---|---|---|
| `check_numbers.py` | X-ray energy and how far it gets into skin, the speed from the two strengths, Weber's constant, Fizeau's leagues, the nearest star | `python3 check_numbers.py` | 1 billion billion wiggles a second is 4.1 keV and fades in about 0.13 mm; ten times faster gets through skin; 299,792,458 m/s; 310,738 km/s; 315,324 km/s; 40.2 trillion km |
| `ring_directions.py` | Whether the field in the picture was growing or shrinking at the five moments looked at, to compare with the way the rings turn | `python3 ring_directions.py <the film's cues.json>` | Falling, rising, rising, falling, falling. The rings in the frames turn the right way each time (compared by eye). |
| `ripple_sign.py` | Which way the first part of the ripple points | `python3 ripple_sign.py <folder with the film's phys.py>` | Down first for a plus charge pushed up first. The single-line scene draws it up first. |

The `.results.txt` files hold the output. The lines with density 1.06 and 1.5 mm of skin in `check_numbers.py` were worked out by hand for the report and added when saving.

The attenuation values are read from the NIST table for soft tissue (linked in the report). The film's own test, `python3 phys.py` in its source folder, was also run: rules 3 and 4 hold to about 2 parts in 100,000.
