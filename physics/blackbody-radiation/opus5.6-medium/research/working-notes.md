# Working notes for "Blackbody Radiation"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Story: by the old physics a cup of tea should outshine the Sun; heat camera; glowing iron; a kiln where all objects vanish into one glow; trapped waves and why the old rule fails; Berlin 1900 data; marbles on staircases (energy steps); star colors and the Big Bang afterglow.
- Reusable: Blender pictures rendered one light at a time and added together in the shader, so temperatures can change live (kiln.py, iron.py, tea.py); a posed Rocketbox person at a tea table with a heat-camera version; standing-wave tiles; marble staircases that reproduce Planck's average energy; Orion with catalogue stars; real COBE and Rubens-Kurlbaum data.
- Render time: about 22 Blender pictures took 75 min (tea 2 to 4 min each, kiln 3 to 6).
- Physics traps: Planck was NOT trying to fix the "ultraviolet catastrophe" (name from Ehrenfest, 1911); he reacted to new infrared data. Tea beats the Sun 1.6 times counting visible light only; with ultraviolet the old rule has no limit. "Material doesn't matter" is exact only in a closed chamber at one temperature. Staircase heat is set far above real red-hot iron, and the notes say so.
- Render traps: a negative scissor width at the end of a wipe flashes the wrong view; bloom on many small bright tiles gives a green haze; Rocketbox "sit_table" clips spread the arms, so use f_sit_chair_breathe_01 and pose the arms.
- Sky map trap: these CMB cube maps come out mirror-reversed when sampled by view direction in three.js. Flip x: textureCube(m, p*vec3(-1,1,1)). Checked against the WMAP map (0.95 mirrored, 0.31 at best otherwise).
