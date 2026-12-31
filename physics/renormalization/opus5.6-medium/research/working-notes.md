# Working notes for "Renormalization"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.


- Made 31 December 2026 (4:13, 1080p, 30 frames a second). No paid video or voice service was used. In a clean folder, 22 sample frames came out identical.
- Story: whirlpools behind a post in a stream, but no molecule is a whirlpool. Two silly fake waters (dots on a grid, free-flying dots) zoom out to the same whirlpools as the water equation. Averaging erases detail, and conserved things survive. Honey and water: only two numbers are left. Stickiness is really measured at three zooms (renormalization). Three magnets 1% apart. Stokes, 1845, before atoms were settled. Where it fails (about 1 nm).
- Reusable: `stream.py` (clear stream over pebbles with refraction, ripples and foam driven by a solved flow, about 2 s a frame per core); `fhp2.cpp` (lattice gas), `srd2.cpp` (multi-particle collisions), `lbm.cpp` (Navier-Stokes past a post); `gfx2.py` (dye streaks, and molecules with depth of field); `md.py` and `md2.py` (water in bulk and in a 1 nm gap, OpenMM); `ising2.cpp` (6561 x 6561 magnets, zoom by majority vote).
- Physics traps: in flat (2D) fluids stickiness keeps creeping up with scale, so measured values beat the textbook estimate. The lattice gas carries whirlpools slower than its dots (factor 0.345), so rescale its clock. The critical Ising sample needs 140 or more cluster sweeps.
- Code traps: a scene that reads recorded snapshots freezes when the recording ends (caught at 1:11 by comparing frames half a second apart). A plain lattice-Boltzmann run blows up near Reynolds 400, so use the regularized collision.
- Corrected cut, 31 December 2026, after the fact-check: the stickiness labels are 0.10, 0.11 and 0.12 (measured 0.096, 0.113 and 0.124). Lesson: when averaging many small simulated boxes, take out each box's overall drift first, or it adds a fake 0.006.
