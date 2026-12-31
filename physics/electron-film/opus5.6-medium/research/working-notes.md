# Working notes for "What If You Were an Electron?"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Pipeline: Python + numba CPU renderer, numpy score, Kokoro voice (af_heart), ffmpeg. Full render about 45 min on 4 cores; `render.py N` redoes one 4 s segment.
- Trap: x264 with -maxrate and several threads gives a different file each run, so compare the film before the last encode.
- Physics traps found: two same-spin atoms' total density has NO gap in the middle (show the twin's density given where you are instead); decorative noise in an orbital misrepresents it; a rough double-slit time step gave a 15% wrong pattern, so check convergence; ground-state hydrogen cannot absorb visible light.
