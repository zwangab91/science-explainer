# Working notes for "Quantum Computing"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.


"Quantum Computing" film: files, box wall, fridge, wave grid scenes, physics traps

- 4:23, 1080p24, made 2026-12-31.
- Story: 64 locked boxes, 32 tries one by one, 6 checks for a quantum computer. Not "every answer at once": looking gives one random box. Quantum coins flipped twice all land heads, because the two waves to tails cancel. Search as a grid of waves (check, mix, six rounds, worse again at twelve). Factoring as a rhythm. The cold machine, slips, Google 2024 error correction.
- Reusable three.js (web/sets.js, shots.js): brass wall of 64 openable boxes with binary plates, glowing digit tubes, H/T coins, golden dilution refrigerator, padlocks, qubit chip grids, glowing wave sheet with 64 heights. phys.py simulates everything shown.
- Order: tts.py, phys.py, audio.py, rend.sh (4 workers, resumes, about 20 min for 6,310 frames), ffmpeg. pv.sh makes quick stills in seconds. See-through glowing objects write no depth, so depth of field blurs them: switch it off in those shots. (In the rebuild package, build.sh does the work of rend.sh.)
- Physics traps: the search is only a square-root speed-up and is proven best when all you can do is check. Running it too long makes it worse. Google's 2.14 factor was a memory test, not a computation. Machine-size estimates for breaking RSA-2048 fell fast in 2026 (about a million to about 23,000 special qubits), so recheck. Late 2026 rumours of a fast ordinary factoring method were unproven on 31 Dec 2026: don't say no fast method can exist.
