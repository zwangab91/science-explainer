# Working notes for "Magnets and Phase Transitions"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Accuracy traps: iron is not an Ising magnet (its exponent is about 0.37, not 0.326), so say so. Atoms stay magnetic above the Curie point; only the alignment is lost. A nail does not leap several cm to a magnet; about 1 cm is realistic. Cooling often leaves domains, not one color.
- Reusable: Ising simulations tested against Onsager's exact solution, coin-grid and atom-arrow renderers, Blender nail/magnet/torch scene.
- ffmpeg trap: `-shortest` with a subtitle track cuts the film at the last subtitle.
- Reproducibility traps: cairo's "normal" text weight picks a font's Medium file; Cycles and multi-threaded x264 with a bitrate cap are not bit-repeatable; bpy 5.3.1 needs Python 3.13.
