# How to rebuild "The Higgs Field"

No video generation model was used. Every picture is drawn by the JavaScript in `src/web/`: `main.js` holds the order and timing of the
scenes, the lettering, the chart and the swelling apple; `scenes.js` the 3D fields, bead lines and springs; `waves.js` the exact wave
formulas they follow; `proton.js` the inside of a proton. The apple, table and kitchen scale are four still pictures modelled in Blender
(`src/stills/`), which the JavaScript then moves, resizes and dissolves. A script (`render.mjs`) opens the page in a browser without a window,
asks for frame 0, 1, 2 and so on, and saves each as a JPEG. ffmpeg joins them. The voice is the open Kokoro text-to-speech model reading
`src/sound/script.py`. The music and effects are calculated in `src/sound/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256 or lock file (about 3 GB)
    bash build.sh             # makes higgs-field.mp4 and higgs-field.srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film

- `REMAKE=1 bash build.sh` also records the narration again and rebuilds the sound. Without it, the published sound in `audio/` is used.
- `STILLS=1 bash build.sh` also draws the Blender pictures again. Without it, the originals in `src/web/pl/` are used.
- `STEP=stills`, `sound`, `render` or `encode` runs one step only.
- `setup.sh` accepts `NO_APT=1`, `NO_VOICE=1` and `NO_BLENDER=1` to leave parts out.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes | Time |
|---|---|---|---|
| Stills (STILLS=1) | `apple.py what=cut`, `scale`, `table`, `both`, then `ratio.py` | `work/stills/`, copied to `src/web/pl/` | about 18 min |
| Voice (REMAKE=1) | `tts.py`, then `fix20.py` | `src/sound/out/vo.wav`, `timeline.json` (start and end of every line) | whole sound step 2 min |
| Music and mix (REMAKE=1) | `audio.py`, then ffmpeg for gain and limiter | `src/sound/out/mix.wav`, `final.wav`, `final.m4a` | |
| Captions | `srt.py` | `higgs-field.srt` | under 1 s |
| Pictures | `render.mjs`, four browsers at once | `work/frames/000000.jpg` to `006520.jpg` (1.2 GB) | 10.5 min |
| Join and encode | the last ffmpeg command | `higgs-field.mp4` | 2.5 min |

**The corrected line.** After a fact check, one sentence (about 3:00) was reworded and its label redrawn. `script_first_cut.py` is the text of
the first recording. `fix20.py` speaks the new sentence and puts it in the same slot, so every other time in the film stays the same.
`script.py` has the final wording. `build.sh` gives the final cut directly.

**The split over four browsers.** One browser draws 0 to 36.9 s and then 206 s to the end; three share 36.9 to 206 s, each drawing every third
frame. Keep it that way. Between 36.9 and 45 s a see-through sheet and a floor grid lie at the same depth, and which one is drawn on top
depends on the frame that browser drew before. The published film therefore has a faint flicker in the thin grid lines around the blue sheet there.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `rng(n)` in `u.js` is called with fixed numbers (stars, bubbles, atoms, the apple's
specks). In the sound, `audio.py` uses numpy's generator with seed 1. The voice gave the same result each time. Blender's Cycles uses its fixed default seed.

## Tested

On 31 December 2026, in a new, empty folder whose path contains spaces, after `setup.sh` with `NO_APT=1`, on the same machine that made the film.

Six frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 420 | 14.000 s | 0.996 | 50.9 dB |
| 1050 | 35.000 s | 0.997 | 52.8 dB |
| 2010 | 67.000 s | 0.996 | 51.2 dB |
| 3900 | 130.000 s | 0.993 | 44.3 dB |
| 5480 | 182.667 s | 0.997 | 53.5 dB |
| 6330 | 211.000 s | 0.996 | 53.4 dB |

Closer checks against the original working files:

- `STEP=render`: the whole film was drawn again. 6,519 of the 6,521 frames are byte for byte the original JPEG files. The other two are frames 1107 and
  1108 (36.9 s), the first picture of two of the browsers. They look the same (50.5 and 55.8 dB).
- `REMAKE=1`: the whole narration (not only one line), the line times, the mix, the final sound and the captions are byte for byte the original.
- `STEP=encode`, given the original two frames in place of those two: picture and sound streams identical to the published film (same SHA-256 of both streams).
- `STILLS=1 STEP=stills`: all four Blender pictures and the shadow layer were drawn again (table.png 64.8 dB, both.png 64.5 dB, cut.png 75.2 dB, scale.png 64.3 dB, ratio.jpg 52.3 dB against the originals).

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing. The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.

## What can differ

- Frames 1107 and 1108, as above. Because of them the compressed picture of a rebuilt film is not bit for bit the published one, though nobody would see it
  (about 49 dB on average between the two, which is the level of the compression itself).
- Blender's pictures are not bit-for-bit repeatable. That is why the originals are included.
- On another type of processor the 3D drawing, the voice model or the sound may differ in the last digit.
- The encoded file depends on the number of threads used for the colour conversion and the encoder. `build.sh` fixes both to what the 4-core machine used.
- Another version of ffmpeg or x264 gives a slightly different file. The film used Ubuntu's 6.1.1-3ubuntu5.
- With `test.sh`, frames between 1107 and 1390 can differ in the thin grid lines, for the reason given above.

## Not yet tested

- The apt lines of `setup.sh`, its download of node, and the whole build on a different machine.

## Checking the physics

`cd src/web && node check.mjs` solves the bead line's equation step by step and compares it with the formulas the film draws. It also works out the numbers in
the narration: the apple's 2.18 g of quark mass and 0.06 g of electrons, and the electron and muon mass ratio.
