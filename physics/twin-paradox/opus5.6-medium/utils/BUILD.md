# How to rebuild "The Twin Paradox"

No video generation model was used. Every picture is drawn by the JavaScript in `src/`: `main.js` holds the scenes and their
timing, `lib.js` the people, candles, clocks and lettering, and `three3d.js` the 3D objects (Earth, rocket, star, cakes, plane).
A script opens the page in Chrome without a window, asks for frame 0, 1, 2 and so on, and passes each picture to ffmpeg.
The voice is the open Kokoro text-to-speech model reading `src/script.txt`. The music and effects are calculated in `src/music.py`.

## Commands

On Ubuntu 24.04, x86_64, with node 22 installed:

    ./setup.sh             # pinned tools and downloads, each checked by SHA-256
    ./build.sh             # makes twin-paradox.mp4 and twin-paradox.srt
    ./test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 ./build.sh` also records the narration again and rebuilds the sound. Without it, the recorded sound in `audio/` is used, already compressed as in the published film.
`STEP=sound`, `STEP=render` or `STEP=encode` runs one step only.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Voice (REMAKE=1) | `tts.py af_heart` | `a/vo.wav`, `cues.json` (start of every sentence) | the whole sound step takes up to 5 min |
| Effect times (REMAKE=1) | `shot.mjs events` | `events.json` | |
| Music and mix (REMAKE=1) | `music.py`, then ffmpeg for gain and limiter | `a/mix.wav`, `a/final.wav` | |
| Captions | `srt.py` | `sub.srt` | under 1 s |
| Pictures | `shot.mjs video`, four at a time | `r/p0..p3.mp4` | about 22 min |
| Join and encode | the last ffmpeg command | `../twin-paradox.mp4` | about 4 min |

## Timing and play order

`src/cues.json` holds the start of every sentence, and the scenes are timed from it. `src/cues_old.json` holds the sentence times of the very
first cut. Some scene times in `main.js` were set by hand against it, and the code converts them. It is data and is not remade by the build.
In `src/script.txt`, `{#name}` before a sentence marks a moment that the pictures use (saved in `cues.json` under `marks`), and `{0.6}` after a
sentence adds a pause in seconds. Lines listed as `SLOW` in `tts.py`, where the reasoning is hardest, are read a little slower.
The scenes were written with the birthday first. `order()` in `main.js` plays the title card (94 frames) before it, and `music.py` and `srt.py`
shift the sound and captions in the same way. The title's first and last frame follow the narration's
timing and are saved in `events.json` under `cut`. `music.py` stops with an error if that cut would fall inside a spoken line.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `rng(n)` in `lib.js` is called with fixed numbers (stars, clouds, grain,
crowd of clocks, muon decays). In the sound, `music.py` uses numpy's generator with seed 4. The voice gave the same result each time.

## What should match

With the same Chrome, ffmpeg and packages, the pictures, voice and sound should come out identical, as tested below on the
same type of processor. On another processor the 3D drawing, the voice model or the encoder may differ in the last digit, which nobody would see.
The finished file may not have the same checksum as the published one, for the reason at the end of this page.

## Tested

In a new, empty folder with another path, after `setup.sh` (with `NO_APT=1`), on the same machine that made the film.

Six frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 47 | 1.567 s | 0.983 | 45.1 dB |
| 3600 | 120.000 s | 0.994 | 49.0 dB |
| 9000 | 300.000 s | 0.993 | 48.3 dB |
| 11600 | 386.667 s | 0.995 | 50.8 dB |
| 16400 | 546.667 s | 0.992 | 47.5 dB |
| 19700 | 656.667 s | 0.994 | 47.6 dB |

- The first 120 frames of part `p2`, drawn as a 160-frame piece, are identical to the original after decoding. (The last 39 differ because the encoder looks ahead, and a short piece ends sooner.)
- `REMAKE=1`: the narration, `cues.json`, `events.json`, the final sound and the captions are all byte for byte the original.
- `STEP=encode`, given the original part files: picture and sound streams identical to the published film (same MD5 of both streams).

This cut has not been rebuilt in full on a second machine. An earlier, shorter cut was: its sound was identical, and so were 7,772 of its 8,117 frames.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Checking the physics

`python checks/check-numbers.py` (use `venv/bin/python`) calculates the ages, the flash times and the effect of a turn that takes time.
`checks/check-frames.py` repeats the ages in frames moving with Ada and works out every number shown on the three maps. `cd src && CHROME=../chrome-linux64/chrome node check-flashes.mjs` reads the
arrival times out of the animation itself.
