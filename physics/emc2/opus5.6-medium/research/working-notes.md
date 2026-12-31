# Working notes for "E = mc²"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- Film, captions, source: about 3:36, 1080p30, made 2026-12-31.
- Story: hot sealed tea outweighs cold tea, box of light resists a push (Doppler taps give m = E/c^2), nine red blood cells, paper clip = 2,313 US homes for a year, fire, Sun, 2005 silicon/sulfur test, proton 1% / 99%, tea cools.
- Accuracy traps: for the box of light, adding only local wall forces gives 2E/c^2; the walls' stress must be counted to get E/c^2. At steady speed there is no push-back, only while speeding up. Say mass IS energy at rest, not "matter turns into energy".
- Tilt of the balance is hugely exaggerated and labelled so.
- Fast setup: three.js in the headless shell at /opt/pw-browsers ran about 9 frames/s at 1080p with 3 workers. bpy Cycles plates (tea.py, clip.py) take 45 to 80 s each at 1080p, 20 samples plus denoise: render a short pose sequence, then composite moves and text in the browser.
