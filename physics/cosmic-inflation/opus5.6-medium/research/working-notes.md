# Working notes for "Cosmic Inflation"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.


- Made 31 December 2026 (3:54). No paid services were used. `hall-pictures.tar` holds 24 finished Blender pictures.
- Story: a hall of 10,000 cups of tea all at one temperature (same pot). The sky has the same problem. Light had no time to mix it. Thumb-size patches. Going back makes it worse. A tiny patch is even first and then stretched, 90 doublings. Orange size. Ripples as the clue. Evidence, not proof.

## Reusable scenes (Python and OpenGL shaders at about 1 s a frame, plus Blender pictures)

- Crane shot over an endless tea hall: 24 Blender pictures with depth, and shaders move between them. Also a teapot, milk swirling in a cup, an orange with a leaf, the South Pole telescope at night, and a real hand with thumb up.
- Lake and mountains under a real star sky with its own Milky Way glow (no licence problem), and the real Planck sky.
- Stretching sheet with bumps, ring of light's reach and two pins. To-scale map of two spots and how far light got.

## Numbers (Planck 2018 values; CAMB and hand integrals agree)

- Opposite spots are 83 million light-years apart at 372,000 years. Light's reach is 0.84 million. Patches are 2.3 degrees wide, about 9,800 of them. At 1 second: 18 light-years against 2 light-seconds.
- Inflation ending at 10^15 GeV: at least 89 doublings, and the visible universe is then 6.8 cm. The energy is unknown, so say "may have been about the size of an orange".

## Traps

- The cube faces from `hannorein/planck_cmb_cubemaps` are Planck's 2013 release (R1.20) with the strip behind the Milky Way filled in, not 2018. They are also stored mirror-reversed: galactic direction (x,y,z) sits at cube direction (x,-z,-y). With that, the coldest patch falls on the known Cold Spot (l=209, b=-57). Corrected in the second cut; `CMB` and `GAL` in `film.py` hold the matrices.
- A star field belongs to one latitude. `pole_sky()` in `film.py` turns it for the South Pole (the galaxy's center is always 29 degrees up).
- 90 doublings is the least that works, not "typical". Say so on screen.
- The Milky Way pictures that come with three.js have no known licence, so draw your own.
- One Blender picture with a moving camera shows gaps at edges. Use a pure zoom, or key pictures close together near the start.
- Label text over bright sheets needs a dark soft edge (function `sh` in `scenes.py`).
