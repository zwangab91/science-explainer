# How to rebuild "Entanglement and Bell's Theorem"

No video generation model was used. Every picture is drawn by the JavaScript in `src/`: `main.js` holds the scenes and their timing,
`sets.js` the 3D places (Alice's forest, Bob's lunar ground, Earth and Moon to scale, the detectors, Delft at night), `info.js` the lettering, arrows,
lamps and charts, and `eng.js` the drawing engine (light, glow, split screen). `render.mjs` opens the page in Chrome without a window, asks for
frame 0, 1, 2 and so on, and passes each picture to ffmpeg. The voice is the open Kokoro text-to-speech model reading the script written in
`src/narr.py`. The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64, with node 22 installed:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes entanglement-bells-theorem.mp4 and .srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also records the narration again and rebuilds the sound. Without it, the recordings in `audio/` are used.
`STEP=sound`, `STEP=render` or `STEP=encode` runs one step only. A stopped render continues where it left off; to draw everything afresh, empty `src/seg/`.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Voice (REMAKE=1) | `narr.py` | `voice.wav`, `timing.json` (start and end of every line; the pictures and the sound follow it) | about 50 s |
| Music, effects, mix (REMAKE=1) | `audio.py` | `mix.wav` | about 40 s |
| Captions | `srt.py` | `film.srt` | under 1 s |
| Pictures | `render.mjs vid`, 40 parts of 200 frames, four at a time | `seg/00000.mp4` to `seg/07800.mp4` | about 25 min |
| Join and encode | the last ffmpeg command, with the final gain and limiter for the sound | `../entanglement-bells-theorem.mp4` | about 2.5 min |

The film has 7,985 frames, 30 per second, 1920 x 1080.

## The corrected line

After an independent fact-check, one narration line (3:11) and three pieces of on-screen text were corrected. The new line was set
into the finished recording in the exact place of the old one, so no other moment moved. `narr.py` reproduces this, down to the sample.
`src/` is the corrected version, and `build.sh` makes the corrected film directly.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `hash(n)` in `eng.js` turns fixed numbers into stars, trees, question lamps and
measurement results; the results are drawn with the exact quantum probabilities. In the sound, `audio.py` uses numpy's generator with seed 4.

## Browser switches

They matter. `render.mjs` starts Chrome with `--enable-unsafe-swiftshader`, `--font-render-hinting=none`, `--disable-lcd-text` and
`--force-color-profile=srgb`, and without `--use-angle=swiftshader`. With these the pictures match the film exactly. Without the font switch the letters sit
a fraction of a pixel elsewhere.

## Tested

On the machine that made the film, in new folders with a space in their path, after `NO_APT=1 bash setup.sh`.

Six frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 150 | 5.000 s | 0.980 | 45.8 dB |
| 1300 | 43.333 s | 0.980 | 45.2 dB |
| 3000 | 100.000 s | 0.982 | 45.2 dB |
| 4700 | 156.667 s | 0.982 | 46.1 dB |
| 6120 | 204.000 s | 0.982 | 45.9 dB |
| 7420 | 247.333 s | 0.979 | 44.7 dB |

Closer checks against the original working files:

- Parts 00000, 02400, 05800 and 07800 (785 frames) were drawn again in full. Each file is byte for byte the original.
- `REMAKE=1`: the whole narration, `timing.json`, the mix and the captions are byte for byte the original.
- `STEP=encode`, given the 40 original parts: picture and sound streams identical to the published film (same MD5 of both streams).

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. Every file used for the final cut is here or is fetched by `setup.sh`.

## What can differ

- On another type of processor the 3D drawing, the voice model or the encoder may differ in the last digit, which nobody would see.
- The final encode uses a bit-rate cap and several threads. It gave the same result here, but another number of cores can give a slightly different file.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.
- The Earth and Moon pictures used originally carried an added provenance block. The clean originals used here have the same pixels.

## Not yet tested

- The other 36 parts were not drawn again, and no full rebuild was run on a second machine.
- The apt lines of `setup.sh` were not run (the tools were already installed).

## Checking the physics

`venv/bin/python checks/check-numbers.py` goes through all 16 plans, calculates the quantum win rate, searches for anything higher, and checks the Delft and
Zurich figures and the light travel times. `SOURCES.md` lists the papers and the simplifications.
`src/asr.py` is the optional check that listens to the narration. It needs `sherpa-onnx` and the whisper-base.en archive from
https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 unpacked in `models/`; run it as `../venv/bin/python asr.py mix.wav` inside `src/`.
