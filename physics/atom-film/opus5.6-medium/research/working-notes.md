# Working notes for "What If You Were an Atom?"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Pipeline: own C++ CPU renderer, numpy score, Kokoro voice, ffmpeg/libass. Full 1080p render about 17 min on 4 cores.
- Pitfall: g++ -ffast-math turned a product of 5 random numbers into zero; check samplers against exact values (`render W H chk`).
