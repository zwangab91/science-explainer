# Working notes for "Feynman Diagrams"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31 (4:10, 1080p30).
- Story: a woman at a red light in a van covered in squiggles ("my name is Gweneth Feynman"); two electrons, only odds; draw it; not a film but shorthand for math, like a subway map; push becomes pull; family 1, 9, 89; each squiggle costs 1/137; electron magnetism 1, 1, 7, 72, 891, 12,672 drawings, which nearly cover a basketball court; strong-force limit; read the van.
- Reusable: diagrams.py generates every QED diagram from the rules and reproduces all published counts (order 5 takes about 5 min); layout.py draws any of them; sheets.py renders up to 13,000 paper sheets with shadows on a walnut desk or a true-size basketball court (under 1 s a frame on CPU); bl/van.py is a photoreal 1970s camper van at a traffic light at dusk, with separate red and green light passes.
- Physics traps: the nine two-photon diagrams (Feynman 1949) include self-energies on outer lines; identical electrons double each count (exits swapped). Theory and measurement agree to about 1 part in a trillion, not better, because two values of alpha disagree. Muon, hadron and weak effects (4.5e-12) are needed for the last digits. "Deep inside a proton" is wrong for the strong-coupling limit: say "the force that holds a proton together".
- Van facts: feynman.com/?p=161 (red-light story; the outfitter changed the line angles to fit the panels).
- Render traps: bloom over white paper washes out ink (bloom 0.03 for paper scenes). ebur128 prints a line every 0.1 s: use -nostats and tail. Never name a script enum.py.
