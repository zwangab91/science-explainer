# Working notes for "Quantum Teleportation"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.


- 4:00, 1080p24, Kokoro voice af_heart.
- Story: Tibet to satellite hook; Alice (Earth) and Bob (Mars); can't look, can't copy; entangled pair; "how do you two compare?"; opposite of the opposite is the original; four answers, three need a half turn; Bob sees a coin toss until the call; original erased; real experiments; could it be you (440 million years).
- Reusable (three.js, web/): lab.js (Alice's wooden mountain lab, Bob's Mars lab, glass ball with arrow or violet haze, split-screen views, people who think and phone), sets.js (mountain observatory, satellite, Earth and Mars in space, diamonds, quantum computers), person dissolving into particles.
- Accuracy traps: Micius told apart only 2 of 4 answers and applied the half turn in data afterwards; Delft 2014 did all four with a live message (77% vs 50%, limit 2/3). Berlin 2026 is a preprint, weak laser input, counted only successful runs. Never give the entangled balls a hidden arrow in advance.
- Render trap: the clouds.png of three-globe is a palette image with transparency; read as red channel it gives hard white blotches on Earth. Here it was converted to plain grey (value times alpha).
- Render trap: a single invalid (NaN) pixel becomes a white speckle cluster after depth of field, for one frame. The blur shader in main.js now skips invalid pixels; spk.py finds one-frame specks.
- Audio: a real true-peak limiter in audio.py plus `-aac_coder twoloop` gave -2.5 dBFS peak at -14.4 LUFS; `fast` was worse.
- Full render took about 20 min with 4 workers.
- Repeatability trap: Math.random() was used for the wall grain, so the first cut could not be redrawn exactly. The final cut uses the seeded rng(n) everywhere.
