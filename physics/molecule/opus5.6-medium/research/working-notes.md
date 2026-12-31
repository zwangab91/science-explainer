# Working notes for "What If You Were a Molecule?"

What the film-maker noted for later films: the story, reusable code, and traps in the physics and the pictures.

- You are one water molecule: cup of tea, zoom in, crowd, evaporate, air, frost on a window. Core idea: shaking (temperature) versus grip (hydrogen bond).
- Motion is real physics: OpenMM on CPU, TIP4P/2005 water, TIP4P/Ice ice, air at 1 atm. Always check a new water model by its dipole (2.305 D) and density; a misplaced charge site made the first run wrong.
- An evaporating molecule turned up on its own in a few tens of ps at 90 °C; record with no thermostat, or random kicks bend its free flight.
- src/molr.cpp is a reusable software renderer for small molecules (soft shadows, depth of field, bloom), about 2 to 4 s per 1080p frame on 4 cores. src/drive.py renders resumable 4 s pieces.
- Multi-threaded OpenMM runs are not repeatable, so keep the recorded motion. x264 with -maxrate is not bit-repeatable with several threads, so compare the pieces before the final encode. Test in a folder with a space in its name.
