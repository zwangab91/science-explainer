# How to rebuild "Quantum Tunnelling"

No video generation model was used. Every picture is drawn by the JavaScript in `src/web/`, using the three.js 3D library. The waves come
from `src/phys/sim.py`, which solves the Schrödinger equation. A script opens the page in Chrome without a window, asks for frame 0, 1, 2
and so on, and saves each one as a JPEG. ffmpeg joins them. The voice is the open Kokoro text-to-speech model reading
`src/script.json`. The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, checked by hash
    bash build.sh             # makes quantum-tunnelling.mp4 and quantum-tunnelling.srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also solves the waves again, records the narration again and rebuilds the sound. Without it, the saved results are used.
`STEP=simulate` (needs `REMAKE=1`), `STEP=sound`, `STEP=render` or `STEP=encode` runs one step only.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Waves (REMAKE=1) | `sim.py` | `web/wall.bin`, `stat.bin`, `alpha.bin`, `proton.bin`, `sim.json` | 10 s |
| Voice (REMAKE=1) | `tts.py` | `a/vo.wav`, `web/timeline.json` (start and end of every line) | the whole sound step takes 2.2 min |
| Music and mix (REMAKE=1) | `audio.py`, then ffmpeg for loudness | `a/mix0.wav`, `a/mix.wav` | |
| Captions | `srt.py` | `sub.srt` | under 1 s |
| Pictures | `render.mjs`, four at a time | `r/000000.jpg` to `r/006893.jpg` | 11.5 min |
| Join and encode | the last ffmpeg commands | `../quantum-tunnelling.mp4` | about 5 min |

## Where each scene is

| File in `src/web/` | Scenes |
|---|---|
| `s_sun.js` | the Sun and title, the hot core, the temperature bars, the gap between two protons |
| `s_wave.js` | ball and hill, the wave and the wall, the hundred detections, three thicknesses, tennis ball and zeros, the recap |
| `s_atom.js` | the proton "volcano", two protons meeting, the uranium nucleus and its leak |
| `s_chip.js` | the phone, the memory cell, the sunrise |
| `main.js`, `lib.js`, `util.js` | timing, glow and colour, shared materials and helpers |

`timeline.json` times the scenes, so changing the narration moves the pictures with it.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `rng(n)` in `util.js` is called with fixed numbers. In the sound,
`audio.py` uses numpy's generator with seed 4. In `sim.py`, the hundred detections use the first seed, counting up from 0, for which exactly ten
of the hundred land beyond the wall. The voice gave the same result each time.

## Two oddities, kept so the film comes out the same

- The Sun returns at 2:29. It keeps the turn it had at the end of the first Sun shot, which differs very slightly between the four drawing
  processes. So draw with four, and do not resume a stopped run part way through. Start again with an empty `src/r`.
- Frames 4836 and 4837 (161.2 s) were drawn by a freshly started browser during a correction. `build.sh` does the same after the main run.

## Tested

In a new, empty folder whose path contains a space, after `setup.sh` (with `NO_APT=1`), on the machine type that made the film.

- `STEP=render`: all 6,894 frames byte for byte the same as the frames the film was made from.
- `STEP=encode` on those frames: picture and sound streams identical to the published film (same MD5 of both streams).
- `REMAKE=1`, steps simulate and sound: the wave files, the narration, `timeline.json`, the final mix and the captions are all byte for byte the original.

Six frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 200 | 6.667 s | 0.984 | 45.9 dB |
| 970 | 32.333 s | 0.986 | 47.7 dB |
| 2160 | 72.000 s | 0.983 | 46.4 dB |
| 3300 | 110.000 s | 0.978 | 44.0 dB |
| 4850 | 161.667 s | 0.995 | 48.8 dB |
| 6250 | 208.333 s | 0.982 | 46.1 dB |

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. Every file and command that made the film is here or is fetched by `setup.sh`.

## What can differ

- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- Frames of the uranium nucleus drawn soon after the browser starts, or drawn on their own, can differ by an invisible amount (47 dB in the one measured). They matched in the full run.
- Frames of the second Sun shot (149 to 161 s) drawn on their own show the Sun turned differently, for the reason given above. That is why `test.sh` leaves them out.
- With `REMAKE=1`, another build of ffmpeg can compress the sound slightly differently.
- Another type of processor can change the last digit in the drawing, the voice model or the encoder.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Not yet tested

- A rebuild on a second machine or another type of processor.
- `setup.sh` without `NO_APT=1`, and its download of node when node 22 is missing.
- The optional narration check, `src/asr.py`, inside this folder.

## Checking the physics

`venv/bin/python checks/check-numbers.py` works out the temperatures, the gap between the protons, the tunnelling odds and the uranium figures.
`venv/bin/python checks/check-lifetime.py` works out how long a proton waits, the number of fusions a second and the zeros for the tennis ball.
