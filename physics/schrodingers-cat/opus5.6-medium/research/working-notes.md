# Working notes for "Schrödinger's Cat"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Film, captions, sources, source: 3:13, 1080p, 24 fps. Made 2026-12-31.
- Line of the film: the cat setup, superposition, stripes show that "both" is not mere ignorance, gas makes stripes fade (decoherence), air and body heat give the cat away, which outcome you get is still open.
- Reusable: cat.py sculpts a ginger cat (sitting, lying) with 230,000 fur blades for three.js; set.js has a steel chamber with Geiger tube, hammer and flask; main.js `both()` blends two renders of one scene to show a superposition; other.js has a two-opening experiment with computed patterns.
- Render: 1080p took about 25 min with 4 workers; a 480 px, 5 fps preview of the whole film takes 1 min and catches most errors.
- Physics traps: decoherence does not solve the measurement problem (say "half the puzzle"). Don't quote a decoherence time for a cat from the simple rate formula; quote air hits instead (7e17 per nanosecond for a 4 kg cat). Say stripes appear "when both paths play a part", which holds in every interpretation. Vienna 2003 used C70 and three gratings, not two slits. The 2026 Nature sodium clusters (over 7,000 atoms) are the matter-wave case; heavier vibrating crystals exist, so avoid "largest ever".
- Audio trap: ffmpeg's default AAC coder turned a sharp click into a +5 dB spike. Use `-aac_coder fast` and measure the peak in the finished MP4, not the WAV.
