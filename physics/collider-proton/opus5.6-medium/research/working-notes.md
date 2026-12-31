# Working notes for "What If You Were a Proton in a Collider?"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Kokoro model files are not in the source package.
- Reusable: sc.py (moderngl on CPU, 0.1-0.4 s a frame; full film in ~15 min with 4 workers): exact relativistic ball with "seen" and "measured" modes, LHC beam pipe seen at any speed, glowing volumetric proton, Geneva terrain with the LHC ring, person with hula hoop. ev.py makes real simulated collisions with Pythia (`pip install pythia8mc`).
- Order: vo.py, terr.py, ev.py, audio.py, seg.sh, ffmpeg concat. Previews: sheet.py out.jpg width cols t1 t2 ...
- Traps: the oncoming proton is MEASURED flat (1e8 times) but a moving sphere always LOOKS round (Penrose, Terrell 1959). Slow gluons do not flatten. Beam screen is 5-20 K on ~90% of the ring only; the rest is at room temperature. LHC has been shut since 29 June 2026 (restart 2030), so don't say it is running.
- Corrected cut 2026-12-31 after the independent fact-check: the walls ahead glow like "up to" 50 times the Sun's surface (5-20 K walls give 13-50 times).
- Render traps: if moderngl dies with "Illegal instruction", set `GALLIUM_OVERRIDE_CPU_CAPS=avx`. ffmpeg's AAC encoder can add over-full-scale spikes from a clean WAV: limit the mix to about 0.80 and measure the peak in the finished MP4.
