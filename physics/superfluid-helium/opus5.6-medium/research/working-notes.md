# Working notes for "Superfluid Helium"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.


- Finished 31 December 2026 (4:03, 1080p, 24 frames a second). Raw frames rebuild bit for bit on the same machine.
- Story: a cup drips dry by itself. Helium stops bubbling at 2.17 K. It pours through ceramic. 1937: Kapitza, Allen and Misener. The film 100 atoms thick. Comparison with water (24,000 years). Siphon and pool. Friction as jiggling. One wave, with whirlpools when too fast. The Large Hadron Collider.
- Reusable: `he.cpp` and `geo.py` (ray tracer for round glass vessels with liquid, drops, bubbles, balloon and tunnel, about 5 s a 1440x810 frame per core, half of it denoising); `md.cpp` (2D liquid whose flow turns into heat); `gpe.py` and `s_wave` in `film.py` (superfluid flow past bumps, with wave crests and vortices); `s_film` (90,000 atoms on a glass wall). The render takes about 2 hours on 4 cores.
- Physics traps: film speed (25 cm/s) is the measured flow, 7.5e-5 cm3/s per cm of rim, divided by 30 nm. The film is invisible and helium nearly so, so say it on screen. Kapitza's 1,500 is against ordinary liquid helium at normal pressure, not just above 2.17 K. The film's top speed comes from whirlpools, not Landau's 58 m/s. "One wave" is not 100% condensate (about 10%).
- Second cut after the fact-check: the Large Hadron Collider has been warm since September 2026 (back mid-2030), so say "whenever it runs". A ripple has no minimum energy; it costs more than a gentle flow gives up. The 2.5 hour drain is for about 1.5 K.
- Code traps: the split-step wave solver goes unstable (fake vortices) unless k_max^2*dt/2 < pi. `pow()` of a tiny negative number gives glowing NaN beads.
