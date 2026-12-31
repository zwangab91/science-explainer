# How to rebuild "Schrödinger's Cat"

No video generation model was used. Every picture is drawn by the JavaScript in `src/web/`: `shots.js` holds the scenes and their timing,
`set.js` the steel box and the apparatus, `cat.js` the two cats, `other.js` the atom, the cup, the wall with two openings and the sodium clumps, and
`main.js` the camera finish, the see-through blend and the lettering. The cat itself is sculpted, coloured and given 230,000 blades of fur by a
Python program, `src/cat/cat.py`. A script opens the page in a browser without a window, asks for the picture at each moment, and saves it. ffmpeg
joins the pictures. The voice is the open Kokoro text-to-speech model reading `src/script.json`. The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    ./setup.sh             # pinned tools and downloads, each checked by SHA-256
    ./build.sh             # makes schrodingers-cat.mp4 and schrodingers-cat.srt
    ./test.sh film.mp4     # optional: draws six frames and compares them with a finished film (about 2.5 min)

`REMAKE=1 ./build.sh` also models the cat again, records the narration again and rebuilds the sound. Without it, the results supplied here are used.
`STEP=cat` (with REMAKE=1), `STEP=sound`, `STEP=render` or `STEP=encode` runs one step only.
The drawing step can be stopped and started again: it keeps the pictures it has. To draw them afresh, delete `src/frames`.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Cat (REMAKE=1) | `cat.py head`, `sit`, `lie` | `web/a/*.bin` (body and fur) | 7 s |
| Voice (REMAKE=1) | `tts.py` | `out/vo.wav`, `web/timeline.json` (start and end of every line) | about 50 s |
| Music and mix (REMAKE=1) | `audio.py`, then ffmpeg for gain and limiter | `out/mix.wav`, `out/final.wav` | about 25 s |
| Captions | `srt.py` | `out/cat.srt` | under 1 s |
| Pictures | `render.mjs`, four at a time | `frames/000000.jpg` to `004619.jpg` | allow several hours, see below |
| Encode | the two last ffmpeg commands | `out/picture.mp4`, `../schrodingers-cat.mp4` | 4.5 min |

The film's own pictures took about 25 minutes, because that machine's browser had a faster software renderer. With the public browser fetched
here, 32 pictures took between one and just over three minutes, start-up included, depending on the scene. A full run has not been timed.

## Order matters in two places

`render.mjs` draws the film from the beginning, and two things carry over from earlier pictures: one lamp's shadow is drawn only on the first picture
(the closed box), and the radioactive speck keeps the colour it had at the end of the scene that shows the chain of events. When `render.mjs` starts in the
middle of the film, it first draws those pictures again, and then one picture of run-up. If you change it, keep that.

In the original run, 184 pictures (from 103.3 s to 111.0 s) were drawn a second time after a label was moved. The code here is the final one and draws them right the first time.
The published picture was also first joined with another copy of the sound, which had a click in it. The sound was then replaced without touching the picture.

## Random numbers

All are seeded, so nothing changes from run to run. `cat.py` uses numpy's generator with seed 2, `audio.py` with seed 4. In the pictures, `rng(n)` in
`util.js` is called with fixed numbers (dots on the screen, gas, air molecules, whiskers), and the film grain is worked out from the time. The voice gave the same result each time.

## What can differ

On the same type of processor the result was identical, as listed below. On another processor the 3D drawing, the voice model or the
encoder may differ in the last digit, which nobody would see. Another build of ffmpeg can compress the sound slightly differently, which is why the published
film's compressed sound is supplied and used. The published file may carry extra provenance information added on upload, so compare
picture and sound, not file checksums. The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Tested

In a new, empty folder whose path contains a space, after `NO_APT=1 bash setup.sh`, on the type of machine that made the film.

Six frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 240 | 10.000 s | 0.984 | 46.3 dB |
| 1200 | 50.000 s | 0.984 | 45.9 dB |
| 2528 | 105.333 s | 0.988 | 48.2 dB |
| 3024 | 126.000 s | 0.982 | 45.7 dB |
| 3601 | 150.042 s | 0.979 | 44.2 dB |
| 4500 | 187.500 s | 0.981 | 45.4 dB |

- All six are byte for byte the original picture files from which the film was encoded. So are 128 more, drawn with `STEP=render` in four places (frames 400 to 431, 1050 to 1081, 1220 to 1251 and 1800 to 1831).
- `REMAKE=1`: the cat's 21 data files, the narration (all 29 lines), the line timings, the mix, the finished sound and the captions are all identical to the originals.
- `STEP=encode`, given the original 4,620 pictures: picture and sound streams identical to the published film (same MD5 of both streams). Compressing the rebuilt sound afresh, as `REMAKE=1` does, also gave the identical sound stream.

The expected start of each test picture's SHA-256, as printed by `test.sh`: 240 `f77a63f7068f11c4`, 1200 `d79cc5a488b6d048`, 2528 `75628f809410d539`,
3024 `715ba1eef9f960a0`, 3601 `9379b7b670029cdc`, 4500 `449e03d81459c622`.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. The command that sets the loudness had not been written down. It was worked out again from the two sound files, and its result matches the original in every sample.

## Not yet tested

- All 4,620 pictures in one run with the public browser.
- `setup.sh` with its system packages (without `NO_APT=1`), its download of Node, and any run on a second machine.

## Checking the physics

`venv/bin/python checks/verify.py` calculates every number shown or spoken. Its output is in `checks/results.txt`. `sources.md` lists the papers and the simplifications.
