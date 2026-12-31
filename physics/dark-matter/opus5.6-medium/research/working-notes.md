# Working notes for "Dark Matter"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.


- Made 31 December 2026 (4:42, 1080p, 24 frames a second). The fact-check found the narration right and one picture to fix (the left circle in the cluster crash, 3:30 to 3:38). In the corrected cut the circle is gone and three captions are added. The voice is unchanged.
- Story: a galaxy that should fly apart (simulated breakup). Speed tells you the pull (Earth 30, escape 42, Neptune 5). Weigh NGC 3198 from real data. Add a halo and it holds. Dark means see-through. Dark stars ruled out (OGLE: 554 flashes expected, 13 seen). Wrong gravity? (cluster crash: gas left behind, mass with the galaxies). A bag of sugar's worth inside the whole Earth. LZ's one 2026 flash. Switch off every star and most of the galaxy is still there.
- Reusable: `galaxy.py` and `splat.cpp` (particle galaxy with arms and dust, about 1 s a frame on a CPU); `gal.cpp` (galaxy with or without halo from a measured curve); `clus.cpp` (head-on cluster crash with real gas shocks and bow shape, 20 to 30 minutes); `film.py` (halo cloud, lensing of background galaxies, solar system, brightening star); `plate.py` (Blender sugar bag and inside of a xenon detector).
- Physics traps: "5 times" at the edge depends on star mass (3.7 to 5.3). The halo edge is not sharp. 554 is only for one-Sun objects. The Bullet Cluster does not kill every modified-gravity idea, so say "still being tested". LZ claims no discovery (2.6 sigma). Start both halves of a with and without comparison with their labels and cloud on, or the clock lies.
- Render traps: bow and gas brightness needs a log scale. A loop that waits with `pgrep -f` on a script name finds itself and never ends.
