# How to rebuild "The Twin Paradox"

No video generation model was used. Every picture is drawn by the JavaScript in `src/`: `main.js` holds the scenes and their
timing, `lib.js` the people, candles, clocks and lettering, and `three3d.js` the 3D objects (Earth, rocket, star, cakes, plane, ring).
A script opens the page in Chrome without a window, asks for frame 0, 1, 2 and so on, and passes each picture to ffmpeg.
The voice is the open Kokoro text-to-speech model reading `src/script.txt`. The music and effects are calculated in `src/music.py`.

## Commands

On Ubuntu 24.04, x86_64, with node 22 installed:

    ./setup.sh             # pinned tools and downloads, each checked by SHA-256
    ./build.sh             # makes twin-paradox.mp4 and twin-paradox.srt
    ./test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 ./build.sh` also records the narration again and rebuilds the sound. Without it, the recorded mix in `audio/` is used.
`STEP=sound`, `STEP=render` or `STEP=encode` runs one step only.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Voice (REMAKE=1) | `tts.py af_heart` | `a/vo.wav`, `cues.json` (start of every sentence) | the whole sound step takes 1.5 min |
| Effect times (REMAKE=1) | `shot.mjs new events` | `events.json` | |
| Music and mix (REMAKE=1) | `music.py`, then ffmpeg for gain and limiter | `a/mix.wav`, `a/final.wav` | |
| Captions | `srt.py` | `sub.srt` | under 1 s |
| Pictures | `shot.mjs v2 video`, `shot.mjs new video`, four at a time | `r/p0..p3.mp4`, `r/n0..n3.mp4` | about 13 min |
| Join and encode | the last ffmpeg command | `../twin-paradox.mp4` | about 2 min |

## Why there are two timelines

The film was first finished without the section that answers "why not draw the map around Ada?". That section was then
drawn and set into the finished picture, and the title card was moved to the front. `build.sh` gives this final cut directly:

| Frames in the film (30 per second) | Drawn as |
|---|---|
| 0 to 93, title card | `v2`, frames 521 to 614 |
| 94 to 614, birthday scene | `v2`, frames 0 to 520 |
| 615 to 4361 | `v2`, same numbers |
| 4362 to 5846, the turn and the redrawn maps | `new`, same numbers |
| 5847 to 8116 | `v2`, frames 4674 to 6943 |

`v2` takes its timings from `cues_v2.json`, `new` from `cues.json`. Both use the same `main.js`. `cues_old.json` holds the sentence
times of the very first cut. Some scene times in `main.js` were set by hand against it, and the code converts them. These two older
timing files are data and are not remade by the build.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `rng(n)` in `lib.js` is called with fixed numbers (stars, clouds, grain,
crowd of clocks, muon decays). In the sound, `music.py` uses numpy's generator with seed 4. The voice gave the same result each time.

## What should match

With the same Chrome, ffmpeg and packages, the pictures, voice and sound should come out identical, as tested below on the
same type of processor. On another processor the 3D drawing, the voice model or the encoder may differ in the last digit, which nobody would see.
The finished file will not have the same checksum as the published one, for the reasons at the end of this page.

## Tested

In a new, empty folder with another path, after `setup.sh` (with `NO_APT=1`), on the same machine that made the film.

Six frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 47 | 1.567 s | 0.983 | 45.0 dB |
| 300 | 10.000 s | 0.989 | 46.8 dB |
| 1900 | 63.333 s | 0.995 | 51.7 dB |
| 4700 | 156.667 s | 0.995 | 51.1 dB |
| 5300 | 176.667 s | 0.992 | 47.9 dB |
| 7300 | 243.333 s | 0.995 | 52.5 dB |

Closer checks against the original working files:

- Part `n1` (371 frames, film frames 4733 to 5103) was drawn again in full. The file is byte for byte the original.
- The first 40 frames of parts `p0`, `p1` and `p3` are identical to the original after decoding.
- `REMAKE=1`: the whole narration, `cues.json`, `events.json`, the mix, the final sound and the captions are all byte for byte the original.
- `STEP=encode`, given the original part files: picture and sound streams identical to the published film (same MD5 of both streams).

## Full rebuild on another machine

On 31 December 2026 this package was unpacked on a second machine (Ubuntu 24.04, 4 cores, Intel Xeon at 2.1 GHz) and the whole film was built from it, starting with `setup.sh` and its apt steps. The drawing took about 15 minutes.

- The sound stream is identical to the published film (same MD5).
- 7,772 of the 8,117 frames are identical pixel for pixel.
- The other 345 frames are visually the same (lowest SSIM 0.992). They follow the first gap listed below, which changes how they are compressed.

That run found a mistake in the join step of `build.sh`, which is corrected here.

## Known gaps

What is really missing:

- Part `p2` will differ slightly from the original file. It once held 312 frames of an older version of the turn scene (`v2` frames 4362 to 4673).
  They are cut out of the film, and their code was not kept, so the build repeats one picture there. The frames after them are
  drawn the same but compressed slightly differently.

## What can differ, and notes

- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Checking the physics

`python checks/check-numbers.py` (use `venv/bin/python`) calculates the ages, the flash times and the effect of a turn that takes time.
`checks/check-frames.py` repeats the ages in frames moving with Ada. `cd src && CHROME=../chrome-linux64/chrome node check-flashes.mjs` reads the
arrival times out of the animation itself.
