# Working notes for "Gradient and Curl"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Story: impossible staircase hook; gradient = steepest uphill on a foggy mountain; curl = a paddle wheel in a river; a gradient never curls; curling electric field drives a generator. Last line: "If it curls, there was never a hill."
- Reusable: engine.py (CPU moderngl renderer, shadows, depth of field, bloom), scenes.py (mountain, river and paddle wheel, whirlpool, generator, night city, Penrose staircase), verify.py (numeric physics checks).
- Physics traps: field arrows must show E (push on a positive charge) and be labelled; electrons go the opposite way. A small paddle wheel turns at half the curl (exact for linear drag only). An ideal whirlpool has zero curl away from its centre: the wheel is carried round but does not turn. Generator push is strongest when the flux is changing fastest, not when flux is largest. Draw gradient arrows in proportion to slope; do not cap them.
- Production traps: ffmpeg -shortest cut off the last 5 s; leave it out.
