# How to rebuild "The 1919 Eclipse"

No video generation model was used. Every picture is drawn by the JavaScript in `src/web/`, with the 3D library three.js. A script opens the
page in Chrome without a window, asks for frame 0, 1, 2 and so on, saves each picture, and ffmpeg joins them. The voice is the open Kokoro
text-to-speech model reading `src/script.json`. The music and effects are calculated in `src/mix.py`.

| File in `src/web/` | What it holds |
|---|---|
| `sky.js` | the eclipse sky: real stars, light bending, corona, Moon, daylight |
| `s_ecl.js` | the sky scenes: opening, glare, night and eclipse, Hyades, Príncipe, Sobral, recap, ending |
| `land.js` | landscapes, palms, telescopes and hut |
| `s_bend.js` | the thrown ball, the three answers, the curved sheet, the coin, why the shift points outward |
| `s_globe.js` | the Moon's shadow crossing the Earth |
| `s_data.js` | glass plates, microscope, graphs, newspaper, galaxy lens |
| `main.js`, `util.js`, `glsl.js` | timing, dissolves, glow, shared helpers |
| `render.mjs` | opens the page in Chrome and saves the frames |

## Commands

On Ubuntu 24.04, x86_64, with node 22 installed:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes eclipse-1919.mp4 and eclipse-1919.srt
    bash test.sh film.mp4     # optional: draws seven frames and compares them with a finished film

`REMAKE=1 bash build.sh` also recalculates the star and shadow data, records the narration again and rebuilds the sound. Without it, the
included data and the recorded mix in `audio/` are used. `STEP=data`, `STEP=sound`, `STEP=render` or `STEP=encode` runs one step only.
Drawing skips frames that are already in `src/frames/`, so an interrupted build can be started again.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Data (REMAKE=1) | `stars1919.py`, `phys.py`, `stars.py` | `web/stars1919.json`, `sobral.json`, `seven.json`, `path.json`, `field.json` | 6 s |
| Voice, music and mix (REMAKE=1) | `tts.py`, `mix.py`, then ffmpeg `loudnorm` | `out/vo.wav`, `web/timeline.json`, `out/mix.wav`, `out/final.wav` | 2 min 20 s |
| Captions | `srt.py` | `out/ecl.srt` | under 1 s |
| Pictures | `render.mjs`, four at a time | `frames/000000.jpg` to `006167.jpg` (2.6 GB) | about 20 min |
| Encode | the last ffmpeg command | `../eclipse-1919.mp4` | 3 min |

## Why the frames are drawn in twelve stretches

The film was drawn once and then partly redrawn after corrections, so its frames come from three states of the code. `src/segments.txt` lists which
state made which frames, and `render.mjs ver=A`, `B` or `C` selects it:

- **A**, the first render. The ground is one large flat sheet, and the camera has other near and far limits in the ball and light-bending scenes.
- **B**, with a finer ground, which stopped shadows from flickering in the coin and telescope shots.
- **C**, with the corrected sky: seen from Sobral, up on the screen is up in the sky, the bright planets are added, and the Moon and Sun move
  in their true directions.

The differences between A and B are too small to notice. They are kept so that the build gives the published frames exactly.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `rng(n)` in `util.js` is called with fixed numbers (palms, grass, bushes,
stars, rain), and the film grain depends only on the time. In the sound, `mix.py` uses numpy's generator with seed 1.

## Tested

In a new, empty folder whose path has a space, after `setup.sh` with `NO_APT=1`, on the machine that made the film (31 December 2026).

Seven frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 120 | 5.000 s | 0.984 | 46.9 dB |
| 640 | 26.667 s | 0.977 | 45.0 dB |
| 1500 | 62.500 s | 0.975 | 43.4 dB |
| 2700 | 112.500 s | 0.987 | 48.4 dB |
| 3350 | 139.583 s | 0.970 | 43.5 dB |
| 4500 | 187.500 s | 0.999 | 53.6 dB |
| 6050 | 252.083 s | 0.986 | 47.3 dB |

Closer checks against the original working files:

- 211 frames spread over the whole film, drawn in film order: every one is byte for byte the original picture.
- `REMAKE=1`: all star and shadow data, the narration (every line), the sentence times, the mix and the final sound are identical to the originals.
- The captions file is byte for byte the published one.
- `STEP=encode`, given the original 6,168 frames: picture and sound streams identical to the published film (same MD5 of both streams).
- `STEP=render` was run on two short stretches.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing. One setting, the loudness command, had not been written down. It was found again by trying values until the result was
identical to the original sound.

## What can differ

- A frame drawn on its own can differ by a hair from the same frame drawn in film order (seen in the graph at 3:07, SSIM still 0.999).
- On another processor the 3D drawing, the voice model or the encoder may differ in the last digit, which nobody would see.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The film was made with Python 3.13.18. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Not yet tested

- The whole film in one go from this package, and a build on a second machine.
- The `apt` lines of `setup.sh`.

## Checking the physics

`src/phys.py` (run by `STEP=data REMAKE=1`) prints the bending of light, the seven-star fit and the shadow track. With `venv/bin/python`,
`checks/sky_orientation_sobral.py`, `checks/planets_sobral.py` and `checks/moon_path_sobral.py` calculate the sky over Sobral at totality.
`checks/contact-sheet.py FOLDER OUT.jpg 4` puts preview pictures made with `render.mjs list=...` on one sheet.
