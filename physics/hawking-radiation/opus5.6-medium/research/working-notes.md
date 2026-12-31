# Working notes for "Hawking Radiation"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- 4:37, 1080p, 24 fps.
- Line of the film: space falls into the hole like a lake into a drain; a ripple of the restless vacuum torn at the edge leaves one half outside (energy out) and one inside (negative energy, so the hole shrinks). Then why big holes are cold, how small ones end in a flash, and that nobody has seen it from a real hole.
- Physics traps: the pair-splitting picture is Hawking's own "heuristic only and should not be taken too literally" (1975), so don't show two little balls popping up at the edge. The light is far bigger than a "point at the edge": typical wave is about 7 hole widths. A Sun-mass hole is 6e-8 K, colder than the sky's 2.7 K, so today it grows. Sun-mass life is 1e67 years (photons and gravitons only). Last second: about 1.3 million kg, about 29 million megatons. Rubidium-gas analogue (Steinhauer 2019) is evidence for the maths, not a black hole. Burst searches (HAWC, LHAASO) found none.
- Reusable: phys.py computes greybody factors for a non-spinning hole (agrees with Page 1976 to 0.1%) and shows the stretched vacuum gives the thermal spectrum; lake.cpp renders night water with a drain, waves following the real light-ray equation; film.py scenes.
- Render: about 45 min at 1080p on 4 cores (seg.py, 2 s pieces, resumes).
