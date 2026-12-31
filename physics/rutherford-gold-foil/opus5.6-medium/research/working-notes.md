# Working notes for "Rutherford's Gold Foil"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Made 2026-12-31, 4:02, Kokoro voice af_heart.
- Accuracy traps: "1 in 8,000" (1909) was measured with a platinum plate, not gold foil. Thin gold is about 1 in 20,000 (Rutherford 1911). Gold atom/nucleus width ratio is about 20,000, not 100,000 (that fits hydrogen). The 1911 paper left the charge's sign open; "nucleus" came in 1912. The 15-inch shell remark is from a 1936 lecture.
- Fact-check fix (2026-12-31): the 1913 table values are corrected relative numbers, not raw counts. The chart now says "relative number of flashes" and "measured, gold foil"; film replaced in place.
- Reusable (source.tar.gz): kit.js has exact Coulomb paths (kepler) and paths through a charged ball (ballPath); film2.js has a brass lab, bowling ball vs ping-pong collisions, darts, a stadium with macro grass; main.js has depth of field, bloom and grading.
- Trap: unseeded Math.random() in a texture gave each parallel browser its own pattern, so the stadium crowd (3:22 to 3:38) shimmered. Fixed 2026-12-31 with fixed seeds; the film is now repeatable. Seed every random number; when checking a film, compare consecutive frames made by different workers.
- Speed: chromium headless shell with SwiftShader, 4 workers, about 4 to 5 frames/s at 1080p. A 640 px, 4 fps preview of the whole film takes 45 s.
