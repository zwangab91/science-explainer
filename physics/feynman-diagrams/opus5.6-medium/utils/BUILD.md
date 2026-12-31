# How to rebuild "Feynman Diagrams"

No video generation model was used. Every picture is calculated by the Python programs in `src/`. They work out each frame from its time
and draw it with OpenGL, in software, so no graphics card is needed. The camper van at the traffic light is a 3D model written as a Blender script
(`src/bl/van.py`), rendered five times as still pictures. The film moves over those pictures, turns the red and green light on and off,
and draws the glowing lines on top. The voice is the open Kokoro text-to-speech model reading `src/app/script.py`. The music and effects
are calculated in `src/app/audio.py`.

The drawings are not copied from anywhere. `diagrams.py` works out every possible diagram from the rules (one electron line,
one magnet, up to five extra squiggles), finds 1, 1, 7, 72, 891 and 12,672 of them, and the film shows each one on its own sheet of paper.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each input checked by SHA-256
    bash build.sh             # makes feynman-diagrams.mp4 and feynman-diagrams.srt
    bash test.sh film.mp4     # optional: draws eight frames and compares them with a finished film

By default the build uses three finished parts from this package: the list of diagrams, the five van pictures, and the published sound.
`REMAKE="sound diagrams van" bash build.sh` (or `REMAKE=1`) makes them again from scratch. For `van`, run `BLENDER=1 bash setup.sh` first.
`STEP=prepare`, `sound`, `render` or `encode` runs one step only.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Command inside build.sh | Writes (in `src/app/` unless named) | Time |
|---|---|---|---|
| List of diagrams (REMAKE) | `diagrams.py 5` | `cache/diag5.pkl` | a few seconds |
| Drawings and wood | `layout.py`, `tex.py` | `cache/hi.npy`, `lo.npy`, `walnut.npy`, `maple.npy` (540 MB) | about 30 s |
| Van (REMAKE) | `van_tex.py`, then `van.py` five times | `plates/van_*.exr` | about 12 min in total on 2 cores (49 min when the film was made, with other work running) |
| Van for the renderer | `plates.py` | `cache/van_*.npy` | under 1 s |
| Voice (REMAKE) | `vo.py` | `audio/vo.wav`, `cues.json` (start of every sentence) | the whole sound step takes 1.5 min |
| Music and mix (REMAKE) | `audio.py` | `audio/mix.wav` | |
| Captions | `srt.py` | `film.srt` | under 1 s |
| Pictures | `seg.py K 7494`, for K = 0 to 31, four at a time | `seg/000.mp4` to `031.mp4`, 240 frames each | about 11 min |
| Join and encode | the ffmpeg commands at the end | `feynman-diagrams.mp4` in the main folder | 3 min |

The other files: `film.py` holds the 15 scenes and their timing, `sheets.py` the desk, paper and basketball court, `pro.py` the glowing proton,
`eng.py` the drawing engine and lettering, `physics.py` adds up the electron's magnetism and compares it with the measurement.
Helpers that are not part of the build: `sheet.py` (a page of small stills), `glitch.py` (looks for jumps and frozen frames), `pv.py` (previews the
van), and `asr.py` (writes down what the voice says, to check it; it needs the package sherpa-onnx 2.0.4 and the model
`sherpa-onnx-whisper-base.en` from the k2-fsa/sherpa-onnx releases, unpacked in `models/`).

## Random numbers

All are seeded, so nothing changes from run to run. `layout.py` seed 2 (order of the sheets on the court), `tex.py` 3 (wood grain),
`pro.py` 4 (proton), `film.py` 21 (electron directions, drawn from the calculated odds) and 8 (tilt of the sheets), the rolling digits are seeded by the frame
number, `audio.py` 8 and 3, `van.py` 5 (houses and windows). Blender uses its fixed seed 0.

## Tested

In a new, empty folder whose path contains spaces, after `NO_APT=1 bash setup.sh`, on the same type of machine that made the film.

Eight frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 200 | 6.67 s | 0.979 | 45.6 dB |
| 860 | 28.67 s | 0.980 | 46.5 dB |
| 1320 | 44.00 s | 0.977 | 43.5 dB |
| 2600 | 86.67 s | 0.979 | 46.6 dB |
| 4000 | 133.33 s | 0.979 | 46.5 dB |
| 5250 | 175.00 s | 0.977 | 44.4 dB |
| 5800 | 193.33 s | 0.974 | 44.6 dB |
| 7300 | 243.33 s | 0.979 | 45.5 dB |

The small difference is the fine film grain, which the compression smooths. Closer checks against the original working files:

- `REMAKE=sound`: the whole narration (every line, not just one), `cues.json` and the captions are byte for byte the original. Every sample of the mix is identical.
- `diagrams.py 5`: the list of diagrams is byte for byte the original. `layout.py`, `tex.py` and `plates.py`: the files compared are identical too.
- `STEP=render`: all 32 pieces (every one of the 7,494 frames) were drawn again. Each file is byte for byte the original.
- `STEP=encode`, on the original pieces: picture and sound streams identical to the published film (same MD5 of both), with the published sound and also with the remade mix.
- `van.py`, one of the five pictures (close, red light) made again twice: practically the same, not identical. The average difference is 0.000002 and the largest 0.014, where white is 1. It also
  differs a little between two runs, so a film made with `REMAKE=van` looks the same but its files are not identical. The default build uses the original pictures.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing.

## What can differ

- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- On another processor, or with another version of Mesa (the software 3D driver, which comes from Ubuntu), the drawing can differ in the last digit, which nobody would see.
  The film used Mesa 25.2.8. If drawing stops with "Illegal instruction", set `GALLIUM_OVERRIDE_CPU_CAPS=avx`.
- The film was encoded with the container's own build of Ubuntu's ffmpeg 6.1.1 and x264. Plain Ubuntu may give slightly different bytes. That is why the published
  film's compressed sound is included.
- The film was made with Pillow 13.0.0.post1. This package pins 13.0.0, which gave the same frames.
- When the film was made, Blender itself turned its pictures into arrays. Here `plates.py` does it without Blender, with identical values.

## Not yet tested

- The other four van pictures at full size. The commands of `REMAKE=van` were run once from start to finish at a tiny size.
- The `apt-get` lines of `setup.sh` (the test machine already had those packages), and a build on a plain Ubuntu system.
