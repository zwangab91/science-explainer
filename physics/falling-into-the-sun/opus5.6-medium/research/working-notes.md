# Working notes for "What If You Fell Into the Sun?"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Story: magic suit, 65-day fall, white Sun, corona, "no surface, a ball of glowing fog", hand vanishes, you and gold float, weightless core, light's zigzag, neutrinos, sunrise.
- Reusable (moderngl on CPU): sunsh.py (Sun near and below the surface, solved from real opacity; granules, sunspot, corona), body.py (astronaut with poses, gloved hand, gold bar, Parker probe), sets.py (Sun cutaway, core plasma, Super-Kamiokande tank, Earth, sunrise).
- Solar model: Model S (fgong.l5bi.d.15c) incl. opacity, on GitHub aws-samples/sample-stellar-jax. phys.py derives every number.
- Physics traps: light's zigzag is disputed (10,000 to 170,000 years; my calculation 31,000), so say "tens of thousands"; the ENERGY takes about 25-30 million years (Stix 2003); it is a relay, not one photon; core power is only about 263 W per cubic metre; the corona does not cook you, sunlight does. A random-walk simulation must take each step's length from the middle of the step, or times come out 2x too long.
- Speed: close-ups of the surface are the slow part (several s a frame per core); the rest is 0.1-0.4 s.
- Shader trap: pow(1.-dot(n,v),k) goes NaN when rounding pushes the dot past 1, which bloom turns into flickering white dots. Clamp the dot to 0..1 (fixed in this film's body.py).
- Corrected cut 2026-12-31 (now 4:13), after the fact-check: thin gas at 616 km/s still pushes with about 700 times air pressure, so the film shows the hit and says drag is "switched off" (back on for the floating scene). Super-K water is no longer pure (gadolinium since 2020).
- To insert lines without re-rendering a film: pad the new narration so later lines move by a whole number of frames, render only the changed frames, copy the untouched segments (asm3.py).
