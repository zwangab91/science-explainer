# Working notes for "Entropy and the Arrow of Time"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- "Entropy and the arrow of time", about 3:33, 1080p24, made 2026-12-31.
- Story: egg film in reverse, two atoms look the same both ways, 4 then 100 atoms in a box, entropy = count of ways, exact rewind works but a one-millionth nudge ruins it, hen, Sun, smooth Big Bang, egg falls forward.
- Reusable: source/egg/sim.cpp (material point method, liquid + rigid shell shards, about 1 min to run) with mesh.py and scene.py (Blender Cycles, about 25 s a frame at 1440x810, 12 samples plus denoising, on 4 idle cores); source/gas/gas.py (exactly reversible integer molecular dynamics).
- Traps: state that the weak force is a rare exception to time symmetry; say why "smooth" is low entropy (gravity clumps); answer "why was there ever an egg?" (low-entropy past, unexplained); entropy is the log of the count.
