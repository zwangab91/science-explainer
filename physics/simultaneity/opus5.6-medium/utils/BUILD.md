# How to rebuild "The Relativity of Simultaneity"

No video generation model was used. Every picture is drawn by the JavaScript in `src/web/`: a script opens the page in Chrome without
a window, asks for frame 0, 1, 2 and so on, and saves each picture. ffmpeg joins the pictures and the sound.
The voice is the open Kokoro text-to-speech model reading `src/script.json`. The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes simultaneity.mp4 and simultaneity.srt
    bash test.sh film.mp4     # optional: draws seven frames and compares them with a finished film

`REMAKE=1 bash build.sh` also records the narration again and rebuilds the sound. Without it, the recorded sound in `audio/` is used, already compressed as in the published film.
`REMAKE_ASSETS=1 bash build.sh` also downloads the people from Microsoft Rocketbox (266 MB) and converts them again. Without it, the converted files in `src/web/a/` are used.
`STEP=assets`, `STEP=sound`, `STEP=render` or `STEP=encode` runs one step only. `STEP=render START=60 END=65 bash build.sh` draws five seconds.
Frames that already exist in `src/fr` are kept, so a stopped render resumes. Delete `src/fr` after changing any drawing code.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| People (REMAKE_ASSETS=1) | `prepare.py`: shrinks textures to 1,024 pixels and paints out a brand logo on a jacket | `web/a/` | about 1 min plus the download |
| Voice (REMAKE=1) | `tts.py` | `out/vo.wav`, `web/timeline.json` (start of every sentence) | the whole sound step takes 1.5 min |
| Music and mix (REMAKE=1) | `audio.py` | `out/mix.wav` | |
| Captions | `srt.py` | `out/film.srt` | under 1 s |
| Pictures | `render.mjs`, four at a time, each drawing every fourth frame | `fr/000000.jpg` to `fr/006624.jpg` | about 28 min |
| Join and encode | the last ffmpeg command | `../simultaneity.mp4` | about 4 min |

## Where things are in the code

- `film.js`: the shots, their timing, the camera, and all labels. Timing comes from `timeline.json`.
- `world.js`: station, train, rain, lightning, and the light shells. Positions follow the Lorentz transformation at 0.6 of light speed.
- `extra.js`: the stacked-moments block, the globe, and the bench under Andromeda.
- `people.js`: loads the people and their movements. `main.js`: glow, colours, film grain, and the `frame(t)` function that draws one moment.
- `checks/phys.py` works out every number in the film (its output is `checks/results.txt`). `checks/glitch.py` looks for one-frame flashes in
  `src/fr`, and `checks/sheet.py` makes a contact sheet of a folder of pictures. Run them inside `checks/`. `checks/asr.py` compares a recording with the script by speech
  recognition. It needs `pip install sherpa-onnx==2.0.4` and the model folder sherpa-onnx-whisper-base.en from the sherpa-onnx project in `models/`, which `setup.sh` does not fetch.

## Random numbers

All are fixed, so nothing changes from run to run. The stars, rain and scenery use small number generators with fixed seeds in
`world.js` and `extra.js`, and the grain is calculated from the position on screen and the time. `audio.py` uses numpy's generator with seed 4. The voice gave the same result each time.

## Tested

In a new, empty folder whose path contains spaces, after `setup.sh` (with `NO_APT=1`), on the same machine that made the film.

Seven frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 60 | 2.000 s | 0.987 | 46.1 dB |
| 700 | 23.333 s | 0.987 | 46.4 dB |
| 1800 | 60.000 s | 0.989 | 47.3 dB |
| 2900 | 96.667 s | 0.990 | 48.0 dB |
| 4300 | 143.333 s | 0.992 | 49.7 dB |
| 5400 | 180.000 s | 0.991 | 48.1 dB |
| 6300 | 210.000 s | 0.985 | 45.2 dB |

- 128 frames spread over the whole film (those seven, one every 110 frames, and the frame drawn before each) are byte for byte the original frames.
- `REMAKE=1 STEP=sound`: the whole narration, the sentence times, the mix and the captions are byte for byte the original.
- `REMAKE_ASSETS=1 STEP=assets`: all converted files are byte for byte the original. Three of the originals were downloaded for this test. The rest came from an existing copy of the same commit, with the same checksums.
- `STEP=encode`, given the original frames: picture and sound streams identical to the published film (same SHA-256 of both streams).
- `REMAKE=1 STEP=encode` was run on 60 frames only. Compressing the full remade mix gave the published sound packet for packet, apart from the last one or two, which depend on where the film ends.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. Everything the final cut uses is here or is fetched by `setup.sh`.

## What can differ

- The published file carries extra provenance information added on upload, so compare pictures and sound, not file checksums.
- On another processor the 3D drawing, the voice model or the encoder may differ in the last digit, which nobody would see.
- The encoder is set to 6 threads, as it was on the original 4 cores, because the thread count can change its output.
- Another build of ffmpeg can compress the sound a hair differently. That is why the published sound is shipped and reused.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.
- Frames 3606 to 4996 of the published film (the stacked-moments scene) were drawn before the last small fixes to the station scenes. The code here includes those fixes.
  The 28 frames redrawn from this part were still identical.

## Not yet tested

- A full render of all 6,625 frames from this package in one go.
- A second machine, and the system packages that `setup.sh` installs without `NO_APT=1`, or its download of node when version 22 is missing.
