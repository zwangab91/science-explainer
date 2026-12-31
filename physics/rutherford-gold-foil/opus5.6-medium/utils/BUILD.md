# How to rebuild "Rutherford's Gold Foil"

No video generation model was used. Every picture is drawn by the JavaScript in `src/`: `film.js` and `film2.js` hold the scenes, `kit.js` the
materials, lettering and particle paths (the alpha particles follow exact Coulomb orbits), and `main.js` the camera effects and the play order.
A script opens the page in Chrome without a window, asks for frame 0, 1, 2 and so on, and saves each as a picture. ffmpeg joins them.
The voice is the open Kokoro text-to-speech model reading `src/script.py`. The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256 (fetches node 22 if it is missing)
    bash build.sh             # makes rutherford-gold-foil.mp4 and rutherford-gold-foil.srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also records the narration again and rebuilds the sound. Without it, the recorded sound in `audio/` is used, already compressed as in the published film.
`STEP=sound`, `STEP=render` or `STEP=encode` runs one step only. `JOBS=8` draws with eight browsers instead of four.
`NO_APT=1 bash setup.sh` installs no system packages, and `NO_VOICE=1` leaves out the voice model.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.6 GHz.

| Step | Command inside build.sh | Writes | Time |
|---|---|---|---|
| Voice (REMAKE=1) | `src/tts.py` | `work/vo.wav`, `src/timeline.json` (start of every sentence; the scenes are timed from it) | the whole sound step takes 2 min |
| Music, effects and mix (REMAKE=1) | `src/audio.py` | `work/mix.wav` | |
| Captions | `src/srt.py` | `rutherford-gold-foil.srt` | under 1 s |
| Pictures | `src/render.mjs`, four at a time, each drawing every fourth frame | `work/fr/000000.jpg` to `007250.jpg`, about 3 GB | about 25 to 30 min |
| Join and encode | the last ffmpeg command | `rutherford-gold-foil.mp4` (1920x1080, 30 frames/s, 241.7 s) | 3.5 min |

The film was corrected twice: the labels on the chart of the 1913 measurements were changed, and the stadium scene (frames 6053 to 6540) was drawn again
because its crowd shimmered. The code here is the corrected code, so the build gives the final cut directly.

## Random numbers

- Sound: `audio.py` uses numpy's generator with seed 1. The voice gave the same result each time.
- Pictures: `rng(n)` and `hash()` in `kit.js` are called with fixed numbers (foil atoms, grass blades, darts, electrons, crowd, pitch, grain). Nothing
  changes from run to run or from browser to browser.

## What should match

With the same Chrome, ffmpeg and packages, the voice and sound come out identical, and so do the pictures, as far as tested below.

## Tested

The archive was unpacked into a new, empty folder whose path contains a space, and `bash setup.sh` was run there in full (30 s, every SHA-256 correct), on the
same machine that made the film.

Seven frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR | |
|---|---|---|---|---|
| 330 | 11.000 s | 0.991 | 49.7 dB | |
| 1080 | 36.000 s | 0.983 | 44.4 dB | |
| 2900 | 96.667 s | 0.997 | 53.2 dB | |
| 4230 | 141.000 s | 0.984 | 45.5 dB | |
| 5640 | 188.000 s | 0.997 | 53.2 dB | |
| 6225 | 207.500 s | 0.937 | 38.5 dB | grass close-up |
| 6500 | 216.667 s | 0.931 | 36.0 dB | crowd in the stands |

The last two are lower only because fine grass and thousands of seats are hard to compress. Before compression they match exactly:

- Against the original pictures, before compression: all seven frames are byte for byte the same. So are frames 600, 1500, 3501, 4802 and 7003, which
  `STEP=render` drew after they were removed from a full set.
- `REMAKE=1 STEP=sound`: the whole narration, its timings, the sound mix and the captions are byte for byte the original.
- `STEP=sound` from the FLAC files: the same sound samples as the original.
- `STEP=encode`: the published film is the output of this step, run in that folder on the original 7,251 pictures. Its sound stream is the same as in earlier runs.
  An earlier test showed that two runs on the same pictures give slightly different video streams of equal quality.
- The sound part of the encode command for `REMAKE=1`, run on its own, gives the published sound stream.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing.

## What can differ

- The encoder works with a bit-rate cap and several threads, so the video stream differs slightly from run to run, even from the same pictures.
- On another processor the 3D drawing, the voice model or the encoder may differ in the last digit.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The film was made with Python 3.13.18. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Not yet tested

- All 7,251 frames in one go from this package. Only the frames listed above were drawn again.
- A build on a second machine or another type of processor.
- `REMAKE=1` with `STEP=encode` as one command. Its sound part was run separately (see above).
- `checks/asr.py` from this package. It was run while the film was being made.

## Checking the physics

`venv/bin/python checks/physics.py` calculates the deflections, the odds of a large turn, the stadium scale and the fit to the 1913 data.
`checks/asr.py` writes down what a speech recogniser hears in the narration and lists differences from the script.
