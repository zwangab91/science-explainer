# How to rebuild "E = mc²"

No video generation model was used. Every picture is drawn by code. A web page (`src/web/`) draws the film with three.js and a 2D canvas:
`main.js` holds the timing and the opening and closing scenes, `s_box.js` the box of light, `s_mid.js` and `s_late.js` the later scenes, and `u.js` shared helpers.
A script opens the page in a browser without a window, asks for the picture at 0 s, 1/30 s, 2/30 s and so on, and saves each one.
The tea on the balance and the paper clip are 43 still pictures drawn beforehand in Blender (`src/stills/`), which the page moves, lights and labels.
The voice is the open Kokoro text-to-speech model reading `src/sound/script.json`. The music and effects are calculated in `src/sound/audio.py`.

## Commands

On Ubuntu 24.04, x86_64, with node 22 installed:

    ./setup.sh             # pinned tools and downloads, each checked
    ./build.sh             # makes emc2.mp4 and emc2.srt
    ./test.sh film.mp4     # optional: draws six frames and compares them with a finished film

- `REMAKE=1 ./build.sh` also records the narration again and rebuilds the sound. Without it, the recorded mix in `audio/` is used.
- `STILLS=1 ./build.sh` also draws the 43 Blender pictures again. Without it, the ones in `src/web/pl/` are used.
- `STEP=stills`, `sound`, `render` or `encode` runs one step only.
- For the exact published film use plain `./build.sh`. After `STILLS=1` the pictures differ by a hair (see "What can differ").
- `NO_APT=1`, `NO_VOICE=1` and `NO_BLENDER=1` make `setup.sh` skip those parts. The last two are fine for a plain `./build.sh`.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Command inside build.sh | Writes | Time |
|---|---|---|---|
| Stills (STILLS=1) | `clip.py`, `tea.py` twice | `work/stills/`, then `src/web/pl/` | 45 to 200 s a picture, about 45 min in all |
| Voice (REMAKE=1) | `tts.py` | `src/sound/out/vo.wav`, `timeline.json` (start and end of every line) | whole sound step about 2 min |
| Effect times (REMAKE=1) | `render.mjs ev=...` | `src/sound/events.json` | |
| Music and mix (REMAKE=1) | `audio.py`, then ffmpeg for gain and limiter | `out/mix.wav`, `out/m.wav` | |
| Captions | `srt.py` | `emc2.srt` | under 1 s |
| Pictures | `render.mjs`, four at once | `work/frames/`, 6,496 JPEG files | about 10 min (estimate, from 12 frames a second) |
| Encode | the last ffmpeg command | `emc2.mp4` | 4 to 10 min |

There is no join step. The film is one sequence of frames, all drawn by the code as it is here.

## Random numbers

All are seeded, so nothing changes from run to run. In the page, `rng(n)` is called with fixed numbers (stars, dust, sparks, atoms, the motion of
the tea's molecules). `tea.py` uses `random.seed(4)`, `audio.py` numpy's generator with seed 1. The film grain is ffmpeg's `noise` filter with its default seed.

## Browser switches

The stock browser matches the film only with the switches in `render.mjs`: `--enable-unsafe-swiftshader --ignore-gpu-blocklist
--font-render-hinting=none --disable-lcd-text --force-color-profile=srgb`. Without the last three, lettering shifts by a fraction of a pixel.
With `--use-angle=swiftshader` added, the picture differs slightly too (38.6 dB on a title frame, tested before the last three were added).

## Tested

On 31 December 2026, in a new, empty folder whose path contains a space, after `setup.sh` with `NO_APT=1`, on the same machine that made the film.

Six frames against the published mp4 (which is compressed and has film grain added, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 150 | 5.000 s | 0.993 | 49.6 dB |
| 1290 | 43.000 s | 0.995 | 50.9 dB |
| 2250 | 75.000 s | 0.996 | 53.4 dB |
| 3480 | 116.000 s | 0.988 | 46.4 dB |
| 4710 | 157.000 s | 0.995 | 52.1 dB |
| 6240 | 208.000 s | 0.993 | 50.2 dB |

Closer checks against the original working files:

- Those six frames, the run-up frame before each, and 325 more (every 20th frame of the whole film) are byte for byte the original JPEG files.
- `REMAKE=1`: the whole narration, the line times, the effect times, the mix, the final sound and the captions are all byte for byte the original.
- `STEP=encode`, given the original frames: picture and sound streams identical to the published film (same MD5 of both streams).
- `STEP=render` was run with six frames missing from `work/frames`: it drew just those, identical to the originals.
- Stills: the paper clip, the close view and one of the 41 tilts were drawn again. They look the same as the originals (56.6 to 57.8 dB) but are not identical.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing. The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.

## What can differ

- Blender's pictures are not bit-for-bit repeatable: two runs on the same machine differ by about 55 dB, which nobody would see. That is why the originals are included.
- On another type of processor, the 3D drawing, the voice model or the sound may differ in the last digit.
- The encoded file depends on the number of threads. `build.sh` fixes it to what the 4-core machine used.
- Another version of ffmpeg or x264 gives a slightly different file. The film used Ubuntu's 6.1.1-3ubuntu5.

## Not yet tested

- The apt lines of `setup.sh`, and the whole build on a different machine.
- All 6,496 frames in one go (every 20th was).
- The other 40 tilts of the balance with `STILLS=1`.

## Checking the physics

`venv/bin/python checks/check-numbers.py` works out the numbers in the film: the mass of the tea's heat, the paper clip, burning, the Sun, the 2005 silicon
test, the proton, and the push-back of light in a speeding-up box.
