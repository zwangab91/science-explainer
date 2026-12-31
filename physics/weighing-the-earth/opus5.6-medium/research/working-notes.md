# Working notes for "Weighing the Earth"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Story: a scale can't weigh Earth (reads zero); everything pulls; little ball pulled down by Earth, sideways by lead; pull = one sand grain; twisting arm in a closed shed; telescope view; grain vs mug (47 million); 28 million times farther, squared; 6 million billion billion kg; iron core.
- Reusable: shed.py/lmpack.py (Blender shed with baked soft light plus live lamps), man.py (Rocketbox people posed on a stool and re-dressed in wig, cocked hat, violet coat: convincing in lamplight), phys.js (solved torsion balance), telescope view with ruler, sand grain/mug zoom, Schiehallion from real terrain, spring scale, worlds with masses.
- Physics traps: Cavendish's "time of vibration" is HALF a period (checked with his own readings: 423 s gives 3.11 marks vs his 3.1); some web pages get this wrong. He gave density, not mass and not G. Printed 5.48, corrected 5.448, modern 5.513. Mountain pull (Schiehallion) was measured in 1774, so say Newton "thought" it hopeless.
- Render trap: the Chrome used here adds --font-render-hinting=none --disable-lcd-text --force-color-profile=srgb. A public Chrome of the same version puts letters slightly elsewhere unless these are passed. With them, a test frame matches at 52 dB or better.
- About 2 frames a second at 1080p on 4 cores.
