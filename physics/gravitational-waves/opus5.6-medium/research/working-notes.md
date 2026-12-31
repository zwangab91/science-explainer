# Working notes for "Gravitational Waves"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Kokoro says "LIGO" wrong; tts.py fixes it with phonemes.
- Pictures: custom numba renderer (lensed black holes, space fabric, bead ring, light-point person) plus Blender (Cycles on CPU) for LIGO stills. 4 cores, no GPU: lensed shots take about 6 s per frame per core, the rest 0.5 to 2.5 s.
- House look: amber = stretch, cyan = squeeze, dark starfield, Inter Display labels.
- phys.py derives orbits and ripples (quadrupole formula, inspiral, ringdown, fly-by); check.py and shadow.py compare with published values.
- Pitfalls found: one shaken star cannot radiate as commonly drawn (use two passing stars); hand-drawn orbits easily exceed light speed; it was night over the US at the detection time.
- Real signal: GW150914 Figure 1 data from GitHub gwastro/gw150914_investigation.
- Encoding: x264 with -maxrate and several threads gives different bytes each run; raw RGB piped to ffmpeg becomes BT.601 colour, so convert explicitly to BT.709 in new films.
