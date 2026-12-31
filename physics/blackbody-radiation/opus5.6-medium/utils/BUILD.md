# How to rebuild "Blackbody Radiation"

No video generation model was used. The tea table, the iron bar and the kiln are 3D scenes built by the Python scripts in `src/plates/`
and rendered in Blender, one picture for each source of light. The JavaScript in `src/web/` adds those pictures together with a
brightness and color for every temperature, so the objects can heat up while the film runs. The same JavaScript draws the wave tiles, the staircases with
marbles, the graphs, the stars and the lettering. A script opens the page in Chrome without a window, asks for frame 0, 1, 2 and so on, and
saves each picture. The voice is the open Kokoro text-to-speech model reading `src/script.json`. Music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64, with node 22 installed:

    ./setup.sh             # pinned tools and downloads, each checked by SHA-256
    ./build.sh             # makes "Blackbody Radiation.mp4" and "Blackbody Radiation.srt"
    ./test.sh film.mp4     # optional, after STEP=data and STEP=plates: draws ten frames and compares them with a finished film

- `REMAKE=1 ./build.sh` also records the narration again and rebuilds the sound. Without it, the recorded mix in `audio/` is used.
- `BLENDER=1 ./setup.sh`, then `PLATES=1 ./build.sh`, also renders the Blender pictures again. This needs Python 3.13. Without it, the original pictures in `plates-packed/` are used.
- `STEP=data`, `plates`, `sound`, `render` or `encode` runs one step only.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| data | `physics.py`, `stars.py`, `firas.py`, `cube.py` | `web/bb.json`, `web/stars.json`, `web/firas.json`, `web/tex/cmb/`, and `out/numbers.txt` with the numbers quoted in the film | 5 s |
| plates | `pack.py unpack` | `web/p/*.bin` | 15 s |
| plates (PLATES=1) | `tea.py`, `iron.py`, `kiln.py`, then `conv.py` | `plates/f/*.exr`, `web/p/*.bin` | about 1 hour |
| sound (REMAKE=1) | `tts.py` | `out/vo.wav`, `web/timeline.json` (start of every line) | the whole sound step takes 2.5 min |
| | `render.mjs ev=1` | `web/events.json` (landing times of the marbles) | |
| | `audio.py`, then ffmpeg for gain and limiter | `out/mix.wav`, `out/m2.wav` | |
| | `srt.py` | `out/film.srt` | |
| render | `render.mjs`, four at a time | `fr/000000.jpg` to `fr/007182.jpg`, 3.2 GB | about 20 minutes (estimated from the first 3 seconds of film) |
| encode | the two ffmpeg commands at the end | `../Blackbody Radiation.mp4` | about 3 min |

One narration line (the temperature of Betelgeuse) was corrected after the film was first finished. `script-first.json` holds the first wording, which sets the timing
of the whole film, and `script.json` the final wording. `tts.py` puts the corrected line in the same place, so `build.sh` gives the final cut directly.

The sky map at 3:27 was also corrected later: it had been shown mirror-reversed. The code here draws it the right way round, as in the published film.

`glitch.py` is the check that looks for single odd frames (run it in `src/` after the render step). It is not needed for the film.

## Random numbers

All are seeded, so nothing changes from run to run: `rng(n)` in `util.js` with fixed numbers (marbles, small details), numpy's generator with seed 1 in `audio.py`,
Python's `random.seed` in `tea.py` (8) and `kiln.py` (3), and Blender's default noise seed. The voice gave the same result each time.

## Tested

In a new, empty folder with another path that contains a space, on the same machine that made the film.

Ten frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Frame | Time | SSIM | PSNR |
|---|---|---|---|
| 240 | 8.000 s | 0.983 | 47.5 dB |
| 750 | 25.000 s | 0.985 | 47.9 dB |
| 1500 | 50.000 s | 0.997 | 54.5 dB |
| 2160 | 72.000 s | 0.992 | 50.6 dB |
| 3000 | 100.000 s | 0.967 | 38.2 dB |
| 4020 | 134.000 s | 0.979 | 46.4 dB |
| 4650 | 155.000 s | 0.978 | 45.6 dB |
| 6100 | 203.333 s | 0.986 | 48.3 dB |
| 6330 | 211.000 s | 0.976 | 42.3 dB |
| 6450 | 215.000 s | 0.970 | 44.1 dB |

The lower figures come from the film grain, which the compression smooths. Closer checks against the original working files:

- 78 frames spread over the whole film (the 18 drawn by `test.sh` and 60 more, one every 4 seconds from two starting points) are byte for byte the original pictures.
- After the sky map was corrected, frames from a fresh unpacking of this package were compared again, 11 of them in that shot: all are byte for byte the pictures of the published film.
- `STEP=data`: all files are byte for byte the original.
- `REMAKE=1`: the whole narration, the timings, the marble landings, the mix, the final sound and the captions are all byte for byte the original.
- `STEP=encode`, given the original frames (tested on the cut before the sky map was corrected; the commands are the same): the sound stream is identical to the published film (same MD5). The picture stream is not, see below (average SSIM between the two files 0.988, lowest frame 0.966).
- `conv.py`, given the original Blender pictures, writes the original `web/p` files byte for byte.
- `build.sh` was run in a second fresh folder for the first 3 seconds of film, every step up to a finished mp4: all 90 frames are byte for byte the original.
- Three of the 22 Blender pictures were rendered again at full quality. One is identical, and the other two differ by at most 0.000004.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing.

## What can differ

- The picture stream of the mp4: x264 with a bit-rate cap and several threads gives a slightly different file on each run.
- On another type of processor the 3D drawing, the voice model or Blender may differ in the last digit, which nobody would see.
- The browser must be started with the switches in `render.mjs`. Without `--font-render-hinting=none` the lettering is drawn slightly differently.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.

## Not yet tested

- The apt steps of `setup.sh`, and a full rebuild on another machine.
- Drawing all 7,183 frames in one go from this package.
- Rendering the other 19 Blender pictures again.
