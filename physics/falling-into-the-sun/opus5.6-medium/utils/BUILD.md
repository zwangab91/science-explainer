# How to rebuild "What If You Fell Into the Sun?"

No video generation model was used. Every picture is calculated by the Python and shader (GLSL) code in `src/` and drawn on the processor, no
graphics card needed. For each frame the code works out the colour of every pixel, then passes the picture to ffmpeg. Below and near the
Sun's surface it adds up the light along each line of sight through a published model of the Sun (Model S). The voice is the open Kokoro
text-to-speech model reading the script in `src/vo.py`. The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes falling-into-the-sun.mp4 and falling-into-the-sun.srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also recalculates the solar table, records the narration again and rebuilds the sound. Without it, the published
film's own sound in `audio/` is joined. `STEP=sound`, `prepare`, `render` or `encode` runs one step only. `JOBS=8` draws eight pieces at once.
A stopped render can be started again: finished pieces are kept.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Voice (REMAKE=1) | `vo.py` | `audio/vo.wav`, `cues.json` (start of every sentence) | the whole sound step takes a few minutes |
| Music and mix (REMAKE=1) | `audio.py`, then ffmpeg for gain and limiter | `audio/mix.wav`, `audio/final.wav`, `audio/final.m4a` | |
| Captions | `srt.py` | `film.srt` | under 1 s |
| Solar model (REMAKE=1) | `phys.py` | `model.npz`, and prints the numbers quoted in the film | seconds |
| The Sun's boiling surface | `gran.py` | `cache/gran.npy`, 200 MB | under 1 min |
| Pictures, first cut | `seg.py`, 31 pieces of 8 s, four at a time | `seg/000.mp4` to `030.mp4` | about 1 hour, an estimate from the original run. Close-ups of the surface are slowest |
| Pictures, redrawn parts | `rng.py`, 11 pieces | `seg2/` | about 10 min |
| Cut and join | `asm3.py`, then the last ffmpeg command | `seg3/`, `list.txt`, `../falling-into-the-sun.mp4` | about 1 min |

## What is in src

`film.py` holds the scenes and their timing. `sunsh.py` draws the Sun, `body.py` the astronaut, hand, gold bar and probe, `sets.py` the cut-open
Sun, the core, the Earth, the neutrino detector and the sunrise, `eng.py` glow, lines and lettering, `tables.py` the solar tables. `mc.py` is
an independent check of the light's zigzag time: `cd src && ../venv/bin/python mc.py`.

## Why there are two versions of the scene file

The film was first finished at 4:07. A fact-check then found that at this speed even the Sun's thin gas would crush you. Two sentences were
rewritten and two added, the scene was redrawn, and three labels were corrected. Everything later moves back by exactly 176 frames.
`build.sh` repeats this and gives the corrected film (4:13) directly:

| Frames in the film (30 per second) | Drawn with |
|---|---|
| 0 to 1858 | `film_first.py`, `cues_first.json`, same numbers |
| 1859 to 2264, inside the glowing gas, the push of the gas, drag switched off | `film.py`, `cues.json` |
| 2265 to 2597 | first files, 176 lower |
| 2598 to 2702, hand, label "gas drag switched off" | `film.py`, `cues.json` |
| 2703 to 3372 | first files, 176 lower |
| 3373 to 3812, floating, label "gas drag back on" | `film.py`, `cues.json` |
| 3813 to 6738 | first files, 176 lower |
| 6739 to 7001, neutrino detector, label "50,000 tons of water" | `film.py`, `cues.json` |
| 7002 to 7587 | first files, 176 lower |

`cues_first.json` is data and is not remade by the build. The first files also draw about 35 seconds that are then cut out. That is on purpose: it keeps
the compression of the neighbouring frames the same.

## Random numbers

All are seeded, so nothing changes from run to run. Pictures: numpy generators with fixed seeds in `sunsh.py` (0), `gran.py` (1 to 11) and
`film.py` (4, 5, 6, 8, 9, 11, 17, 21); the zigzag path uses the first seed from 0 up that gives a suitable path. Film grain depends only on the frame number.
Sound: seed 8. The voice gave the same result each time.

## Tested

In a new, empty folder with a space in its path, after `setup.sh` (with `NO_APT=1`), on the machine that made the film.

Six frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 300 | 10.00 s | 0.980 | 46.9 dB |
| 1200 | 40.00 s | 0.982 | 47.3 dB |
| 2130 | 71.00 s | 0.982 | 47.1 dB |
| 2650 | 88.33 s | 0.982 | 47.5 dB |
| 4500 | 150.00 s | 0.980 | 46.9 dB |
| 6900 | 230.00 s | 0.981 | 41.2 dB |

Closer checks against the original working files:

- 26 of the 42 drawn pieces were drawn again in full: numbers 001, 002, 008, 011, 012, 016, 019 to 025, 028 and 030, and all 11 redrawn parts.
  Each file is byte for byte the original.
- `REMAKE=1`: the whole narration (`audio/vo.wav`), `cues.json`, the captions and the final sound before compression are byte for byte the originals, and
  the compressed sound is identical to the published film's. The solar table has the same numbers.
- The boiling surface (`gran.npy`) and the zigzag path are byte for byte the originals.
- `STEP=encode`, given the original pieces: picture and sound streams identical to the published film (same MD5 of both streams).

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. Every file and command that made the final cut is here or is fetched by `setup.sh`.

## What can differ

- Another processor, Mesa version or LLVM version may round differently when drawing, which would change some pixels by one step. `gran.py` uses fast
  arithmetic on several cores and may also differ in the last digit.
- The machine that made the film carries its own builds of the ffmpeg 6.1.1 libraries and of x264. On plain Ubuntu the same commands may give slightly
  different bytes at the same quality. That is why the published sound is included ready compressed.
- The film was made with Python 3.13. The pinned packages also exist for the Python 3.12 of Ubuntu 24.04. Pillow was a local build, 13.0.0.post1; the
  tests above used the public 13.0.0.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.

## Not yet tested

- The apt line of `setup.sh`, and the build on another machine or with Python 3.12.
- The other 16 pieces of the first cut (000, 003 to 007, 009, 010, 013 to 015, 017, 018, 026, 027, 029) were not drawn again in full.
