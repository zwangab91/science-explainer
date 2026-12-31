# Working notes for "Maxwell's Demon"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Story: a box of air heats on one side and freezes on the other; the demon sorts; a one-way flap fails because it jiggles too; Szilard's one-molecule engine earns one note's worth of work; wiping the note is the same engine run backward, so profit is zero; peeking or buying more trays doesn't help; Japan 2010 and Lyon 2012 experiments.
- Reusable (three.js): sim/demon.py and sets.js demon() = a poseable little demon with glasses, eyes, arms, tail; room() = green study with lamp and books; airBox(), engine() with pistons, pulleys and weight; tray() of marble notes; real.js = stairs under a microscope, laser-trapped bead, hard drive, mosquito. sim/gas.cpp = hard-disc gas with demon door or hinged flap.
- Physics traps: a missed collision near the flap's tip made the flap pump molecules one way, a fake violation of the second law; check the long-run left/right average. "Looking costs nothing" is Bennett's case; Sagawa and Ueda show the bill can shift to measuring, but the total never drops. The limit holds on average, for a note equally likely left or right. The erasure bars are calculated, not the Lyon data.
- Save the exact ffmpeg command in a script when encoding.
