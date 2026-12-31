# How to rebuild "Asymptotic Freedom"

No video generation model was used. Every picture is drawn by the JavaScript in `src/web/`: `scenes.js` holds the scenes, their timing
and the words on screen, `lib.js` the building blocks (glowing orbs, clouds of points, the cord, the glow and film grain), and `main.js`
blends the scenes. A script opens the page in Chrome without a window, asks for one picture after another, and passes each to ffmpeg.
The voice is the open Kokoro text-to-speech model reading `src/script.py`. The music and effects are calculated in `src/score.py`.
The numbers behind the curves and gauges are calculated in `src/physics.py`.

## Commands

On Ubuntu 24.04, x86_64, with node 22 installed:

    ./setup.sh             # pinned tools and downloads, each checked by SHA-256
    ./build.sh             # makes asymptotic-freedom.mp4 and asymptotic-freedom.srt
    ./test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 ./build.sh` also calculates the numbers, records the narration again and rebuilds the sound. Without it, the recorded mix in
`audio/` is used. `REMAKE=sound` rebuilds the mix around the recorded narration. `STEP=sound`, `STEP=render` or `STEP=encode` runs one step only.
If drawing is interrupted, run it again: finished pieces in `src/r/` are kept. Delete `src/r/` after changing a scene.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Numbers (REMAKE=1) | `physics.py` | `web/phys.json` | the whole sound step takes about 5 min, mostly the music, on one core |
| Voice (REMAKE=1) | `tts.py` | `audio/vo.wav`, `web/cues.json` (start and end of every line) | |
| Music, effects and mix (REMAKE) | `score.py` | `audio/mix.wav` | |
| Loudness (REMAKE) | ffmpeg `loudnorm`, once to measure and once to set | `audio/final.wav` | |
| Musical opening (REMAKE) | `intro.py` | `audio/final2.wav` | |
| Captions | `srt.py` | `out/asymptotic-freedom.srt` | under 1 s |
| Page | `web/bundle.cjs` | `web/index.html`, `web/bundle.js` | under 1 s |
| Pictures | `web/chunk.cjs r 30`, four at a time | `r/opening.mp4`, `r/000.mp4` to `r/043.mp4` | about 16 min |
| Join and encode | the last ffmpeg command | `../asymptotic-freedom.mp4` | about 3 min |

## Time in the film and time in the code

The title opening was added after the rest was finished, in front of it. In the code it runs from -3.2 s to 0, so
**film time = time in the code + 3.2 s** (96 frames). The film has 7,985 frames: the opening (0 to 95), then pieces of 180 frames, the last one 149.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, each scene in `scenes.js` starts with `seed(n)`, and the film grain is
calculated from the time. In the sound, `score.py` and `intro.py` use numpy's generator with seed 3. The voice gave the same result each time.

One trap, now fixed in the code: the glowing body is made once and then reused, and the random numbers of the last scene differ
depending on whether it already existed. In the published film it did. The line `body(42000)` at the end of `scenes.js` makes sure of
that whichever piece is drawn first. It changes no picture of the published film.

## What should match

With the same Chrome, ffmpeg and packages, the numbers, voice, sound and drawn pieces should come out identical, as tested below on the same
type of processor. On another processor the 3D drawing, the voice model or the encoder may differ in the last digit, which nobody would see.
The final encode limits the data rate using several threads, so the finished mp4 can differ very slightly from run to run.

## Tested

31 December 2026: unpacked in a new, empty folder with another path (one with a space in it), `setup.sh` (with `NO_APT=1`), then
`REMAKE=1 ./build.sh` from start to finish, on the same type of machine that made the film.

- Numbers, narration, line timings, mix, final sound and captions: every file byte for byte the original.
- All 45 drawn pieces: byte for byte the original files.
- The finished film: the sound stream is identical to the published one (same MD5). 6,403 of the 7,985 pictures are identical pixel for pixel.
  The other 1,582 differ only through the final encode, as explained above (lowest SSIM of any frame 0.921).
- `./build.sh` without REMAKE gives the same final sound from `audio/final-mix.flac`.

Six frames drawn by `test.sh`, against the published mp4:

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 60 | 2.000 s | 0.962 | 42.1 dB |
| 1000 | 33.333 s | 0.967 | 43.6 dB |
| 2400 | 80.000 s | 0.953 | 37.6 dB |
| 4100 | 136.667 s | 0.968 | 42.4 dB |
| 6100 | 203.333 s | 0.964 | 43.5 dB |
| 7746 | 258.200 s | 0.964 | 42.1 dB |

These are below 1 only because of the compression of the published file, which has to spend its data on film grain. The original pieces
themselves score about the same against it (0.968, 0.961 and 0.969 for frames 60, 2400 and 6100).

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The film was made with Python 3.13.18. The packages are pinned, but Python itself is whatever `python3` is on your machine.
- The test ran on the same type of processor as the original. Other processors have not been tried.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- The `apt` lines of `setup.sh` were not run in the test, because the tools were already there.

## Checking the physics and the voice

`cd src && ../venv/bin/python physics.py` prints each number with the value expected from the literature. `INPUTS.md` lists the sources.
`checks/transcribe.py` runs a speech recogniser over the finished sound and prints what it hears; its first lines say what it needs.
