# Working notes for "Divergence"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Finished 2026-12-31 (3:59, 1080p24). Second cut the same day: the two captions that carry conditions (3:38, 3:47) are larger and white.
- Story: a still pond hides an open drain; an empty wire box and counting finds it; halving search; box shrunk to a dot = divergence; air in a balloon thins out; a spring's spreading water still has zero divergence; shells give the inverse square; charges; a magnet is always zero; gradient, curl and divergence together rebuild any flow (Helmholtz). Last line: "Don't look for the drain. Count what's missing."
- Reusable: eng.py (underwater look: caustics, shafts of light, plants, pebbles from bed.py), field.py (exactly divergence-free swirls plus a drain, specks, wall counts), balloon, bar magnet with closed lines (magnet.py), flow rebuilt from its two maps (helm.py). Pond frame about 4 s per core at 1080p, dark scenes 0.7 s; whole film about 80 minutes on 4 cores.
- Physics traps: arrows spreading apart does not mean divergence (1/r^2 flow has none away from the spring); a warming gas has divergence without a source; divergence is per volume; the rebuild needs a smooth flow that dies away far off; count the lake's water, not the water in the drain pipe; random specks never balance exactly, so pick a box where the running counts stay close and say so.
- Code traps: specks that are respawned must not count as crossings; colored arrows need the water's absorption switched off or amber turns green; ffmpeg ssim of a still against a video needs trim=end_frame=1 or it averages many frames; small grey captions vanish on pebbles (use white, 32 px).
