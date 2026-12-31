# Working notes for "The Double Slit"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.


"The Double Slit" film: files, fast CPU ray tracer, physics traps

- Made 2026-12-31 (4:16, 1080p24).
- Reusable: core.py = numba ray tracer (glossy floor, wall with two slits, screen, real water surface, glowing wave sheet), about 2-6 s per 1080p frame per core. Previews: `sheet.py out.jpg width cols t1 t2 ...`. Order: tts.py, tdse.py b/u .004 1, water.py, audio.py, render.py, finish.py.
- Full render about 75 min on 4 cores; check horizon, dot placement and motion in low-res first, since a restart is expensive.
- Physics traps: Tonomura and Merli used a biprism, not slits; Bach 2013 (Nebraska) is the true two-slit, one-at-a-time test. Bach's published "2.3 x 10^6 m between electrons" doesn't fit its own 1 Hz and 600 eV, which give about 14,500 km (rederived and corrected in the film 2026-12-31 17:03 UTC; the first cut said 2,300 km). Lesson: when a paper's number fails your own calculation, flag it, don't quietly use it. Dürr/Nonn/Rempe 1998 used atoms in an interferometer. Vienna 2026 sodium clusters used three gratings. A finite-width dark band still collects a few electrons. Map longitudes mirror easily: check east/west.
