# The Hammer and the Feather: check scripts

Python 3, standard library only.

| File | What it checks | Run | Result |
|---|---|---|---|
| `fall_times.py` | Every fall in the film with a simple air-drag law (not the film's own falling-plate model): the room, the paper, the four tubes and the Moon; the feather's steady speed; the air's push on the hammer; how far the Moon moves | `python3 fall_times.py` | Tubes 1.0 to 1.2, 0.54 to 0.58, 0.49 and 0.48 s; steady speed 1.0 to 1.2 m/s; Moon 1.2 s; the Moon moves 1.2 to 1.3 hundred-millionths of a proton's width |
| `fall_times.results.txt` | Output of the script | | |
| `sun_height.py` | Where the Sun stood at the landing site at the drop, and which side of the Moon was lit | `python3 sun_height.py` | 39.5 degrees high (film: 35.4); Sun overhead at 49 degrees east, so the eastern side was lit |
| `sun_height.results.txt` | Output of the script | | |

**Checked by hand, so no script exists:** the "slowed 3, 4, 4.5 and 14 times" labels, read from the film's own code and compared with its frames, and the lengths of the arrows. The 2.4 s for the flat sheet comes from running the film's own falling-plate model.
