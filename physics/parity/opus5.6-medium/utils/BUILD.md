# How to rebuild "Parity Violation: The Day the Mirror Broke"

No video generation model was used. Every picture is drawn by the JavaScript in `src/`: `film.js` holds the nine scenes and their
timing, `kit.js` the nucleus, the mirror, the glowing lines and the electrons. `render.mjs` opens the page in Chrome without a window,
asks for frame 0, 1, 2 and so on, and passes each picture to ffmpeg. The voice is the open Kokoro text-to-speech model reading the
text in `src/vo.py`. The music and effects are calculated in `src/score.py`.

## Commands

On Ubuntu 24.04, x86_64, with node 22 installed:

    ./setup.sh             # pinned tools and downloads, each checked
    ./build.sh             # makes parity-violation.mp4 and parity-violation.srt
    ./test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 ./build.sh` also recalculates the electron speeds, records the narration again and rebuilds the sound. Without it, the
recorded mix in `audio/` is used. `STEP=sound`, `STEP=render` or `STEP=encode` runs one step only. `JOBS` sets how many pieces are drawn at once (4).

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Physics (REMAKE=1) | `physics.py` | `beta.json`: 256 electron speeds from the cobalt-60 decay spectrum | seconds |
| Voice (REMAKE=1) | `vo.py` | `audio/vo.wav`, `cues.json` (start and end of every sentence) | about 1 min |
| Music and mix (REMAKE=1) | `score.py`, then ffmpeg loudnorm | `audio/mix.wav`, `audio/final.wav` | about 1 min |
| Captions | `captions.py` | `captions.srt` | under 1 s |
| Pictures | `render.mjs seq`, 28 pieces of 270 frames, four at a time | `seg/s00.mp4` to `seg/s27.mp4` | about 25 min |
| Join and encode | the last ffmpeg command | `../parity-violation.mp4` | about 3 min |

The scenes take their timing from `cues.json`, so a changed narration moves the pictures with it.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `hash(n)` in `kit.js` turns a fixed number into a fixed "random" value
(electron times, directions and speeds, dust, glass shards, arrow directions). In the sound, `score.py` uses numpy's generator with seed 3.

## What should match

With the same Chrome, ffmpeg and packages, pictures, voice and sound came out identical on the type of processor that made the film, apart
from the frames at the end of this page. On another processor the 3D drawing, the voice model or the encoder may differ in the last digit.

## Tested

In a new, empty folder with another path (with spaces in it), after `NO_APT=1 ./setup.sh`, on the type of machine that made the film.

Seven frames against the finished mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 90 | 3.000 s | 0.977 | 43.7 dB |
| 1020 | 34.000 s | 0.976 | 43.9 dB |
| 2300 | 76.667 s | 0.980 | 46.2 dB |
| 2650 | 88.333 s | 0.978 | 44.3 dB |
| 4400 | 146.667 s | 0.976 | 43.1 dB |
| 5205 | 173.500 s | 0.980 | 44.0 dB |
| 6960 | 232.000 s | 0.977 | 43.1 dB |

Closer checks against the original working files:

- Pieces `s02` (270 frames) and `s27` (the last 116 frames) were drawn again: byte for byte the original.
- Piece `s14` was drawn again: 231 of 270 frames identical, 39 slightly different (see the end of this page).
- `REMAKE=1`: `beta.json`, the whole narration (so every line), `cues.json`, the mix, the final sound and the captions are byte for byte the original.
- `STEP=encode`, given the original pieces: picture and sound streams identical to the finished film (same MD5).

The whole film was not drawn again from start to finish, and the apt steps of `setup.sh` were not run.

## Known gaps

What is really missing:

- After the first full render, a drawing fault was fixed (the mirror flashed white when seen exactly edge-on) and some titles were
  changed. Only the affected pieces were drawn again for the film: 0 to 6, 10 to 12, 18, 19 and 23 to 25. The other pieces come from the code just before
  the fix. This package holds the final code, so frames in those pieces that show the mirror (parts of 13, 14, 20 and 21) can differ very slightly.
  Measured on piece 14: 39 frames, lowest SSIM 0.9955 between the two renders.

## What can differ, and notes

- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Checking the physics

`docs/physics-and-sources.md` gives the derivation, sources and simplifications. `cd src && ../venv/bin/python physics.py` prints the mean electron
energy, the 62/38 split and the field needed at the nucleus. `node checks/check-emission-law.mjs` draws 400,000 electrons with the film's own
sampler and compares them with the theory.
