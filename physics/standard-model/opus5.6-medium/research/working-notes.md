# Working notes for "The Standard Model"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Kokoro voice models are not in the source package. Textures are made by tex.py; the Earth map is from npm three-globe.
- Story: an apple beside a walnut case with 17 empty places. Three marbles build the apple, then forces, Sun, muon ("Who ordered that?"), copies, Higgs. Case full, but gravity and dark matter are missing (a dark drawer opens). Recap 3 + 4 + 1 + 1 ghost + 8 copies.
- Reusable: table.py/.glsl (ray-traced walnut case, brass, glass marbles, apple, lid, drawer), space.py/.glsl (marbles, glass bubbles, brass balance), ball-cluster nuclei, electron clouds, Sun, galaxy.
- Order: vo.py, tex.py, audio.py, all.sh (seg.py N redoes one 4 s piece), concat, encode. About 35 min with 4 workers. Do not start two workers on the same piece: they overwrite one temp file.
- Physics traps: 17 is only the usual count. "Heavier copies" is wrong for neutrinos (which is heaviest is unknown), so say "copies". Theory digits for the electron magnet depend on which fine-structure value is used. Three particles build matter, but gluons and brief quark pairs also sit inside protons.
- Checks that caught real errors: a balance tipping the wrong way, and a carbon nucleus showing 7 protons. Look at motion sheets, not only stills.
- Render trap: negative texture values gave NaN and a blue blotch; clip textures at 0.
- Repeatability trap: Python `hash()` of a string changes with every start, so never use it for random numbers in a film. Here it set each marble's hop when the apple lands.
