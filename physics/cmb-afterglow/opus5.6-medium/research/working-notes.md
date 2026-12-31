# Working notes for "The Big Bang's Afterglow"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Reusable (three.js, in source web/): accurate Holmdel horn antenna in a grass field with any time of day (s_horn.js), standing and flying pigeons (pigeon.py), LCDM age/conformal time/black-body colour (cosmo.js), light-scattering-on-electrons scene (s_micro.js), light-cone ring map (s_shell.js), COBE satellite and real FIRAS data, rigged open hand (npm @webxr-input-profiles/assets).
- Real Planck sky: GitHub hannorein/planck_cmb_cubemaps. Its faces are 1.1485x too wide; crop before use (cube.py) or seams show.
- nbr.py renders the gravity simulation with galaxies, forward or backward, 1080p in about 2 s a frame.
- Traps: afterglow dates from about 372,000 years, not the bang itself; it comes from everywhere, not one point; at 2,970 K it was orange, fading from naked-eye view after about 3-5 million years; Princeton is 25 miles from the antenna (straight line); the TV-static "1%" claim was left out as poorly sourced.
- Fact-check (2026-12-31) found: galaxies missing at 250 million to 1.7 billion years, and "microwaves" on waves under 1 mm. Both corrected 2026-12-31. "Trillions on your hand" was kept on purpose (air blocks part of the glow).
- Sky map orientation: a cube map seen from inside (a sky) and from outside (a ball) needs the same lookup, with x negated in three.js. The glowing sky over the antenna was mirror-reversed at first; corrected 2026-12-31. The map is Planck's 2013 release.
- Lesson: contact sheets hide frame-to-frame flicker. Compare consecutive frames over the whole film before delivery (flick.py in source); this film first shipped with two flickering shots.
- This render ran about 5 frames/s at 1080p with 4 workers.
