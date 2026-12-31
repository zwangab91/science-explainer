# Working notes for "Laser Cooling"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Story: light burns, yet makes the coldest things; cold = slow; ping-pong balls stop a bowling ball; need a headwind; two boats meet waves more or less often (Doppler); laser slightly too red; six beams = optical molasses; heat leaves in bluer light; 240 millionths limit; probe above saw nothing for days, 40 millionths; hills of light; fountain clock.
- Optical clocks have carried over half the weight in steering world time since September 2026 (BIPM), so never call cesium fountains the best clocks.
- Edit trick: vo.py's SLOT delays a shorter new sentence so it ends when the old one did; no picture needs re-rendering.
- Label check worth reusing: src/labelcheck.py scans every on-screen label for overlaps and clipping with the slow layers switched off (about 1 minute for the film). Labels that follow moving things collide when they cross.
- ffmpeg trap when comparing a frame with the mp4: seeking half a frame early repeats the first frame unless `-fps_mode passthrough` is set, so the wrong pair is compared.
- Reusable: sets.py (path-traced burning glass with focused sun spot, steel vacuum chamber with yellow beams, bowling lane with real collisions, coffee cup, atomic fountain with cut-away copper cavity), sea.py (dusk sea with real wave speeds, two boats, crest counter; about 0.3 s a frame), phys.py (Doppler cooling Monte Carlo gives 234 against theory 235 microkelvin; Sisyphus model).
- Physics traps: a still atom also absorbs the too-red light, equally from both sides, so say "pushes cancel", not "ignores it". Slowing from 1,000 m/s needs the laser kept in tune. Contrast between front and back light is strong only while the atom is fast (17 to 1 at 5.8 m/s), so end that scene early. Chu's 240 had wide error bars, and NIST blamed stray magnetic fields.
