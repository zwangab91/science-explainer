# Working notes for "Dark Energy"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Story: a ball that slows, then speeds up in mid-air; 1998 supernovae; box of space (matter thins, dark energy does not); Earth-sized ball = few grains of sand; tug of war; DESI ruler; best fit drops 8%; odds 1 in 37,000, 700, 370 (discovery needs 1 in 1.7 million); two futures side by side; collapse; ball still climbing, "may be letting go".
- Reusable (Python + moderngl, about 1 s a frame per core, whole film about 25 min on 4 cores): gfx.py galaxies drawn by formula, reflective box with grains and glow, Earth, up to 1.7 million beads; film.py light-cone view of galaxies in any expansion history (size, redshift, dimming), survey wedge map; bl/meadow.py dusk meadow plate, bl/sand.py macro sand grains.
- Evidence (checked 2026-12-31): DES 2026 (arXiv:2605.27221) 3.0 sigma, w0 -0.82, wa -0.63; 4.2 sigma of early 2025 is out of date after the DES-Dovekie recheck (3.2). Full DESI results expected 2027: update then.
- Physics traps: the DENSITY fell 8%; the push itself (with pressure) fell more, about a third, and the universe still speeds up. The best fit's earlier rise is "phantom" and may be an artefact of the formula. Constant-push galaxies redden only after about 50 billion years, when they are already tiny.
- Render traps: a camera that follows a ball by a fixed fraction of its angle loses it; use a tilt equal to the ball's angle minus a fixed offset. Random tree canopies can leave a leaf clump floating in the sky (view.py removes loose clumps).
