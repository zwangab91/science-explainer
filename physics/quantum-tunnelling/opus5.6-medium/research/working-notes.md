# Working notes for "Quantum Tunnelling"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Finished 2026-12-31 (3:50, 1080p30).
- Physics traps: tunnelling alone does NOT make the Sun burn slowly (the weak step, proton to neutron, is the bottleneck); 1 in 10,000 is for fast pairs (6 keV), average pairs are about 1 in 6 million; a wave packet's fast tail can go over the barrier, so check that share before calling it tunnelling.
- Reusable: phys/sim.py (wall, Coulomb "volcano" and alpha-leak Schrodinger solutions), web/s_wave.js (glowing 3D wave sheet + glass wall), s_atom.js (uranium nucleus, volcano), s_sun.js (Sun, core plasma), s_chip.js (phone, flash cell, sea sunrise).
- Speed: three.js + SwiftShader, about 10 frames/s total at 1080p with 4 workers, so a 4 min film renders in about 11 min. A transparent object at zero opacity still writes depth and punches holes: set depthWrite=false.
