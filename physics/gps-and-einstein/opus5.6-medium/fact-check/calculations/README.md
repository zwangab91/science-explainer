# GPS and Einstein: check scripts

Python 3 with numpy. `dialmeas.py` also needs Pillow and ffmpeg.

| File | What it checks | Run | Result |
|---|---|---|---|
| `gps.py` | An independent position calculation from the 32 real orbits: the shift after a day without relativity, the shift when only the orbit-shape term is left out, and the true clock offsets for the labels at 3:03 and 3:05 | `python3 gps.py ACY2413_2.TXT timeline.json` | 12 cm at one moment (13 cm on average over the day); 5.6 m on average, 13 m at most in New York; satellite 7 is 46 billionths of a second behind, where the first cut showed it ahead |
| `gps.results.txt` | Output of the script | | |
| `dialmeas.py` | The direction of the clock's long hand, measured from the film's frames every 0.2 s from 2:53 | `python3 dialmeas.py film.mp4` | The hand is fastest (about 350 degrees a second) when the satellite is closest, and 60 to 70 far away. It should be the other way round. |
| `dialmeas.results.txt` | Output of the script. The line at 178.8 s falls on a change of picture and is not a real reading. | | |

`ACY2413_2.TXT` (public GPS orbit file from the FAA) and `timeline.json` are in the film's own source package, in `phys/` and `web/`. Both checks were made on the first cut, before the correction.

**Not kept:** the step-by-step sum of the clock rate around one orbit (45.8 billionths behind). It was typed into the shell.
