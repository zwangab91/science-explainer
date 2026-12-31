# Working notes for "Time Dilation"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31, 3:57, 1080p30, free cloud pipeline.
- Story: muons through your hand, 15 km problem, Frisch-Smith race down Mount Washington, light's "speed budget", the muon's own view (squashed mountain), everyday clocks.
- Trap: the popular "563 vs 412" mixes an average with one run. The 1963 paper's averages are 563 +- 10 (top) and 408 +- 9 (sea level); the famous 27 was read off one 568-count run. Full paper in French: clea-astro.eu Trad_Muons_Frisch-Smith.pdf.
- Trap: speed gives a factor of 10 at the summit, but the average is 8.8 because air slows the muons. physics.py redoes this with energy loss and predicts 70% survival against 72.2 +- 2.1% measured.
- Reusable: real-elevation terrain with baked sunset light (dem.py, bake.py; AWS elevation tiles are reachable), smooth palm-up hand (WebXR generic-hand mesh, scale up before Loop subdivision or it tears), 2D glow and dial kit (kit.js).
- Render time: about 16 min at 1080p30 with 4 workers.
- Trap (fixed 2026-12-31 after the fact-check): Mount Washington's summit is 1,917 m. 1,907 m is the drop between the mountain lab (6,265 ft) and the Cambridge lab (10 ft).
