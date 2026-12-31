# Working notes for "Radioactive Half-Life"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31 (3:55, 1080p24).
- Story: cave charcoal keeps time; one atom has no age (candle beside it burns down); 1 in 8,223 a year; 1,024 atoms halve; coin tosses; 10, 100, 10,000 atoms, luck averages out; tree, Libby's 1949 test, tree rings; back to the cave (1 atom in 70); you count, you don't wait (1 g uranium); last light goes out.
- Reusable: gl.py = glowing glass lamps on a dark mirror floor, up to 10,000 with real light pools and reflections, under 1 s a frame per core (also candle with flame, spinning H/T coins, fire, tree rings, molten-to-blue Earth); film.py decay fields and exact survivor curves; Blender plates: cave wall with charcoal horse, burnt stick, tree with and without leaves, uranium cube by a pencil tip. times.py exports on-screen decay moments so the sound ticks match the picture.
- Whole film rendered in about 25 min on 4 cores; Blender plates 3 to 7 min each.
- Physics traps: use 5,700 years, not 5,730 (1962 value). 1 in 8,223 is the yearly chance, not 1 in 11,400. Real dating error is far larger than the 1/sqrt(N) luck. Dates need correcting for changes in the air. "Half Earth's uranium" is U-238 only. Libby's 1949 values are decays, not raw clicks.
- Render trap: a thick rounded charcoal stick with pellets looks like droppings; use a thin stick, half wood, with cracks and angular chips.
