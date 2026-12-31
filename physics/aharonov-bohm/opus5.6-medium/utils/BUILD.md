# How to rebuild "The Aharonov–Bohm Effect"

No video generation model was used. Every picture is drawn by Python code in `src/`, with small graphics programs (GLSL shaders) that run on
the processor, so no graphics card is needed. The blue waves are a solution of the Schrödinger equation, calculated first and then drawn.
The voice is the open Kokoro text-to-speech model reading the script in `src/vo.py`. The music and effects are calculated in `src/audio.py`.

| File in `src/` | What it holds |
|---|---|
| `film.py` | the whole film: what is shown at each moment, camera moves, labels |
| `lab.py` | coil, wall with two openings, wave sheet, screen with dots |
| `table.py` | compasses, bar magnet growing into a coil, field lines |
| `cone.py` | paper cone and the two ants |
| `ring.py` | the 1986 ring and its stripes |
| `eng.py` | drawing engine: glow, lines, text, camera |
| `sim.py`, `runst.py`, `packet.py`, `nocoil.py` | the electron wave calculation |
| `vo.py`, `audio.py`, `srt.py` | narration, sound mix, captions |
| `seg.py`, `finish.py` | draw one part; join the parts and encode |
| `still.py`, `testframes.py` | look at single moments |

## Commands

On Ubuntu 24.04, x86_64. Allow about 3 GB of free disk.

    bash setup.sh             # pinned packages and downloads, each checked by SHA-256
    bash build.sh             # makes aharonov-bohm.mp4 and aharonov-bohm.srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also records the narration again and solves the starting wave again.
`USE_MIX=1` takes the recorded sound mix. `STEP=simulate`, `sound`, `render` or `encode` runs one step only.
Finished parts are kept in `src/cache` and `src/seg`. Delete those two folders to start afresh.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Electron wave | `runst.py`, `packet.py .5`, `nocoil.py s`, `nocoil.py p` | `cache/st_*.npy` (steady waves), `cache/pk_*.npy` (one electron passing) | about 6 min |
| Starting wave (REMAKE=1) | `sim.py 0` | `cache/st_0.000.npy` | 1.3 min |
| Narration (REMAKE=1) | `vo.py` | `audio/vo.wav`, `cues.json` (start and end of every sentence) | with the mix, 3 min |
| Music, effects and mix | `audio.py` | `audio/mix.wav` | |
| Captions | `srt.py` | `film.srt` | under 1 s |
| Pictures | `seg.py`, four parts at a time | `seg/000.mp4` to `seg/036.mp4`, 240 frames each | about 19 min |
| Join, loudness, encode | `finish.py` | `../aharonov-bohm.mp4` | about 5 min |

## Random numbers

All are seeded, so nothing changes from run to run: the dots on the screen, flying dots and similar details use fixed seeds or the frame
number (`lab.py`, `film.py`), the film grain uses the frame number, and the sound uses seed 8 (`audio.py`).

## Tested

In a new, empty folder with another path that contains a space, after `NO_APT=1 bash setup.sh`, on the same type of machine that made the film.

Six frames against the published mp4 (which is compressed and has film grain, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 90 | 3.00 s | 0.980 | 45.7 dB |
| 1000 | 33.33 s | 0.982 | 47.2 dB |
| 2500 | 83.33 s | 0.978 | 43.9 dB |
| 4900 | 163.33 s | 0.979 | 43.6 dB |
| 6700 | 223.33 s | 0.978 | 44.5 dB |
| 8500 | 283.33 s | 0.977 | 44.5 dB |

Closer checks against the original working files:

- Parts 000, 009, 018 and 030 (240 frames each) were drawn again in full. All four files are byte for byte the original.
- Electron wave: all ten result files are byte for byte the original, when started from the included starting wave.
- `REMAKE=1 STEP=sound`: the whole narration, `cues.json` and the captions are byte for byte the original. Every sample of the sound mix is identical.
- `STEP=encode`, given the original 37 parts: picture and sound streams are identical to the published film (same SHA-256 of both streams).
- `checks/check-stripes.py` repeats the physics check: a stripe moves from -0.006 to +0.694 as the coil goes from zero to one flux quantum,
  one full stripe spacing, while the middle of the whole patch moves by at most 0.014 on a width of about 2.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- `data/st_0.000.npy.xz`, the starting wave, cannot be remade bit for bit. Running `sim.py 0` gives a wave that differs by at most 0.02% of its
  peak. The most likely cause is that the original run was given another running time, and that setting was not written down. The original result
  is included and used by default, so the film is not affected. `REMAKE=1` uses the new one.

## What can differ

- Another type of processor can change the last digits of the electron wave, the voice, the music and the drawing. Two trials: with the wave
  solver limited to basic processor instructions, one steady wave changed by 0.0002% of its peak; with the drawing library set to
  narrower arithmetic (`LP_NATIVE_VECTOR_WIDTH=128`), the six test frames did not change at all.
- Ubuntu may install a newer Mesa (the drawing library) or ffmpeg than the versions in `versions.txt`. The picture should look the same but may not be bit-identical.
- The x264 encoder used was a rebuild of Ubuntu's package (exact version string in `versions.txt`). Ubuntu's own copy of the same release may compress slightly differently.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine (3.12 or newer).
- The final encode uses a bit-rate cap and several threads, which can give a slightly different file on a machine with another number of cores.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- `final-mix.flac` is rounded to 24 bits, far below what can be heard. By default the mix is calculated again from the narration, which is exact.

## Not yet tested

- The other 33 parts have not been drawn again, and nobody has yet run the whole build in one go or on a second machine.
- The `apt-get` line of `setup.sh` was skipped in the test, because those packages were already there.
- Pictures drawn from a remade starting wave (`REMAKE=1`) have not been compared with the film.
