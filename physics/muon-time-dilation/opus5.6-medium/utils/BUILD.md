# How to rebuild "Time Dilation" (the muon film)

No video generation model was used. Every picture is drawn by the JavaScript in `src/`: `film.js` holds the scenes, their timing and
the 3D objects (mountain, Earth, hand), and `kit.js` the lettering, glowing points, lines and clock dials. A script (`render.mjs`) opens the page
in Chrome without a window, asks for frame 0, 1, 2 and so on, and passes each picture to ffmpeg.
The mountain is Mount Washington, built from real ground heights. The voice is the open Kokoro text-to-speech model reading the lines
written in `src/vo.py`. The music and effects are calculated in `src/music.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes time-dilation.mp4 and time-dilation.srt
    bash test.sh film.mp4     # optional: draws eight frames and compares them with a finished film

`REMAKE=1 bash build.sh` also downloads the ground heights, bakes the landscape, records the narration again and rebuilds the sound.
Without it, the finished files in `src/data/` and `audio/` are used. `STEP=land`, `sound`, `render` or `encode` runs one step only.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Ground (REMAKE=1) | `dem.py` | `data/dem2k.bin`, heights of a 24 km square, 2048 by 2048 points | land step together: 16 s |
| Sunset light (REMAKE=1) | `bake.py` | `data/terrain.jpg` (colour with light and shadow), `data/h513.bin` (mesh) | |
| Voice (REMAKE=1) | `vo.py` | `audio/vo.wav`, `cues.json` (start and end of every sentence) | about 1 min |
| Music and mix (REMAKE=1) | `music.py`, then ffmpeg for gain, limiter and AAC | `audio/mix.wav`, `audio/final.m4a` | about 40 s |
| Captions | `srt.py` | `muons.srt` | under 1 s |
| Pictures | `render.mjs seq`, 40 parts of 180 frames, four at a time | `seg/s00.mp4` to `seg/s39.mp4` (2.2 GB) | about 16 min |
| Join and encode | the last ffmpeg command | `../time-dilation.mp4` | 3 min |

All scene times come from `cues.json`, so the pictures follow the voice.

The first finished cut had a few wrong labels on the mountain (the summit is 1,917 m; 1,907 m is the drop between the two laboratories).
Those shots were drawn again. The code here is the corrected one, and it draws the whole final film in one pass.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `hash(n)` in `kit.js` turns a fixed number into a fixed scatter
(rain of muons, dust, stars). `bake.py` uses numpy's generator with seed 1, `music.py` with seed 7. The voice gave the same result each time.

## Tested

In a new folder with another path (with a space in it), after `NO_APT=1 bash setup.sh`, on the same type of machine that made the film.

Eight frames against the published mp4. The film has a fine grain, and the final compression loses part of it, so the full-size figures are
low although the picture is right. At quarter size the grain averages out and the picture itself is compared.

| Film frame | Time | SSIM, full size | PSNR, full size | SSIM, quarter size | PSNR, quarter size |
|---|---|---|---|---|---|
| 75 | 2.50 s | 0.925 | 39.6 dB | 0.991 | 47.9 dB |
| 660 | 22.00 s | 0.917 | 38.6 dB | 0.992 | 48.0 dB |
| 1500 | 50.00 s | 0.901 | 38.8 dB | 0.989 | 47.8 dB |
| 2400 | 80.00 s | 0.900 | 39.1 dB | 0.990 | 48.7 dB |
| 3300 | 110.00 s | 0.926 | 39.6 dB | 0.991 | 48.1 dB |
| 4850 | 161.67 s | 0.931 | 40.7 dB | 0.992 | 49.9 dB |
| 5700 | 190.00 s | 0.908 | 39.2 dB | 0.989 | 47.9 dB |
| 6900 | 230.00 s | 0.887 | 38.3 dB | 0.988 | 48.8 dB |

Closer checks against the original working files:

- The same eight frames, each with the frame before it, were also drawn in the film's original folder with the original Chrome: all 16 pictures are byte for byte the same.
- One frame from the middle of each of the 40 original parts was drawn with this code. All agree with the parts (SSIM 0.976 to 0.989, PSNR 44 to 49 dB,
  the rest being the parts' own light compression). The original parts themselves score only 0.88 to 0.96 against the published film, which shows that the loss is in the final compression.
- Parts 26 (180 frames, from 156.0 s) and 39 (90 frames, from 234.0 s) were drawn again in full. Both files are byte for byte the originals.
- `REMAKE=1`: ground heights, landscape picture, mesh, the whole narration, `cues.json`, the mix and the captions are byte for byte the originals,
  and the compressed sound is identical to the published film's.
- The speech recogniser found no difference from the script except how numbers are written and one name (Frisch).
- `STEP=encode` on the original parts: sound and captions are identical to the published film. The picture is not bit-identical (see below); over two
  15-second samples the average PSNR between the two files is 43.6 and 45.0 dB.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. Every file and command the final cut needs is here or is fetched by `setup.sh`.

## What can differ

- The final compression uses a bit-rate limit and several threads. x264 then gives a slightly different file each run, even on the same machine.
- On another processor the 3D drawing, the voice model or the encoder may differ in the last digit, which nobody would see.
- On plain Ubuntu, ffmpeg's AAC encoder may give slightly different bytes with `REMAKE=1`. Without it, the published film's own sound is used (`audio/final-mix.m4a`).
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Not yet tested

- Drawing all 40 parts in one go from this package (two were drawn in full, and one frame of each of the others).
- `setup.sh` on an empty system, with its apt steps and its own copy of node.

## Checking the physics and the words

`venv/bin/python checks/physics.py` calculates every number in the film: distances, lifetimes, the slowing of the muons in air, and the predicted
share of survivors (70 %, against 72.2 ± 2.1 % measured by Frisch and Smith in 1963).
`cd src && ../venv/bin/python asr.py audio/vo.wav` lets a speech recogniser listen to the narration and lists every difference from the script
(needs `WITH_ASR=1 bash setup.sh` and `REMAKE=1 STEP=sound bash build.sh` first). Differences in how numbers are written are normal.
