# Working notes for "The First Three Minutes"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31 (4:13, 1080p30).
- Thread of the story: glass of water -> "too hot, things break; cooler, things stick" -> neutron race against the clock -> count 4 of 16 = a quarter helium -> back to the glass (now part drunk).
- Reusable: core.py on top of the uncertainty film's eng.py adds lit 3D balls with depth of field, glowing fog and image plates (moderngl on CPU, about 0.5 s a 1080p frame per core). glass/glass.py is a photoreal glass of water by a dusk window (Blender bpy, 4 to 5 min a 1440p plate); one wide plate plus one long-lens plate from the same camera gives a seamless zoom.
- phys/bbn.py: own Big Bang nucleosynthesis calculation (rates from pip pynucastro): helium 24.5%, D/H 2.57e-5.
- Traps: at 1 second there is about 1 neutron per 3 protons, not 1 per 6; 1 per 7 comes only at about 3:20. Helium forms from 3:43 to 4:39, so "three minutes" is a round number. The "one extra in a billion" is about 4 extra quarks per billion pairs. At 1 second today's visible universe had a 9 light-year radius. Matter was thinner than air by then, but light was not.
