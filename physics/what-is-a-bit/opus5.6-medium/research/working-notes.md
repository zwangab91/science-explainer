# Working notes for "What Is a Bit?"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- "What Is a Bit?", 3:36, 1080p24, Kokoro af_heart.
- Story: "Think of one person"; everyone on Earth as lights; 33 yes-or-no answers halve them (23 lines on the map down to about a thousand people, then 10 questions in a lantern square); 1 answer = 1 bit; "hello" takes 40; forks (fewer than 300 pick one atom); "Is it the Pope?" No is worth nothing, yes 33 bits, so bits measure surprise; switches are containers; guess the next letter; Shannon 1951, about one bit a letter; random letters hold more than a poem; any message; a doubt cut in half.
- Numbers: log2(8.3 billion) = 32.95. Halving lines are the true medians of the Kontur population map (first 73.43 E, second 23.01 N). Letter surprise computed with GPT-2 in plain numpy (41.5 bits for "The cat sat on the moon").
- Reusable: map.cpp + mapdrv.py (any zoom from globe to single people, 40 million lights, about 0.3 s a frame), kd.py (splits people in half and puts them inside real buildings), osm.py (Overture buildings from Amazon without an account), gpt2.py (letter by letter surprise, no torch), fork.cpp (endless forking road), wall.cpp (lamp wall that shows any picture), square with 989 lantern people and three levels of detail (web/).
- Traps: population hexagons show as a honeycomb in close-up unless people are moved into buildings. Drawing a second road in another colour on top of the first leaves white stumps at the frame edge. A folder with a space breaks new URL(import.meta.url).pathname: decode it. A mix peaking at 0.74 can still reach 0 dB between samples, so check true peak. Leave no gap between a cut and the first thing that moves.
- Accuracy: more than 33 questions may be needed if questions split unevenly; the counter starts from 8.3 billion while the map holds 8.03 billion (2023). The spot in Istanbul is not a real address.
- Fact-check fixes: "bit" also means a digit that is 0 or 1, so the ending says "isn't just a one, or a zero". To reword a line without redrawing, give the new sentence the time slot of the old one (SLOT in tts.py).
