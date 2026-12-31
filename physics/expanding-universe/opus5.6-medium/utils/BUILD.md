# How to rebuild "The Expanding Universe"

No image or video generation model was used. Every picture is drawn by the code in `src/`. `film.py` holds the scenes and their timing,
`eng.py` and `core.py` the drawing (OpenGL on the processor, no graphics card). The raisin loaf is a Blender scene. The galaxy positions
come from a gravity simulation. The voice is the open Kokoro text-to-speech model reading `src/lines.py`. Music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64, with Python 3.13:

    ./setup.sh             # pinned tools; checks the included files by SHA-256
    ./build.sh             # makes expanding-universe.mp4 and expanding-universe.srt
    ./test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 ./build.sh` first makes again everything that is included to save time (list in `INPUTS.md`).
`STEP=voice`, `sound`, `sim`, `galaxies`, `loaf`, `render`, `captions` or `encode` runs one step only.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz, 16 GB memory.

| Step | Writes (in `src/`) | Time |
|---|---|---|
| voice (REMAKE) | `audio/vo.flac`, `cues.json` (start of every sentence) | 2 min |
| sound (REMAKE) | `audio/mix.flac` | 30 s |
| sim (REMAKE) | `sim/nb_x.npy`, `sim/nb_d.npy` (1.3 GB), then `cache/world.npz`, `cache/map.npy` | 3 min |
| galaxies (REMAKE) | `gal/h_*.npy`, `gal/atlas.npy` | 2 min |
| loaf (REMAKE) | `loaf/r/001..094.jpg`, `loaf/lo.jpg`, `hi.jpg`, `c0.jpg`, `c1.jpg` | 25 to 45 min |
| render | `seg/000..031.mp4`, 240 frames each (7,673 frames in all, 30 per second) | about 15 min |
| captions | `../expanding-universe.srt` | under 1 s |
| encode | `../expanding-universe.mp4`: joins the parts, sets the sound to -14.5 LUFS | about 5 min |

## Random numbers

All seeds are fixed in the code: simulation 7, galaxy choice 4 and 5, galaxy pictures 21, 44, 68, 90, 100 and 1000 upward, backdrop 12,
sound 8, small details in `film.py` 3, 6, 11 and 14. Blender's own noise seed is its default, 0.

## What should match

With the same packages and the same type of processor everything comes out identical. On another processor, or with another version of Mesa,
Blender, ONNX Runtime or ffmpeg, the last digits can differ, which nobody would see. The published file may carry extra provenance information added on
upload, so compare pictures and sound, not file checksums.

## Checks

From `src/`: `python still.py out.jpg 10 20 30` (contact sheet at those seconds), `python flick.py seg/*.mp4` (looks for frame jumps),
`python ../checks/nums.py` (the expansion numbers), `python ../checks/asr.py audio/vo.wav` (writes down what the voice says; needs the Whisper model, see `INPUTS.md`).

## Tested

In a new, empty folder with another path, after `NO_APT=1 ./setup.sh`, on the machine that made the film.

Six frames against the finished mp4 (which is compressed, so 1.0 is not expected; the small galaxies and film grain lose the most):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 600 | 20.000 s | 0.971 | 40.1 dB |
| 1300 | 43.333 s | 0.980 | 45.3 dB |
| 2400 | 80.000 s | 0.980 | 45.2 dB |
| 3080 | 102.667 s | 0.979 | 45.1 dB |
| 4500 | 150.000 s | 0.971 | 41.8 dB |
| 6900 | 230.000 s | 0.971 | 39.4 dB |

Closer checks against the original working files, all identical to the last bit:

- parts 012 (240 frames, raisin loaf) and 031 (233 frames, the ending), drawn again in full: same MD5
- the narration line "It is moving away from us", recorded again
- the whole sound mix, made again from the narration
- one large galaxy picture (`h_mw.npy`), the galaxy positions after running the whole gravity simulation again, and one loaf frame (`040.jpg`)

The film was not drawn again from start to finish. The apt steps of `setup.sh` were not run.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The film was made with Pillow 13.0.0.post1, a build that is not on PyPI. `setup.sh` installs 13.0.0. The two parts and the six frames above were drawn with 13.0.0 and matched.
- Python itself is not pinned by `setup.sh`. Blender's package (bpy 5.2.6) needs Python 3.13.
