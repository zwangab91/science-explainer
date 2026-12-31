# How to rebuild "The Casimir Effect"

No video generation model was used. Every picture is drawn by the JavaScript in `src/web/main.js` with three.js: gold plates, waves, the
trembling sea, the torsion balance, tiny machines, the hollow ball, and all lettering. A script opens the page in Chrome without a window, asks
for the picture at frame 0, 1, 2 and so on, and passes each to ffmpeg. The voice is the open Kokoro text-to-speech model reading
`src/tts/script.json`. The music and effects are calculated in `src/tts/music.py`.

## Commands

On Ubuntu 24.04, x86_64, with Node 22 and Python (3.13 was used) installed:

    ./setup.sh             # pinned tools and downloads, each checked by SHA-256
    ./build.sh             # makes casimir-effect.mp4 and casimir-effect.srt
    ./test.sh film.mp4     # optional: draws seven frames and compares them with a finished film

`REMAKE=1 ./build.sh` also records the narration again and rebuilds the sound. Without it, the recorded mix in `audio/` is used.
`STEP=sound`, `STEP=render` or `STEP=encode` runs one step only. The film is 1920 x 1080, 30 frames per second, 8499 frames, 283.3 seconds.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `work/`) | Time |
|---|---|---|---|
| Voice (REMAKE=1) | `narr.py` (voice af_heart, speed 0.93) | `narr.wav`, `cues.json` (start and end of every sentence) | about 1 min |
| Music and mix (REMAKE=1) | `music.py`, then ffmpeg for gain and limiter | `mix.wav`, `final.wav` | about 1 min |
| Captions | `srt.py` | `captions.srt` | under 1 s |
| Pictures | `render.py`, 13 parts, four at a time | `old0..old3.mp4`, `a..g3.mp4` | about 40 min |
| Join and encode | the last ffmpeg command | `../casimir-effect.mp4` | about 6 min |

## Why there are two versions of the drawing code

The film was drawn once in full (`main_first.js` with the sentence times in `cues_old.json`). Then the title was added at the start, which moved
everything 2.8 seconds (84 frames) later, a few scenes were corrected, and only the changed scenes were drawn again (`main.js` with `cues.json`).
Moving waves depend on the clock, so the unchanged scenes must be drawn on their old clock to look the same. `build.sh` does this and gives the final cut directly:

| Frames in the film | Part | Drawn as |
|---|---|---|
| 0 to 574, title and opening | `a`, `b` | `final`, same numbers |
| 575 to 635 and 690 to 856 | `c` | `bright`, same numbers |
| 636 to 689, the plates slam shut | `e` | `final`, same numbers |
| 857 to 4624 | `old` | `first`, frames 773 to 4540 |
| 4625 to 5211, size of the push | `g1`, `g2`, `g3` | `final`, same numbers |
| 5212 to 6164 | `old` | `first`, frames 5128 to 6080 |
| 6165 to 6415, tiny machines | `d` | `final`, same numbers |
| 6416 to 7311 | `old` | `first`, frames 6332 to 7227 |
| 7312 to 7359, second flash | `f` | `final`, same numbers |
| 7360 to 8498 | `old` | `first`, frames 7276 to 8414 |

`final` is `main.js` with `cues.json`. `first` is `main_first.js` with `cues_old.json`. `bright` is `final` with the first, brighter flash: the frames
that show that flash are cut out and replaced by part `e`, but they influence how the video encoder compresses the frames next to them.
Parts are drawn whole, including frames that are later cut out, for the same reason.

`main_first.js` was put back together from a later copy by undoing the recorded changes. Two flash settings had not been written down and were found by
matching the pictures. The tests below confirm the result.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `rnd()` in `main.js` starts from 7 (brush marks on the gold, sea waves, air, electrons) and the film
grain is a fixed formula of position and time. In the sound, `music.py` uses numpy's generator with seed 3. The voice gave the same result each time.

## What should match

With the same browser, ffmpeg and packages, the pictures, voice and sound should come out identical, as tested below on the same type of processor.
On another processor the 3D drawing, the voice model or the encoder may differ in the last digit, which nobody would see. The encoder can also
give slightly different files with another number of cores.

## Tested

In a new, empty folder with another path, after `setup.sh` (with `NO_APT=1`), on 4 cores of an Intel Xeon at 2.1 GHz.

Seven frames against the published mp4 (which is compressed, and the film has fine grain, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 250 | 8.333 s | 0.970 | 44.5 dB |
| 1300 | 43.333 s | 0.975 | 43.0 dB |
| 3300 | 110.000 s | 0.974 | 43.7 dB |
| 4900 | 163.333 s | 0.974 | 45.4 dB |
| 5400 | 180.000 s | 0.975 | 45.7 dB |
| 6300 | 210.000 s | 0.970 | 42.7 dB |
| 8100 | 270.000 s | 0.965 | 40.9 dB |

Closer checks against the original working files:

- All nine short parts (`a` to `f` and `g1` to `g3`, 1797 frames) were drawn again in full. Each file is byte for byte the original.
- The first 40 frames of `old0`, `old1`, `old2` and `old3` are identical to the original after decoding.
- `REMAKE=1`: the whole narration, `cues.json`, the mix, the final sound and the captions are all byte for byte the original.
- `STEP=encode`, given the original parts: a file with the same picture and sound streams as the published film (same MD5 of both:
  picture `54431d5233ccc3a33ff86c50b36b7022`, sound `115a62dd39609378d580325cb1dabe94`).

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums:
  `ffmpeg -i film.mp4 -map 0:v -c copy -f md5 -` (and `0:a`).

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- The four long `old` parts (8415 frames) were checked at their openings and at single frames, not drawn again in full.
- The apt steps of `setup.sh` were not run.

## Checking the physics

`venv/bin/python checks/casimir_check.py` derives the numbers in the film from first principles; its output is in `checks/results.txt`.
It covers the force formula, the push of waves that fit and waves that do not, and the pressure between real gold plates.
