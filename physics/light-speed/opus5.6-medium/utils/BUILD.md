# How to rebuild "Moving at the Speed of Light"

No video generation model was used. Every picture is calculated by the Python code in `src/render.py` and the C++ code in `src/fx.cpp`:
the sky is drawn from a catalog of real stars, moved, recolored and brightened by the formulas of special relativity, and the city street is traced
ray by ray with the travel time of light included. The cockpit, the ship and the astronaut are 3D models built by scripts in Blender and
rendered once as still pictures. The voice is the open Kokoro text-to-speech model reading `src/script.py`. The music and effects are
calculated in `src/music.py`. ffmpeg turns the frames into a film.

## Commands

On Ubuntu 24.04, x86_64:

    ./setup.sh             # pinned tools and downloads, each data file checked by SHA-256
    ./build.sh             # makes light-speed.mp4 and light-speed.srt
    ./test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 ./build.sh` also renders the Blender stills, records the narration and composes the sound again. Without it, the files in `data/` and
`audio/` are used. `STEP=prepare`, `blender`, `sound`, `render` or `encode` runs one step only.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Command inside build.sh | Writes (in `out/`) | Time |
|---|---|---|---|
| prepare | `g++`, then `prep.py` | `../src/fx.so`; `lut.npy` (temperature to color), `stars.npy`, `glow.npy`, `mw0.npy` (Milky Way and dust map), `names.json` | 5 s |
| blender (REMAKE=1) | `cockpit.py 2112 140`, `sprites.py ship`, `sprites.py astro 0 37` | `cp_*.exr`, `ship.png`, `astro_*.png` | 7.5 min |
| sound (REMAKE=1) | `tts.py`, `music.py`, `card.py` | `vo.wav`, `cues.json`, `mix.wav`, `card.wav`, `full.wav` | about 4 min |
| title card and captions | `card.py`, `srt.py` | `card.mp4` (108 frames), `../light-speed.srt` | under 1 min |
| render | `render.py seq A B file`, four at a time | `ch/00000.mp4` to `ch/08280.mp4`, 90 frames each | about 30 min (estimated from 7 pieces in 2 min 14 s) |
| encode | the ffmpeg commands at the end | `../light-speed.mp4` | about 8 min |

A frame of the finished film with number N (from 0, 30 per second) is title card frame N when N is below 108, and otherwise frame N - 108 of `render.py`.
All scene times in `render.py` come from `cues.json`, the start and end of each spoken sentence.

## Random numbers

All are seeded, so nothing changes from run to run: `prep.py` (3, texture of the Milky Way glow), `render.py` (fixed numbers for rain, buildings and background stars; the frame
number for film grain and city sampling), `cockpit.py` (4, lamps on the dashboard), `music.py` (0). The city ray tracer uses a fixed hash of pixel and sample number.

## What should match

On the same type of processor, everything except the Blender stills came out identical, as tested below. `fx.cpp` is compiled with `-march=native -ffast-math`,
so another processor can round differently, and so may the voice model. Nobody would see it. Blender's own renders differ in the last digit from run to run or machine to machine;
that is why the original stills are included.

## Tested

In a new, empty folder with another path, after `setup.sh` (with `NO_APT=1`), on the same type of machine that made the film.

Six frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 54 | 1.800 s | 0.979 | 45.4 dB |
| 1500 | 50.000 s | 0.986 | 46.9 dB |
| 3200 | 106.667 s | 0.976 | 42.1 dB |
| 4800 | 160.000 s | 0.986 | 46.4 dB |
| 6500 | 216.667 s | 0.987 | 47.4 dB |
| 8000 | 266.667 s | 0.983 | 45.6 dB |

Closer checks against the original working files:

- Eight of the 93 pieces were drawn again in full (01980, 02070, 02160, 02970, 03240, 03690, 04770, 06480). Each file is byte for byte the original.
- 464 frames, five from nearly every piece, were drawn again and compared with the original pieces to look for local differences (a missing label, a moved line). None were left after the fix described at the end of this page.
- `prepare`: all five data files and the compiled `fx.so` are byte for byte the original.
- `REMAKE=1 STEP=sound`: the whole narration, `cues.json`, the mix, the title card, its sound and the captions are byte for byte the original.
- `REMAKE=1 STEP=blender`: 21 of the 37 astronaut pictures are identical, and the other 16 differ by at most 1 step out of 255. The ship differs by at most 13 steps in any pixel. The cockpit differs slightly too: at most 0.04 and 0.005 in two of the lightings, and up to 3.1 (linear light) at the worst point of the third.
- `STEP=encode`, given the original pieces: picture and sound streams identical to the published film (same MD5 of both streams).

The whole film was not drawn again from start to finish, and the apt steps and the automatic download of Python 3.13 in `setup.sh` were not run.

## Known gaps

What is really missing:

- After the pieces at 1:12 to 1:17 were drawn, a rule in `render.py` that hides labels low in the window was tightened, and those pieces were not drawn again. So the published film shows the word
  "Scorpion" there, just below the window. The rule as first written was not kept. `labels()` now has an exception for these frames (render frames 2070 to 2249), which gives the published picture exactly.

## What can differ, and notes

- The published file carries extra information added on upload, so compare pictures and sound, not file checksums.
- The exact options once typed for the Blender stills were read back from the files (2112 pixels wide, 140 samples), not from a record.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- The film was made with rebuilt packages of Pillow (13.0.0.post1), certifi, the ffmpeg libraries and libx264, which are not public. `setup.sh` installs the public Pillow, and frames drawn with it are identical. The public
  ffmpeg and libx264 of Ubuntu 24.04 (the same version numbers) were not tested, so the encoded file may differ in its bytes.

## Checking the physics

After `STEP=prepare`: `venv/bin/python checks/test_physics.py` compares the drawing code with separate calculations (star positions, brightness, colors, the city's light travel times, the clock values). `checks/sens.py` repeats the
dust result for other dust temperatures. `src/phys.py` holds the brightness calculations for stars, dust and the afterglow of the Big Bang.
