# Working notes for "Foucault's Pendulum"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31, 3:42, 1080p24, free cloud pipeline.
- Story: the floor is moving and you feel nothing; Panthéon 1851, cord burned, pin cuts sand, 11 degrees an hour; no sideways force, so maybe the floor turns; turntable (outside, riding, twisted string); the building turns round the swing; poles 24 h, Paris 32 h, equator never; why: the floor as a car on a circle of latitude, steering adds up to 271 degrees; a day's tracks; "The ball isn't turning. You are."
- Reusable (three.js, src/web): hall.js + hall.py/bake.py/pack.py = a big domed church with calculated daylight, movable sun, light shafts, mirror floor; seven standing visitors (Rocketbox); wood turntable with tea and books; globe with a car and steering wheel; pole views; sand ridge that gets cut; camera blur for fast moves (FAST list in main.js).
- Physics: phys.py solves the full motion (11.32 deg/h, 16.42 s, 2.7 mm a swing at 3 m). Car steering per lap = 360 x sin(latitude) exactly, so the picture is an equivalence, not a loose analogy. Sources disagree on ball size (17 or 38 cm; 28 kg of lead fits 17), so the film gives none.
- Traps: two stone faces in the same plane flicker, only visible at full size (glitch.py finds it: look for repeated hits at one spot); a baked light can hold sunlight leaked in behind cornices; fast camera moves need blur (8 moments per frame) but a ball at 20 times speed vanishes with it; keep on-screen numbers fixed during the blur.
- Second cut after the fact-check: when the voice says the floor turns and the swing doesn't, the camera must hold still with the swing (hold= in drive(), film.js), not ride with the floor. A closest-approach distance must be worked out between time steps, or a coarse step gives a false answer (3 mm instead of 0.4).
