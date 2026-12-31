# Check scripts: Olbers' Paradox

Written for the independent fact-check. The report is `fact-checks/olbers-paradox.md`.

| File | What it checks | Command | Result |
|---|---|---|---|
| `check_numbers.py` | Layers in the window, distance until a line of sight meets a star, full Moon, midday and full-sky brightness, the forest step, star lifetimes, the stretched afterglow, and how bright land is beside the sky in microwaves | `python3 check_numbers.py` | All spoken numbers hold. In microwaves the land is about 100 to 2,700 times brighter than the sky, the opposite of the picture at 3:27 to 3:31 |
| `check_night_sky.py` | Where Orion, Sirius, the Hyades and Pleiades should stand over the lake, and the date and Sun direction this implies | `python3 check_night_sky.py` | Star positions match the film; early April, after nightfall |
| `check_frames.py` | Star cover in the window, and sky, land and lake brightness in the microwave picture, measured from the film | `python3 check_frames.py film.mp4` | Window cover agrees with the labels within a few points; the sky is drawn brighter than the land |

Saved output is in the matching `.results.txt` files. `check_numbers.py` and `check_night_sky.py` need only Python 3. `check_frames.py` needs ffmpeg, numpy and Pillow.
