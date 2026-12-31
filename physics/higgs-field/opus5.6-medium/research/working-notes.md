# Working notes for "The Higgs Field"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- "The Higgs Field", 3:37, 1080p30, made 2026-12-31.
- Story: an apple swells and dissolves as a dial turns down the electron's mass; field settles above zero; bead line on springs = mass is a quiver at rest; not molasses (coasts forever, same push gives less speed); 2012 ringing; measured line of coupling against mass; 200 g apple has only about 2 g of quark and electron mass (the film first called this "from the Higgs field", which the fact-check flagged: the full Higgs share is about 9%, some 18 g; narration, label and captions corrected 2026-12-31); electron mass sets atom size.
- Reusable: photoreal apple and kitchen scale (Blender, apple.py); 2D trick to resize a photoreal object on a table (apple cut-out and shadow layer scaled about the contact point); waves.js (exact free, resting, coasting and pushed wave packets, checked against a direct solver); bead/spring rows and rippling field sheets (scenes.js); Mexican-hat with rolling ball.
- Physics traps: halving the whole Higgs field also changes quark masses and nuclei, so the dial acts on electrons only. Electron-Higgs link is unmeasured (CMS limit still allows about 245 times the prediction). Muon link: ATLAS Dec 2026 4.3 sigma, "evidence", not discovery. 1% counts quark masses only; about 9% with all quark-mass effects. Resting ripples spread: use stiff springs and wide bumps or they stop looking "at rest".
- Render: 6,520 frames took about 15-20 min with 3-4 workers. Blender plates took 2 to 8 min each at 2 threads.
- three.js traps met here: two see-through layers at equal depth need renderOrder, or they flicker; sizes written into onBeforeCompile shaders need customProgramCacheKey, or objects of other sizes silently reuse the first one's shader.
