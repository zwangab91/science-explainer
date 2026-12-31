# Working notes for "The Uncertainty Principle"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Fast renderer worth reusing: moderngl + EGL on the CPU (apt libegl1 libgl1-mesa-dri). Full 1080p30 film in about 16 min with 4 workers. eng.py has bloom, lines, dots, text, camera; piano.py a 3D keyboard; laser.py a real slit-diffraction scene; extra.py a tennis ball, C70 molecule, hydrogen atom.
- Order: vo.py, phys.py laser atom c70 slitmodel, audio.py, seg.sh, then ffmpeg concat. Kokoro model files are not in source.
- Traps: measurement disturbance is not the reason (Kennard form is about spread of results); "nothing is hidden" holds for standard quantum theory, Bohm keeps hidden positions; a laser spot first shrinks, then spreads; Fresnel FFT needs its far edges masked or widths come out ~15% wrong; Inter font files lack ħ and ≥.
