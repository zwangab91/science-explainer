# Working notes for "Least Action"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31, 3:52, 1080p24.
- Story: firefly and fish (light bends), lifeguard, ball's score, Feynman's arrows, scraped mirror and CD, one particle at a time, close.
- Fast recipe: Blender plates once (bpond.py, 1 to 3 min each), then numba/skia overlays per frame with eng.py post. Whole film renders in about 20 min on 4 cores; rend.py takes time ranges to redo only changed parts (delete those segments first).
- Reusable: split-level pond with fish, top-down beach with waves, dusk meadow with throwing figures, CD coloured by the real grating equation, log zoom from 1 m to 1e-17 m.
- Physics traps: "least" is really "level" (minimum or saddle, never a maximum; Gray and Taylor 2007). For a ball in uniform gravity it is a true minimum. Say "every path counts", not that nature literally takes them all.
- Fact-check (2026-12-31) found one error, the zoom's scale bar (3:07 to 3:16), since fixed. Lesson: draw a scale bar at the true length of its label, never a fixed length with a rounded label.
- Setup needs: pip bpy, skia-python, OpenEXR, plus apt libegl1 libxi6 libxkbcommon0 libsm6.
