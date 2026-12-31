# How to rebuild "General Relativity"

No video generation model was used. Every picture is drawn by the JavaScript in `src/`, using the 3D library three.js. `main.js` holds
the list of shots and the final colour, glow and grain; the scenes are in `s_orchard.js` (apple tree), `s_phone.js`, `s_room.js`,
`s_space.js` (Earth, planes, satellite, Moon), `s_map.js` (clocks and the bent map of time) and `s_sky.js` (1919 eclipse, light ray, black hole).
`util.js` holds shared parts such as the apple and the Earth. `render.mjs` opens the page in Chrome without a window, asks for the picture at
each moment, and saves it as a JPEG file. ffmpeg joins the pictures. The voice is the open Kokoro text-to-speech model reading
`src/script.json`. Music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64, with node 22 installed:

    ./setup.sh             # pinned tools and downloads, each checked by SHA-256
    ./build.sh             # makes general-relativity.mp4 and general-relativity.srt
    ./test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 ./build.sh` also records the narration again and rebuilds the sound. Without it, the recorded mix in `audio/` is used.
`STEP=sound`, `STEP=render` or `STEP=encode` runs one step only. Rendering skips frames that exist, so it can be stopped and started again.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Voice (REMAKE=1) | `tts.py`, then `tts2.py` | `a/vo.wav`, `timeline.json` (start and end of every line) | the whole sound step takes 2.5 min |
| Music and mix (REMAKE=1) | `audio.py` | `a/mix.wav` | |
| Captions | `srt.py` | `sub.srt` | under 1 s |
| Loudness and AAC | ffmpeg | `a/final.m4a` | under 10 s |
| Pictures | `render.mjs`, four at a time | `r/f/000000.jpg` to `005723.jpg` (3.5 GB) | 31 min |
| One caption | `label.py` | `r/label/` (frames 1600 to 2032) | under 1 min |
| Encode | the last ffmpeg command | `../general-relativity.mp4` | 3 min |

## Things that look odd in the code

- `tts2.py` records two lines again, because they were reworded after the first recording. It puts them into the same gaps, so no other time moves.
- `label.py` draws the line "true for a small room, over a short time" again on a dark pill, because it was hard to read. It works on the saved JPEG
  frames, exactly as was done for the film.
- `history.js` lists three small settings that differed between drawing passes (the glow in some clock frames, the drift of the
  clouds, and the edge of the cloud map). With it, one pass gives the pictures of the finished film.
- The film's final sound is the mix after ffmpeg's `loudnorm` filter, so it is a little different from `audio/final-mix.flac`.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `rng(n)` in `util.js` is called with fixed numbers, and the film grain
depends only on the time. In the sound, `audio.py` uses numpy's generator with seed 1. The voice gave the same result each time.

## What should match

With the same browser, ffmpeg and packages, pictures, voice and sound come out identical, as tested below on the same type of
processor. On another processor the 3D drawing, the voice model or the sound may differ in the last digit, which nobody would see.
The encoder's output also depends on its number of threads, which ffmpeg takes from the number of cores (4 here).

The browser switches matter. `render.mjs` uses `--enable-unsafe-swiftshader` alone. Adding `--use-angle=swiftshader` gave slightly different pixels.
The fonts in `fonts/` are drawn without hinting (`fonts/fonts.conf`).

## Tested

In a new, empty folder with another path (one with a space in it), after `setup.sh` (with `NO_APT=1`), on the same type of machine that made
the film. The whole film was made again there from start to finish:

- `REMAKE=1`: the narration (both recordings), `timeline.json`, the mix, the captions and the final AAC sound are byte for byte the original.
- Pictures: all 5,724 frames are byte for byte the JPEG files the film was made from. (The first full run differed in 150 frames, because of
  settings now listed in `history.js` and `s_sky.js`. Those 150 were drawn again after the correction, not the whole film.)
- Encode: the sound stream is identical to the published film. The picture stream is not, although the pictures going in are the same. x264 with a rate limit
  and several threads gives a slightly different file each time, and three test encodes of the same 240 frames gave three different files. In 3,772 of the 5,724 frames
  the decoded pictures were identical or nearly so (mean squared error below 0.005). The average PSNR between the two films is 43.1 dB, the lowest frame 31.0 dB
  (detailed grass, where both files are compressed hard).

`test.sh`, six frames against the published mp4. The mp4 is compressed, so 1.0 is not expected:

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 47 | 1.958 s | 0.945 | 32.6 dB |
| 1000 | 41.667 s | 0.976 | 45.1 dB |
| 1800 | 75.000 s | 0.992 | 48.4 dB |
| 2900 | 120.833 s | 0.981 | 45.1 dB |
| 3700 | 154.167 s | 0.978 | 43.3 dB |
| 4650 | 193.750 s | 0.980 | 43.9 dB |

Frame 47 is below 0.97 only because moving grass and film grain lose most in compression. The drawn frame itself is identical to the original.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The mp4 will not have the published file's checksum, for the reason above. The published file may also carry extra provenance information added on upload.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- The apt steps of `setup.sh` were not run, and nothing was tested on another type of processor.

## Checks (optional)

- `venv/bin/python checks/check-numbers.py` calculates the physics behind the pictures: the fall of the apple, the bend of the map of time, the
  clocks, GPS, light bending and the black hole.
- `src/stars1919.py` makes `stars1919.json` again, giving the same file. It needs `pip install astropy==8.0.3` and the star catalogue from
  `INPUTS.md` saved as `models/hyg.csv`. Run it inside `src/`.
- `venv/bin/python checks/check-words.py src/a/mix.wav` writes down the speech with Whisper and prints the lines that differ. It needs `pip install sherpa-onnx==2.0.4` and
  https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 unpacked in `models/`.
