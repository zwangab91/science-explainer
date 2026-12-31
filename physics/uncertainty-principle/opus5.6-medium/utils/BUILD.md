# How to rebuild "The Uncertainty Principle"

No video generation model was used. Every picture is calculated and drawn by the Python code in `src/`, with small OpenGL shader programs
written inside it. It runs on the processor through Mesa's software OpenGL, so no graphics card is needed. The voice is the open Kokoro
text-to-speech model reading the script in `src/vo.py`. The music, effects and test tones are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each download checked by SHA-256
    bash build.sh             # makes uncertainty-principle.mp4 and uncertainty-principle.srt
    bash test.sh film.mp4     # optional: draws nine frames and compares them with a finished film

`REMAKE=1 bash build.sh` also redoes the physics tables, the narration and the sound. Without it the saved ones in `cache/` and `audio/` are used.
`STEP=physics`, `STEP=sound`, `STEP=render` or `STEP=encode` runs one step only. `JOBS=8` draws eight pieces at once.
Finished pieces in `seg/` are kept, so an interrupted drawing step carries on. Delete `seg/` after changing the code.

## What each file does

| File | Role |
|---|---|
| `src/phys.py` | physics tables: light through a gap, squeezed hydrogen atom, C70 molecule shape, molecule beam |
| `src/vo.py` | the script, the narration and the time of every sentence (`cues.json`) |
| `src/audio.py` | music, effects, the note and the clicks, and the mix |
| `src/eng.py` | drawing tools: lines, dots, text, camera, glow, final color and grain |
| `src/laser.py`, `src/piano.py`, `src/extra.py` | the laser table; the piano; tennis ball, hair, atom and molecule |
| `src/film.py` | the 17 scenes and their timing |
| `src/seg.py`, `src/still.py` | draws one 8-second piece; draws single frames |
| `src/srt.py` | captions from `cues.json` |

## Steps

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Writes | Time |
|---|---|---|
| Physics (REMAKE=1) | `cache/*.npz` | 20 s |
| Sound (REMAKE=1) | `audio/vo.wav`, `cues.json`, `audio/mix.wav`, `out/sound.m4a` | 1 min 40 s |
| Captions | `uncertainty-principle.srt` | under 1 s |
| Drawing, four pieces at a time | `seg/000.mp4` to `seg/032.mp4`, 240 frames each (the last has 120) | about 14 min |
| Join and encode | `uncertainty-principle.mp4` | 2 to 3 min |

## Random numbers

All are seeded, so nothing changes from run to run. `film.py` uses numpy generators with seeds 4 (cloud and arrows), 11 (measurement dots),
3 (molecules) and 6 (electron burst). `audio.py` uses seed 8. The film grain depends only on the frame number. The voice gave the same result each time.

## Tested

In a new, empty folder with a space in its path, after `setup.sh` (with `NO_APT=1`), on the same machine that made the film.

Nine frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 90 | 3.000 s | 0.980 | 46.3 dB |
| 750 | 25.000 s | 0.979 | 46.4 dB |
| 1065 | 35.500 s | 0.982 | 45.3 dB |
| 2850 | 95.000 s | 0.981 | 46.5 dB |
| 4050 | 135.000 s | 0.979 | 45.8 dB |
| 5400 | 180.000 s | 0.982 | 46.6 dB |
| 6450 | 215.000 s | 0.980 | 43.2 dB |
| 6480 | 216.000 s | 0.978 | 45.1 dB |
| 7470 | 249.000 s | 0.981 | 46.6 dB |

- **Whole film:** `bash build.sh`, with the saved sound and tables, took 16 min 13 s. All 33 pieces (7,800 frames) are byte for byte the original pieces, and the picture and
  sound streams of the finished file are identical to the published film (picture SHA-256 `cae5e6a3…`, sound `0e681e48…`). The captions are identical too.
- `STEP=physics REMAKE=1`: all four tables hold exactly the original numbers.
- `STEP=sound REMAKE=1`: the whole narration (not only one line), `cues.json`, the compressed sound stream and the captions are identical to the originals.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing. All code, inputs and settings of the published film are here.

## What can differ

- The published file may carry extra provenance information added on upload, so compare picture and sound streams, not file checksums:
  `ffmpeg -i film.mp4 -map 0 -c copy -f streamhash -`.
- On another processor, or with another Mesa or LLVM version, the software OpenGL, the voice model or the numeric libraries may round differently in the last digit.
  Mesa comes from Ubuntu and is not pinned; `versions.txt` names the version used.
- The last encode uses a bit-rate cap and several threads. Two repeats came out identical here, but this is not guaranteed, least of all with another number of cores.
- The machine that made the film had locally rebuilt copies of two Ubuntu libraries, libavcodec60 and libx264 (see `versions.txt`). Ubuntu's own copies may compress slightly
  differently. The published film's compressed sound is included and used, unless you set REMAKE=1.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine (3.12 or newer).
- One line of `film.py` (the electron burst) was changed after piece 27 had been drawn. The condition `t<216` in it keeps piece 27 as published.

## Not yet tested

- A rebuild on another machine or on plain Ubuntu.
- `REMAKE=1` in one single run. The physics and sound steps were each redone separately, with identical results.
- The `apt-get` line of `setup.sh`, and the download of the voice model (the test used an already downloaded copy with the same SHA-256).

## Checking the physics

`venv/bin/python src/phys.py numbers` prints the tennis-ball, electron and tone figures. `checks/check-tones.py` compares the pitches in the finished sound with the
glow of the piano keys. `checks/sources-and-accuracy.md` lists the sources and simplifications.
