# Foucault's Pendulum: check scripts

Python 3, standard library only.

| File | What it checks | Run | Result |
|---|---|---|---|
| `swing_from_outside.py` | The pendulum followed from outside the turning Earth, with only gravity and the wire acting on the ball. The turning seen from the floor is then measured. Also the full-turn times, the floor speed, the steering per lap and the size of a 28 kg lead ball | `python3 swing_from_outside.py` | Paris 16.43 s a swing, 11.33 degrees an hour clockwise, 2.71 mm further each time, a full turn in 31 h 47 min; the pole 15.03 degrees an hour; the equator 0; steering 271 degrees at Paris. The ball passes 0.43 mm from the centre, not the 3 mm given in the film's notes |
| `swing_from_outside.results.txt` | Output of the script | | |

**Checked by hand, so no script exists:** which line turns on screen from 2:59 to 3:05, and how fast the hall turns at the end. Both were read in the film's own code and compared with its frames.
