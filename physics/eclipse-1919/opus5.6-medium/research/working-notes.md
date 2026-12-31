# Working notes for "The 1919 Eclipse"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- 4:17, 1080p24, made 2026-12-31.
- Reusable three.js (source web/): sky.js is a total-eclipse sky with 4,100 real stars at 1919 positions, light-bending shift, corona, Moon cover and daylight, from wide landscape to telescope zoom; land.js has a dry landscape, two palm types and the Sobral telescope hut; s_bend.js has the exact curved-space sheet around the Sun; s_globe.js has the Moon's shadow track; s_data.js has glass plates, a microscope view, a re-set newspaper and a galaxy-lens (Einstein ring) shader.
- Fact-check fix (made 2026-12-31): sky.js draws north at the top by default; pass roll:ROLL (118.4 degrees, Sobral at totality) for any shot with a landscape, and planets:1 for the real planets. Also corrected: the Moon comes from the west and slightly SOUTH of the Sun (my = -0.27 mx), and the Sun moves east and slightly NORTH through the Hyades. Check such directions with astropy (rigor/*_sobral.py), not by eye.
- Render: about 6 frames/s at 1080p with 4 workers (17 min for the film).
- Physics and history traps: 1.75 arcsec is at the Sun's edge only; the seven stars moved 0.2 to 1.0 arcsec. "Light only falls" gives half (0.87), curved space alone gives the other half. The blurred Sobral telescope gave 0.93, near the half value; re-measured in 1979 it gave 1.55 +/- 0.34. The 1919 error bars are probable errors. Dyson, not Eddington, ran the Sobral reduction. Mirror heating is only the probable cause of the blur. Eclipse and night plates were not laid directly on each other; at Sobral both were measured against a scale plate.
- Bug trap: a canvas-only shot in this pipeline shows a ghost of the last 3D frame during dissolves unless FX.exp is set to 0.
- Bug trap: a moving camera over one huge ground plane (6 km triangles) makes shadows jump between frames in SwiftShader; use a ground mesh divided finely near the centre (land.js). Check finished frames for single-frame jumps.
