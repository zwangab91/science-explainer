# How to rebuild "The Quantum Hall Effect"

No video generation model was used. Every picture is drawn by Python code in `src/`, with small graphics programs (GLSL shaders) that run on
the processor, so no graphics card is needed. The electron waves, the edge lanes, the staircase and the drifting electrons are calculated
first and then drawn. The voice is the open Kokoro text-to-speech model reading the script in `src/vo.py`. The music and effects are calculated
in `src/audio.py`.

| File in `src/` | What it holds |
|---|---|
| `film.py` | the whole film: what is shown at each moment, camera moves, labels, charts |
| `marb.py` | ray-marched objects: the wired chip on its table, copper magnet, kilogram, and the doughnut that turns into a mug |
| `chip.py` | the chip as a slab with hills, contour lines, electrons and a wave on it |
| `ribbon.py` | the gold and blue ribbon and its number of turns |
| `eng.py` | drawing engine: glow, lines, text, camera |
| `wave.py`, `wave2.py` | the electron wave in a magnetic field (`wave2.py` is the same solver without flaws) |
| `lanes.py`, `land.py`, `stair.py`, `flow.py`, `flows.py` | edge lanes; the flawed chip's hills; the staircase; drifting electrons |
| `vo.py`, `audio.py`, `srt.py` | narration, sound mix, captions |
| `seg.py`, `finish.py` | draw one part; join the parts and encode |
| `still.py`, `testframes.py` | look at single moments |

## Commands

On Ubuntu 24.04, x86_64. Allow about 3 GB of free disk.

    bash setup.sh             # pinned packages and downloads, each checked by SHA-256
    bash build.sh             # makes quantum-hall-effect.mp4 and quantum-hall-effect.srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film (run STEP=simulate first)

`REMAKE=1 bash build.sh` also repeats every calculation, records the narration again and rebuilds the sound. Without it, the saved results in
`data/` and the published film's own compressed sound in `audio/` are used.
`STEP=sound`, `simulate`, `render` or `encode` runs one step only.
Finished parts are kept in `src/seg`. Delete that folder after changing the code, or the old parts are used again.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Narration (REMAKE=1) | `vo.py` | `audio/vo.wav`, `cues.json` (start and end of every sentence) | all REMAKE steps except the final encode take 2.5 min together |
| Music, effects and mix (REMAKE=1) | `audio.py` | `audio/mix.wav` | |
| Electron waves (REMAKE=1) | `wave.py 0 22`, `wave.py B 56`, `wave2.py C 46` | `cache/wave_*.npz` | |
| Lanes, chip, staircase (REMAKE=1) | `lanes.py`, `land.py`, `stair.py` | `cache/lanes.npz`, `V.npy`, `stair*.npy` | |
| Drifting electrons (REMAKE=1) | `flows.py` | `cache/flow_*.npy` | |
| Captions | `srt.py` | `film.srt` | under 1 s |
| Pictures | `seg.py`, four parts at a time | `seg/000.mp4` to `seg/049.mp4`, 120 frames each | about 30 min |
| Join and encode | `finish.py` | `../quantum-hall-effect.mp4` | about 2 min |

The scenes are timed from `cues.json`. If you change the narration, run with `REMAKE=1`, because the drifting electrons follow the same times.

## Random numbers

All are seeded, so nothing changes from run to run: the flawed chip (seed 12, `land.py`), the 400 chips of the staircase (1, `stair.py`), the
electrons (3 and 9, `film.py`, and fixed seeds passed to `flow.py`), the crumpled ribbon (4, `ribbon.py`), the sound (8, `audio.py`).

## Tested

In a new, empty folder with another path that contains a space, after `NO_APT=1 bash setup.sh`, on the machine that made the film.

Six frames against the published mp4 (which is compressed and has film grain, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 60 | 2.50 s | 0.983 | 46.1 dB |
| 650 | 27.08 s | 0.985 | 46.5 dB |
| 1500 | 62.50 s | 0.996 | 53.1 dB |
| 3100 | 129.17 s | 0.984 | 47.2 dB |
| 4750 | 197.92 s | 0.990 | 48.7 dB |
| 5500 | 229.17 s | 0.989 | 48.5 dB |

Closer checks against the original working files:

- Parts 000, 005, 014, 020, 028, 034, 039 and 044 (120 frames each) were drawn again in full. All eight files are byte for byte the original.
- `REMAKE=1 STEP=sound`: the whole narration, `cues.json` and the captions are byte for byte the original. Every sample of the sound mix is identical.
- `REMAKE=1 STEP=simulate`: all eleven result files hold exactly the original numbers.
- `STEP=encode`, given the original 50 parts: picture and sound streams are identical to the published film (same MD5 of both streams). This holds
  both with the saved sound and with the sound made again.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing needed for the film is missing.

## What can differ

- Another type of processor can change the last digits of the electron waves (the solver uses numba's fast arithmetic), the voice, the music and
  the drawing. By default the saved waves and sound are used, so only the drawing can be affected.
- Ubuntu may install a newer Mesa (the drawing library) or ffmpeg than the versions in `versions.txt`. The picture should look the same but may
  not be bit-identical.
- The x264 encoder used was a rebuild of Ubuntu's package (exact version string in `versions.txt`). Ubuntu's own copy of the same release may
  compress slightly differently.
- The final encode uses a bit-rate cap and several threads. Here it gave the same file each time, but it can give a slightly different one,
  above all on a machine with another number of cores.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine (3.12 or newer).
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- `final-mix.flac` is rounded to 24 bits, far below what can be heard. The build does not use it.

## Not yet tested

- The other 42 parts have not been drawn again, and nobody has yet run the whole build in one go or on a second machine.
- The `apt-get` line of `setup.sh` was skipped in the test, because those packages were already there.

## Checking the physics

Run these from `src/` after `STEP=simulate`:

- `../venv/bin/python ../checks/chern.py 24 12 0.8 100 140` works out the exact whole number for 40 small flawed chips, for every filling
  (about 7 min; the film's check used 100 to 140, 200 to 240 and 300 to 340). The first line shows how far the results are from whole numbers.
- `../venv/bin/python ../checks/euler.py` counts the holes at 19 stages from doughnut to mug. It needs one more package: `../venv/bin/pip install scikit-image==0.26.0`.
- `../venv/bin/python ../checks/glitch.py ../quantum-hall-effect.mp4` lists possible one-frame flashes, jumps and frozen seconds.
