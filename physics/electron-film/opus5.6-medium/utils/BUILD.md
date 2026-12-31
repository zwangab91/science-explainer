# How to rebuild "What If You Were an Electron?"

No video generation model was used. Every picture is calculated by the Python code in `src/`, one frame at a time (1920 x 1080, 24 per second,
229 seconds), and passed to ffmpeg. The electron clouds are the exact hydrogen formulas, drawn as glowing volumes. The double-slit wave is a
numerical solution of the Schrödinger equation. numba turns the slow parts of the Python into machine code; no graphics card is needed.
The voice is the open Kokoro text-to-speech model reading the lines in `src/script.py`. Music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64, with Python 3.12 or newer:

    ./setup.sh             # pinned packages and the voice model, checked by SHA-256
    ./build.sh             # makes electron.mp4 and electron.srt
    ./test.sh film.mp4     # optional: draws eight frames and compares them with a finished film

`REMAKE=1 ./build.sh` also records the narration again and recalculates the two-atom energies. Without it, `audio/narration.flac` and
`data/trip.npy` are used. `STEP=prepare`, `STEP=sound`, `STEP=render` or `STEP=encode` runs one step only.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.6 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Two atoms (REMAKE=1) | `fci.py`: energy of two hydrogen atoms with matching spins at 12 distances | `cache/trip.npy` | under 1 min |
| Double slit | `tdse.py b .04 1`, `tdse.py u .04 0`, `tdse.py l .04 0`: the wave through both slits, only the upper, only the lower | `cache/tdse.npy` (256 MB), `cache/xy.npy`, `cache/flux_*.npy` | 3 min one after another; build.sh runs them together |
| Voice (REMAKE=1) | `mkvo.py af_heart 0.95`; the start of each line is fixed in `vo/cues0.json` | `vo/af_heart.wav`, `vo/cues.json` | under 1 min |
| Music and mix | `audio.py` | `cache/mix.wav` | 35 s |
| Captions | `srt.py` | `out/electron.srt` | under 1 s |
| Title card | `title.py`, 72 frames | `cache/title.mp4` | under 1 min |
| Pictures | `render.py`, 57 segments of 96 frames, four at once | `cache/seg/000.mp4` to `056.mp4` | about 45 min |
| Join | `assemble.py`: adds the title and its sound, sets the loudness to -15 LUFS | `out/final.mp4`, `out/final.srt` | together with the next step 6.5 min |
| Final encode | the last ffmpeg command | `../electron.mp4` | |

`film.py` says which scene is drawn when. `scenes1.py` and `scenes2.py` hold the scenes, `skin.py` the zoom into the fingertip,
`core.py` the drawing of clouds, dots, lettering, glow and film grain.

## A detail that depends on the segment

A soft dark halo behind the small captions was added while the film was already being drawn. In the published film only the title card and
segments 2, 3, 4, 8, 34, 35, 36 and 37 were drawn with that version of the code. `HALO` in `render.py` switches the halo on for exactly
these segments, so the build gives the published film directly. In the other segments the halo is off.

## Random numbers

All are seeded, so the pictures and the sound do not change from run to run. In the pictures: film grain uses the frame number + 7 (title: 9000 + frame),
and dots, dust and electron positions use the fixed seeds written beside `default_rng` in `core.py`, `scenes1.py` and `scenes2.py`.
In the sound: seed 8 in `audio.py`, seed 2 for the title chord in `assemble.py`. The voice gave the same result each time.

## What should match

With the same packages and ffmpeg on the same type of processor: the simulation, voice, sound, captions, title and picture segments come out identical, as tested below.
On another processor they may differ in the last digits, because numba is allowed to reorder sums (`fastmath`) and uses the instructions of the machine it runs on.

The very last encode never gives the same file twice. With a limit on the bit rate, the x264 encoder makes slightly different choices each time when it uses
several threads: the same command run four times on the same input gave four different files. The pictures going in are the same.

## Tested

In a new, empty folder with another path (with a space in it), after `NO_APT=1 ./setup.sh`, on the same type of machine that made the film.

Eight frames against the published mp4 (which is compressed and grainy, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 36 | 1.500 s | 0.986 | 46.7 dB |
| 480 | 20.000 s | 0.976 | 45.2 dB |
| 1000 | 41.667 s | 0.975 | 44.1 dB |
| 1800 | 75.000 s | 0.988 | 49.0 dB |
| 2500 | 104.167 s | 0.980 | 45.2 dB |
| 3490 | 145.417 s | 0.973 | 43.5 dB |
| 4400 | 183.333 s | 0.977 | 45.0 dB |
| 5300 | 220.833 s | 0.982 | 43.6 dB |

Closer checks against the original working files:

- Segments 7, 27, 36 and 38 (96 frames each) and the title card were drawn again in full. All five files are byte for byte the original.
- One or two frames of every one of the 57 segments were drawn and compared with the original segment: brightness PSNR 40 to 51 dB, so no segment comes from
  different code. Where a caption was on screen, the halo setting was compared both ways.
- Double slit: `tdse.npy`, `xy.npy` and the three `flux` files are byte for byte the original. `trip.npy` agrees to 14 decimal places.
- The whole narration was recorded again: byte for byte the original, and so are the line times. The sound mix has identical samples. The captions are identical.
- `STEP=encode` with the original segments: the joined film before the last encode has the same picture and sound streams as the original (same MD5).
  After the last encode the sound stream and captions are identical to the published film. 4954 of the 5496 pictures are identical too; the other 542
  (frames 262 to 532 and 4807 to 5078, two busy stretches) differ through the encoder effect described above. SSIM over the whole film is 0.9975, lowest single frame 0.90,
  and in the stretch checked both versions are equally close to the film before the last encode (0.961 each).

The whole film was not drawn again from start to finish, and the apt line of `setup.sh` was not run.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The last encode cannot be repeated bit for bit (see above).
- The film was drawn with pillow 13.0.0.post1, a build that is not on PyPI. `requirements.txt` pins 13.0.0, which gave identical segments.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.

## Checking the physics

`cd src && ../venv/bin/python ../checks/double-slit-finer-grid.py b .04 0` solves the double slit on a finer grid. Compare `cache/fluxdx_b_0.04.npy` with
`cache/flux_b_0.04.npy`: the pattern on the screen changes by 0.18%. Halving the time step (`tdse.py b .02 0`) changes it by 0.20%.
At a distance of 2 atomic units `fci.py` gives an energy of -0.8965, against -0.8971 in the literature (Kolos and Wolniewicz).
