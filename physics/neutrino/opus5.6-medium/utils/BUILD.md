# How to rebuild "What If You Were a Neutrino?"

No video generation model was used. Every picture is drawn by the JavaScript in `src/app/`: `film.js` holds the running order and the first
scenes, `a.js`, `b.js` and `c.js` the rest (Sun, Earth, ground, atoms, lead wall, bedroom, detector), `kit.js` shared tools, and `main.js` the camera
effects and lettering. `render.mjs` opens the page in Chrome without a window, asks for one moment of the film after another, and saves each picture.
The voice is the open Kokoro text-to-speech model reading `src/script.py`. Music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes neutrino.mp4 and neutrino.srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also makes the landscape, the particle data, the narration and the sound again. Without it, the included copies are used.
`STEP=data`, `sound`, `render` or `encode` runs one step only. A stopped render continues where it left off.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.6 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| data (REMAKE=1) | `dem.py` (only if `data/dem2k.bin` was deleted), `bake.py`, `phys/mc.py`, `phys/physics.py` | the heights, `app/tex/terrain.jpg` and `h513.bin`, `el.json` and `sun.bin`, `phys/results.txt` | 0.5 min |
| sound (REMAKE=1) | `voice.py`, `audio.py` | `out/vo.wav`, `app/timeline.json` (start and end of every line), `out/mix.wav` | 3 min |
| sound, captions | `srt.py` | `out/film.srt`, copied to `neutrino.srt` | under 1 s |
| render | `app/render.mjs`, four at a time | `fr/000000.jpg` to `fr/007103.jpg`, about 3 GB | about 20 min |
| encode | ffmpeg | `../neutrino.mp4` | about 3 min |

All scene times follow `app/timeline.json`. Two lines of narration (numbers 5 and 20 in `script.py`) were corrected after the first cut. `voice.py`
reads them inside the time slots of the lines they replaced, so the build gives the final cut directly, in one pass.

## Random numbers

All are seeded. The pictures use `rng(n)` and `hash(n)` from `kit.js` with fixed numbers. `audio.py` and `bake.py` use numpy's generator with
seed 1, `phys/mc.py` with seed 4. The voice gave the same result each time.

## Tested

In a new folder with another path (with a space in it), after `NO_APT=1 bash setup.sh`, on the same type of machine that made the film.

Six frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 150 | 5 s | 0.985 | 47.8 dB |
| 1500 | 50 s | 0.989 | 47.7 dB |
| 2700 | 90 s | 0.986 | 46.4 dB |
| 3900 | 130 s | 0.989 | 48.4 dB |
| 5100 | 170 s | 0.965 | 38.6 dB |
| 6600 | 220 s | 0.991 | 46.4 dB |

Frame 5100 is a wall of thousands of small golden bulbs just after a fade-in, which the capped bit rate of the published video softens.

Closer checks against the original working files:

- 294 frames were drawn again: one for every second of the film (0 to 235 s) and three short runs. All are byte for byte the original pictures, frame 5100 included.
- `REMAKE=1`, data: the elevation data, landscape, electron tracks and Sun picture are byte for byte the original.
- `REMAKE=1`, sound: the whole narration, the line timings, the mix and the captions are byte for byte the original.
- encode, given the original frames: the sound stream is identical to the published film (same MD5), both with the included sound and when it is
  compressed again. The picture is the same length (7,104 frames) and visually the same (average PSNR 56 dB over the first minute).

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. Nothing used by the final cut is missing.

## What can differ

- The mp4 will not have the same checksum as the published one. x264 with a bit-rate cap and several threads gives a slightly different file each run.
  The published file may also carry provenance information added on upload.
- On another type of processor the 3D drawing, the voice model or the sound may differ in the last digit, which nobody would see.
- Ubuntu's own ffmpeg may compress the remade sound (`REMAKE=1`) to slightly different bytes. The normal build uses the published sound as it is.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.
- The Earth and wood pictures here are the originals from their packages. The film used copies with the same pixels.

## Not yet tested

- `setup.sh` with its apt steps and the node download, on an empty Ubuntu system.
- All 7,104 frames drawn in one go from this package.

## Checking the physics

`venv/bin/python src/phys/physics.py` calculates the numbers in the film and compares its reaction rates with those measured by the Borexino detector.
`sources-and-accuracy.md` lists the sources and the simplifications.
