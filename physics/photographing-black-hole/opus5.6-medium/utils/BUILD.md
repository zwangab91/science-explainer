# How to rebuild "Photographing a Black Hole"

3 min 58 s, 1920 x 1080, 24 frames a second. No video generation model was used. Every picture is computed by the code in `src/`:

- `film.py` holds the scenes and their timing. `eng.py` is the drawing engine (OpenGL without a window, run on the processor): glow, lines, lettering, the globe and the sky.
- `gas.c` (called from `gas.py`) draws the glowing gas around the black hole. It follows each line of sight through the curved space of a non-spinning hole.
- `sdf.cpp` ray-traces two shots: the doughnut on the Moon and the radio dishes at dusk.
- `eht/img.py` turns the public Event Horizon Telescope measurements into a picture. `eht/runs.py` runs it from different starting pictures and on fake data, and `prep.py` averages the three pictures from 11 April 2017.
- `vo.py` holds the script and reads it with the open Kokoro text-to-speech model. `audio.py` calculates the music and effects.

What is real data, what is simulated and what is a sketch is set out in `sources-and-accuracy.md`.

## Commands

On Ubuntu 24.04, x86_64 (Python 3.12 or 3.13):

    bash setup.sh          # pinned tools and downloads, each download checked by SHA-256
    bash build.sh          # makes "Photographing a Black Hole.mp4" and .srt in this folder
    bash test.sh film.mp4  # optional: draws eight frames and compares them with a finished film

`REMAKE=1 bash build.sh` also reconstructs the pictures from the telescope data, records the narration again and rebuilds the sound.
Without it, the included results and the published film's own compressed sound are used.
`STEP=prepare`, `data`, `sound`, `plates`, `render` or `encode` runs one step only. `WORKERS=8` sets how many processes run at once.
A stopped build continues where it was. To draw a piece again, delete its file in `src/seg/` or `src/plates/`.

The C code is compiled for the processor that made the film (Intel Sapphire Rapids, `-march=sapphirerapids`, which needs AVX-512).
On any other processor use `MARCH=native bash build.sh`. Allow 10 GB of disk and 8 GB of memory for four workers.

## What each step does

Times are for 4 cores of an Intel Xeon (Sapphire Rapids) at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| prepare | `gcc`, `g++`, `textures.py` | `libgas.so`, `sdf`, `cache/*.rgb` | 2 s |
| data (REMAKE=1) | `eht/runs.py` 18 times, then `prep.py` | `data/r_*.npz`, `cache/eht.npz` | 1 min 45 s |
| sound (REMAKE=1) | `vo.py`, `audio.py`, ffmpeg for loudness and limiter | `audio/vo.wav`, `cues.json`, `audio/mix.wav`, `audio/master.wav` | 1 min 50 s |
| captions | `srt.py` | `captions.srt` | under 1 s |
| plates | `plates.sh`: 23 pieces of 12 frames | `plates/*.raw` (3.4 GB) | about 55 min (about 45 s a frame on one core) |
| render | `seg.py` 60 times, one piece of 4 seconds each | `seg/000.mp4` to `059.mp4` | 23 min with 3 processes at once |
| encode | join and the final ffmpeg command | the film | about 3 min |

The ray-traced shots are not included because they take 3.4 GB. `build.sh` makes them.

## Random numbers

All are seeded, so nothing changes from run to run: gas turbulence 11 (`gas.py`), wavy recordings 2 (`film.py`), music and effects 8 (`audio.py`),
fake telescope data 3 (`eht/runs.py`). Film grain and the ray-tracer's ground use fixed formulas. The voice gave the same result each time.

## Tested

All of this was run on the machine that made the film, in a new, empty folder with another path that contains a space, after `NO_APT=1 bash setup.sh`.

`test.sh` against the published mp4 (which is compressed and has film grain, so 1.0 is not expected):

| Film frame | Time | Shot | SSIM | PSNR |
|---|---|---|---|---|
| 190 | 7.917 s | title | 0.982 | 46.7 dB |
| 700 | 29.167 s | glowing gas | 0.980 | 46.9 dB |
| 1440 | 60.000 s | the sharp edge | 0.982 | 47.4 dB |
| 2400 | 100.000 s | doughnut on the Moon (ray-traced again) | 0.978 | 44.9 dB |
| 2880 | 120.000 s | radio dishes (ray-traced again) | 0.978 | 45.7 dB |
| 3790 | 157.917 s | stripes adding up | 0.980 | 46.0 dB |
| 4420 | 184.167 s | our own test | 0.982 | 46.9 dB |
| 5600 | 233.333 s | ending | 0.977 | 46.3 dB |

- The whole picture was rebuilt: all 60 pieces of 4 seconds. 57 files are byte for byte the original. The other three are described at the end of this page.
- The ray-traced shots: one full piece (`1_09`, 12 frames) and single frames of both shots were drawn again. The dishes are identical. In the Moon frame 5 in 100,000 values differ, by less than one step of an 8-bit picture. For the full rebuild above, the other 22 original pieces were used.
- `STEP=encode` on the rebuilt pieces: 5,722 frames, as published. The sound stream is identical to the published one. The picture matches the published film with an SSIM above 0.999.
- `REMAKE=1 STEP=sound`: the narration, `cues.json`, the finished sound and the captions are identical to the originals, sample for sample.
- `REMAKE=1 STEP=data`: all 18 reconstructions and `cache/eht.npz` hold exactly the original numbers.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- piece `037` (2:28 to 2:32): the small clock under the Earth changes from one minute to the next a few frames later (at 2:28.9 it reads 03:15 UT instead of 03:16);
- pieces `036` (2:24 to 2:28) and `045` (3:00 to 3:04): brightness differences of at most 4 steps out of 255, not visible side by side.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- Nothing is missing. In three of the 60 pieces the included code does not give exactly the published picture, because they were drawn before the last small edits to `film.py`
and were not drawn again, as the change was too small to matter:

## What can differ

- The final encode has a bit-rate cap and uses several threads. x264 then gives a slightly different file each run, so the finished film's checksum will not match. Compare pictures instead.
- The published file may carry provenance information added on upload, which also changes its checksum.
- On another processor, `gas.c`, `sdf.cpp`, the 3D drawing, the reconstruction and the voice model can round differently in the last digits. Nobody would see it. The reconstruction repeats many small steps, so rounding could shift its faint blotches a little; the included results avoid that.
- `libx264` and the AAC encoder came from the machine's own builds of ffmpeg 6.1.1's libraries. Plain Ubuntu's can write slightly different bytes. That is why the published sound is included and joined unchanged.

## Not yet tested

- `setup.sh` with its apt-get line, on a freshly installed Ubuntu. The packages do install under Ubuntu's own Python 3.12, but frames were only drawn with 3.13.
- All 23 ray-traced pieces in one go, and the build on another processor (`MARCH=native`).

## Checking the physics

From `src/`: `PYTHONPATH=. ../venv/bin/python ../checks/verify.py` compares the drawn light paths with the exact integral and recalculates the sizes quoted in the film.
`../venv/bin/python ../checks/qa.py` looks for unexpected jumps between frames in `seg/`. `checks/asr.py` listens to the narration with a speech recogniser;
it needs `sherpa_onnx` 2.0.4 and its Whisper base.en model unpacked in `models/`, which `setup.sh` does not fetch.
