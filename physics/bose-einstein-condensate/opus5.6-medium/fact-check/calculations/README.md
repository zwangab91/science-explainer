# Bose–Einstein Condensate: check scripts

Python 3 with numpy and scipy.

| File | What it checks | Run | Result |
|---|---|---|---|
| `check_numbers.py` | Speed and wavelength at room temperature, the wave at 170 nK, the overlap threshold, coin odds, the share of atoms in one wave and the number of states in the film's trap | `python3 check_numbers.py` | 293 m/s, 0.0156 nm, 454 nm, 1.377, 2^100 and 1/101, 38% / 62% / 94%, 101,600 states |
| `fringes.py` | Stripe spacing and contrast in the film's own simulation of the 1997 experiment | `python3 gp.py both` in the film's source folder (about 2 minutes), then `python3 fringes.py cache/gp_both.npz` | Average spacing 16.4 thousandths of a millimeter, from 11.8 to 21.8 |

The `.results.txt` files hold the output. The simulation output is 144 MB, so it is not kept here. `fringes.py` was typed into the shell during the check and saved as a file afterwards.
