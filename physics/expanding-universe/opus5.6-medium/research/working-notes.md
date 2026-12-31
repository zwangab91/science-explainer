# Working notes for "The Expanding Universe"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Thread of the story: everything moves away, are we the center? Then redshift; 488 real supernovae; two maps, one 7% larger, where wherever you line them up looks like the center; raisin loaf arithmetic; no edge, no middle; time run backwards onto two different galaxies; why you do not stretch; clusters as mirrors (Planck); the view from someone else's galaxy.
- Fast: moderngl on CPU, 0.15 to 0.5 s a 1080p frame per core. The Blender loaf (94 frames) was the slow part, about 25 min on 4 cores.
- Reusable: hero.py makes realistic spiral galaxies from 9 million stars with dust, any tilt, in 10 s; atlas.py makes 36 small ones; film.py has a periodic galaxy field from the gravity simulation, a stretching 3D grid, the two-map trick, a time-reversed expansion, true-wavelength spectra and a turning Earth; loaf/loaf.py is a photoreal raisin loaf that grows while the raisins do not.
- Traps: distances grow 7.0% in the next billion years (Planck rate), 7.6% with the local rate; "every galaxy recedes" is false for near ones (Andromeda approaches at 110 km/s); our looking central does not by itself prove we are not, the Planck cluster test (72 +/- 60 km/s, 1,405 clusters) is the evidence; do not say the universe is infinite; no galaxies in the first 100 to 200 million years; the amber glow belongs at about 370,000 years; run both rewinds from the same history.
- Supernova data: use Pantheon+ cut by distance, not by redshift, or the graph gets a false flat top.
