# Working notes for "The Photoelectric Effect"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- 4:03 long.
- Example metal is sodium (2.36 eV, threshold 525 nm). Red 700 nm = 1.77 eV, blue 450 nm = 2.76 eV. Takeaway picture: a vending machine that takes one coin per drink.
- Traps: color also changes how MANY electrons come out (caption says so); most blue photons free nothing; the effect does not by itself prove photons; "no saving up" fails for intense lasers; a camera chip is the internal effect ("close cousin"); Millikan's own sodium threshold was near 680 nm, so the graph is labelled as calculated, not his data.
- Reusable three.js code: glass tube lab with first-principles electron emission (s_lab.js, phys.js), stormy sea (s_sea.js), photon wave packets (s_pack.js), vending machine and coins (s_vend.js), DNA helix, heater, photon-by-photon photo (s_misc.js).
- Render: about 5 frames/s at 1080p with 4 workers (25 min). Fades must be applied after text overlays, or captions stay on black.
