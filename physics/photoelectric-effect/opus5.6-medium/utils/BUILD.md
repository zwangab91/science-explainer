# How to rebuild "The Photoelectric Effect"

No video generation model was used. Every picture is drawn by the JavaScript in `src/`, using the 3D library three.js. `main.js` holds
the list of shots and the final colour, glow and grain. The scenes are in `s_lab.js` (glass tube, lamp, controls, title), `s_sea.js` (waves and balls),
`s_pack.js` (light packets over the metal), `s_pit.js` (the pit), `s_vend.js` (vending machine) and `s_misc.js` (graph, Nobel card, phone, camera chip,
heater, DNA). `phys.js` calculates how electrons leave sodium. `util.js` and `kit.js` hold shared parts. `render.mjs` opens the page in Chrome
without a window, asks for the picture at each moment, and saves it as a JPEG file. ffmpeg joins the pictures. The voice is the open Kokoro
text-to-speech model reading `src/script.json`. Music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    ./setup.sh             # pinned tools and downloads, each checked by SHA-256
    ./build.sh             # makes photoelectric-effect.mp4 and photoelectric-effect.srt
    ./test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 ./build.sh` also records the narration again and rebuilds the sound. Without it, the recorded sound in `audio/` is used, already compressed
as in the published film. `STEP=sound`, `STEP=render` or `STEP=encode` runs one step only. Rendering skips frames that exist, so it can be stopped
and started again.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Voice (REMAKE=1) | `tts.py` | `a/vo.wav`, `timeline.json` (start and end of every line) | the whole sound step takes 1 min 45 s |
| Music and mix (REMAKE=1) | `audio.py` | `a/mix.wav` | |
| Captions | `srt.py` | `sub.srt` | under 1 s |
| Pictures | `render.mjs`, four at a time | `r/000000.jpg` to `r/007286.jpg` (about 5 GB) | about 25 min |
| Encode | the last ffmpeg command | `../photoelectric-effect.mp4` | about 4 min |

## Things that look odd in the code

- `OLD(t)` in `main.js`: the film was drawn in more than one pass, and fades to and from black were changed between them (from darkening the picture before the
  lettering was added, to darkening both). The rule says which moments use which way, so that one pass gives the frames of the finished film.
- The final sound is the mix after ffmpeg's `loudnorm` filter, so it is a little different from `audio/final-mix.flac`.
- The encode command pins `-filter_threads 5` and `threads=6`. Other values give a slightly different file.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `rng(n)` in `util.js` is called with fixed numbers (which electrons leave and when, coins,
photon counts in the phone picture), and the film grain depends only on the time. In the sound, `audio.py` uses numpy's generator with seed 1. The voice gave
the same result each time.

## Tested

In a new, empty folder with another path (one with a space in it), after `setup.sh` with `NO_APT=1`, on the same type of machine that made the film.

- `REMAKE=1` sound step: narration, `timeline.json`, mix and captions are byte for byte the original.
- Pictures: About 370 of the film's 7,287 frames were drawn again (every 47th frame, plus frames in the fades, plus eight drawn by `build.sh` itself and six by `test.sh`). After the `OLD(t)` rule was added, every frame
  compared is byte for byte the JPEG file the film was made from. (Three fade frames differed before it.)
- Encode, with `REMAKE=1`, given the original frame files (eight of them drawn again): picture and sound streams are identical to the published film (same SHA-256 of both streams).

`test.sh`, six frames against the published mp4. The mp4 is compressed, so 1.0 is not expected:

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 690 | 23.000 s | 0.975 | 44.6 dB |
| 1290 | 43.000 s | 0.960 | 39.5 dB |
| 2220 | 74.000 s | 0.974 | 43.7 dB |
| 3810 | 127.000 s | 0.974 | 44.1 dB |
| 5130 | 171.000 s | 0.976 | 44.8 dB |
| 6240 | 208.000 s | 0.962 | 42.7 dB |

Frames 1290 (sea) and 6240 (phone picture built from dots) are below 0.97 only because fine texture and grain lose most in compression. The drawn frames themselves are
identical to the originals.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing.

## What can differ

- On another processor the 3D drawing, the voice model or the sound may differ in the last digit, which nobody would see.
- Another build of ffmpeg can compress the sound a hair differently. That is why the published film's own compressed sound is included and used.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Not yet tested

- The full set of 7,287 frames has not been drawn again in one run.
- The apt steps and the node download in `setup.sh` were not run, and nothing was tested on another type of processor.

## Checks (optional)

- `venv/bin/python checks/check-numbers.py` calculates the threshold colour, electron energies, and the "could it save up?" times.
- `venv/bin/python checks/check-words.py src/a/mix.wav` writes down the speech with Whisper and prints the lines that differ. It needs `pip install sherpa-onnx==2.0.4` and
  https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 unpacked in `models/`.
