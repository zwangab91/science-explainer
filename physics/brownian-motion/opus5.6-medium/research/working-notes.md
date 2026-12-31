# Working notes for "Brownian Motion"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Story: dancing specks in a drop; Brown 1827, pollen, glass, granite, Sphinx; dive to the water molecules; giant ball pushed by a crowd; bigger is steadier; Einstein's twice-as-far rule; sharing warmth means molecules can be counted; Perrin's squared paper; Ostwald gives in.
- Reusable: microscope view with random-walk specks (film.py), triangular pollen grain that bursts, 1827 microscope desk (Blender), continuous dive to a molecular wall, real water simulation at a solid wall (sim/water2.py, OpenMM), ball in a liquid of small balls with counted hits (src/wca.cpp), giant lit ball pushed by hundreds of people (web/ball.js), Perrin's paper with ink lines, spoon and glass of water.
- Physics traps: the pollen grain itself does not dance, the specks from inside it do. The side with more hits is not always the side that wins (hits differ in strength), so don't show a count and a motion arrow together. "Hits per second" is only an order of magnitude in a liquid.
- Fixed after the fact-check (same day): Einstein's square-root-of-time rule only holds once the drift is forgotten, after m/(6 pi viscosity R). For a person that is hours, so in 1 s they move about 0.000 000 01 mm (speed sqrt(kT/m)), not 0.000 001 mm.
- History traps: Perrin's count is about 70e22 in 1909 but 64e22 (jumps) in his 1926 Nobel lecture; say which. Ostwald's 1909 words are paraphrased, not quoted. Brown was not the first to see jiggling, but the first to rule out life.
- Render traps: smooth-shaded lathe glass gets dark false shapes inside; mark sharp edges (set_sharp_from_angle) and let the water overlap the glass slightly. A periodic simulation box shows its edges; draw the neighbour copies. Pale labels over busy molecules need a soft dark patch.
