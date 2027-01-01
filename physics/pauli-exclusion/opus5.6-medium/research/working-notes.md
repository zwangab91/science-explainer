# Working notes for "The Pauli Exclusion Principle"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31 (4:37, 1080p24).
- Story: a gold ring; switch the rule off and it collapses; seats, atoms building up, rule on/off side by side, the wave that flips on a swap, metal pushing back, dead stars.
- Reusable: ring.cpp (photoreal gold ring on stone, about 11 s per 1080p frame per core), atoms.py (relativistic atom solver, matches NIST tables), gfx.py (cloud renderer, text overlay), n-electron "seats" bowl.
- Order to rebuild: mkvo.py, pre.py, audio.py, render.py (`render.py N` redoes one 2 s segment), assemble.py.
- Physics traps: seats/tiers are an analogy, not orbits; electric repulsion is not the exclusion rule; "each row is a new layer" holds only for outermost electrons; the TNT number counts atoms one by one, so it is only a lower limit: say "at least 1.8 tons" (the fact-check caught the first cut saying "nearly two"; corrected 2026-12-31); the 200,000 atmospheres is a free-electron estimate.
- Clean noisy ray-traced frames with Open Image Denoise (pip pyoidn, called by oid.py): 5 samples a pixel then look better than 8 without it. Film grain makes files huge (1.7 GB); shrink with a final 8.5 Mbps encode.
- Trap: a skia surface on a numpy array defaults to unpremultiplied alpha; pass kPremul or overlays get white halos.
