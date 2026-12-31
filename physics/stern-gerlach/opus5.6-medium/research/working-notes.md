# Working notes for "Quantum Spin"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Story: every electron has spin yet nothing turns; 1922 silver beam expected to smear, splits in two; turn the magnet, always two; three magnets in a row wipe the first answer; ball idea fails (171 x light speed); iron wire turns when its spins flip, so the twist is real; fridge magnet and MRI.
- Public Chrome 159.0.8154.112 needs --font-render-hinting=none to match the browser the film was drawn with.
- Reusable: mk.js has a Stern-Gerlach magnet with copper coils, atoms with arrows, glass detector plate; film2.js has a chain of magnets with cos^2(a/2) odds, cigar with smoke, hanging iron wire in a coil, fridge drawing, MRI scanner; phys.py solves the pole field and the lip-shaped 1922 trace.
- Physics traps: in 1922 it was read as Bohr orbits, linked to spin only about 1927. Don't use a compass needle as the model (it would swing round); atoms wobble and keep their tilt. The cigar story is Stern's late recollection, and the smoke showed only the beam's trace in an early run: Gerlach alone first saw the split, 7-8 Feb 1922, with Stern in Rostock (the first cut joined the two). Silver was not "the first clue" to spin (Zeeman doublets, Compton 1921). "Nothing in between" is per chosen direction, for spin 1/2. MRI is proton spin, not electron.
- Render trap: depth of field makes thin glowing beams look like fuzzy wool. main.js draws beams after the blur, tested against the depth texture.
- Stills trap: a still rendered with `only=` needs ends.json, or shot lengths are wrong and cameras sit at the start position.
- About 4 frames/s at 1080p with 4 workers (30 min).
- Glare trap: shiny steel or small balls catching a lamp make 1-4 frame white flashes through bloom. FX.mx in main.js caps highlights per shot (soft knee, before bloom); glitch.py lists every moving dot, so look only at rows with a last column over about 60.
