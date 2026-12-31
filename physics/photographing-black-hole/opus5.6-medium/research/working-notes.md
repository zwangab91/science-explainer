# Working notes for "Photographing a Black Hole"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- 3:58, 1080p24. A different story from "Falling Into a Black Hole".
- Story: true black, then lit gas; light paths make a sharp edge; the ring always faces you; doughnut on the Moon; Earth-size dish; stripes per telescope pair; is the ring invented? (our own test on public data); size matches Einstein.
- Reusable: gas.c (fast curved-light gas renderer, about 1 s per 1080p frame per core), img.py (own imager for the public Event Horizon Telescope data), sdf.cpp (photoreal doughnut on the Moon and radio dishes at dusk, slow: about 40 s a frame per core), film.py globe with telescope sites as M87 sees it.
- Traps: the South Pole Telescope cannot see M87 (seven telescopes, five sites). The bright ring is not purely the "photon ring". Edge is 2.6 times the hole's width. A gas-motion mass estimate was half as heavy. The picture is false color.
- Our reconstruction is honest but modest: 11 April 2017 gives a ring from all three starts; other days were noisy with this simple program; one fake-disc start failed to fit. All disclosed in the sources sheet. Don't call it the official or "real" picture: label it as ours every time it appears (a fact-check caught this; corrected cut 2026-12-31).
- Trap: light wrapped around the hole is probably only 10 to 20% of the ring; most comes straight from nearby gas (arXiv 1907.04329, 1906.00873).
