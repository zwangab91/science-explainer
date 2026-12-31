# Working notes for "GPS and Einstein"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- 4:06, 1080p30, Kokoro af_heart.
- Core physics trap: "10 km a day without relativity" is wrong for a real phone. A clock error shared by all satellites goes into the receiver's own clock; after a day the dot moves about 12 cm. What breaks is the time (30 ns promise gone in 67 s). Leaving out only the orbit-shape (eccentricity) term moves the dot 5.6 m on average, 13 m at most. phys/sim.py computes this from 32 real orbits.
- The orbit numbers were checked by script against the original FAA file: all 256 match. The 12 cm is for one moment; over the day it ranges from 2 to 30 cm, average 13.
- Fact-check found two reversed signs, both in pictures (first cut; both corrected in the published film and its code): the clock hand at 2:53 raced near Earth instead of slowing (film.js scene `ecc`), and every ahead/behind number at 3:01 was swapped (`wob` in util.js needed a minus; just after closest approach a clock is behind). Position sizes were unaffected.
- Sign trap: a satellite clock runs slow near Earth, so it is BEHIND just after its closest point: offset = -(2 sqrt(GM a)/c^2) e sin E.
- Reusable (three.js, web/): real GPS constellation, GPS satellite, New York relief map with real terrain, night city and street with a dot, phone in a car mount, 1977 console with switch, circuit board.
- Render: about 25 min at 1080p30 with 4 workers; `render.mjs frames=12,13,50 force=1` redoes only listed frames.
- Traps: overlay labels must be faded with the scene, or they hang on black at cuts; clamp HDR values before bloom or lights flicker; put a dark plate behind captions over street lamps.
