# Working notes for "Superconductivity"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Copper has never been seen to superconduct, so the superconducting atoms are grey niobium. The 2026 record sample was made by squeezing and is ruined if it warms too far.
- Field lines traced near a thin superconducting wall can slip through it, so test each line against the wall. Comparing a PNG with the mp4 by ffmpeg ssim read 0.79 to 0.99; comparing in RGB gave a steady 0.95.
- Story: a niobium ball floating since 1995 in a Belgian gravity sensor; copper ring dies in 1 ms; Leiden 1911; atoms lean in and leave a trail; pairs overlap into one wave; ring must hold a whole number of waves; magnet over a lead bowl.
- Reusable: pt.cpp has a torus and a spherical bowl; sets.py = floating ball, copper ring, coil, Leiden mercury tubes, lead bowl and bar magnet, MRI scanner, atom lattice with glowing electrons; phys.py = boundary-element field around any superconducting shape (checked against a published lead-cup experiment) and an exact ball-over-coils field.
- Speed: about 2 to 5 s a frame per core; atom lattice about 7 to 10 s.
- Physics traps: cold alone is not the reason; perfect lattices do not scatter, jiggles and flaws do; pairs are not little molecules (partners up to thousands of atoms apart, a million pairs between); zero resistance is not "no scattering" (Bardeen); gravimeter status after Dec 2022 not found, so do not say "still floating today"; ceramic and nitrogen demos also rely on trapped field lines; the ambient-pressure record is 151 K (March 2026), not 133 K.
