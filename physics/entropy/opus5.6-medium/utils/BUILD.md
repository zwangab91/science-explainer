# How to rebuild "Entropy and the Arrow of Time"

No video generation model was used. The falling and breaking egg is a physics simulation written in C++ and drawn by Blender. The atoms and
the galaxies are simulations written in Python. The JavaScript in `src/film/web/main.js` holds every scene and its timing: a script opens it in
Chrome without a window, asks for frame 0, 1, 2 and so on, and saves each picture. ffmpeg joins the pictures and the sound.
The voice is the open Kokoro text-to-speech model reading `src/film/script.json`. The music and effects are calculated in `src/film/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, about 4 GB
    bash build.sh             # makes entropy.mp4 and entropy.srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also makes the voice, the sound, the egg and gas simulations and the Blender pictures again. Without it, the recorded
ones in `audio/` and `data/` are used. `STEP=render` (or voice, gas, egg, galaxies, sound, encode) runs one step only.
Setup options: `NO_APT=1`, `NO_VOICE=1`, `NO_BLENDER=1`. The last two are enough for a normal build.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz, with nothing else running. Folders are inside `src/`.

| Step | What runs | Writes | Time |
|---|---|---|---|
| voice | `tts.py` (REMAKE=1), `srt.py` | `film/out/vo.wav`, `film/timeline.json` (start and end of every line), captions | 35 s, or 1 s without REMAKE |
| gas | `gas.py` (REMAKE=1), `pair.py`, `export.py` | `gas/*.npz`, `film/web/data/*.bin`, `film/web/pair.json` | 4 s |
| egg (REMAKE=1) | `sim.cpp`: the break, 72,068 particles | `egg/fin.bin` (124 MB) | 32 s |
| | `mesh.py`: surfaces of white, yolk and shell | `egg/m/` (583 MB) | 9 s |
| | `scene.py`: Blender, 153 pictures, 1440 x 810, 12 samples and denoising | `egg/clip/` | about 15 s a picture, 40 min |
| | `export.py 74`: arrows on egg picture 74 | `film/web/data/arrows.json` | 1 s |
| galaxies | `sim.py nbody`: gravity simulation, 2.1 million particles | `cos/nb_x.npy`, `cos/nb_d.npy` (690 MB) | 1.5 min |
| | `ren.py`: its 625 pictures | `cos/out/` | 5.5 min |
| sound (REMAKE=1) | `audio.py` (instruments in `synth.py`), then ffmpeg for gain and limiter | `film/out/mix.wav`, `mix.m4a` | 55 s |
| render | `render.mjs`, four browsers at once | `film/fr/`, 5,111 pictures | 5.5 min |
| encode | the last ffmpeg command | `entropy.mp4` | 2 min |

The backward shots of the egg are the same 153 pictures in reverse order. `src/egg/traj.py` solves the roll off the bench and the fall.

## Random numbers

All are seeded: egg cracks and particle positions 23 (`SEED`), shell surface 1, blurred lights behind the bench 4, gas 3 (100 atoms) and
93 (4 atoms, the first seed whose atoms all return to the left at a good moment), galaxies 7 and 2, arrows 1, music and effects 1.
The browser scenes use `rnd(n)` in `main.js` with fixed numbers.

## Tested

In a new, empty folder with another path (one with a space in it), after `setup.sh` with `NO_APT=1`, on the machine that made the film:

- **Whole film, `bash build.sh`:** all 5,111 frames and all 625 galaxy pictures are byte for byte the original files. Picture, sound and caption streams of
  `entropy.mp4` are identical to the published film (same MD5 of each stream: picture `26c9bd5928c341cd2e9a59febcd4743d`, sound
  `808e459aa1214ed4112225d7eeabd0a8`). The first full run differed in 14 frames, whose line style is now set in `field()` in `main.js`. Those 14 were
  drawn again and the film encoded again, not the whole film.
- **`REMAKE=1` for voice, gas and sound:** the whole narration, `timeline.json`, the mix, the final sound and the paths of all atoms are byte for byte the original.
- **Egg remade:** the simulation, all 143 surface files and the arrows are identical. Four Blender pictures (20, 60, 74, 130) were drawn again: they look the same but
  are not identical, with a PSNR of 52 to 54 dB and no pixel more than 9 of 255 levels off. That is why the original pictures are included.

`test.sh`, six frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR | Compared with the original picture |
|---|---|---|---|---|
| 48 | 2.000 s | 0.996 | 51.9 dB | identical |
| 648 | 27.000 s | 0.999 | 59.2 dB | identical |
| 1440 | 60.000 s | 0.999 | 58.1 dB | identical |
| 3072 | 128.000 s | 0.996 | 47.9 dB | identical |
| 4400 | 183.333 s | 0.987 | 45.8 dB | identical |
| 4990 | 207.917 s | 0.995 | 49.5 dB | identical |

`checks/frames.sha256` lists the checksum of every original frame. After a build, `sha256sum -c checks/frames.sha256` compares them all.
`checks/galaxy-frames.sha256` does the same for the galaxy pictures.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing.

## What can differ

- Blender's pictures vary by a hair from one run to the next, as measured above, so a film made with `REMAKE=1` will not be identical.
- `sim.cpp` is compiled with `-march=native -ffast-math`, here for an Intel Xeon (`rocketlake`). The break of an egg is chaotic, so another processor may give
  slightly different splashes. For the original one, download `egg-simulation.bin.xz` (74 MB, kept next to this archive), put it in this folder,
  and `REMAKE=1` uses it instead of running the simulation. The gas, by design, also magnifies tiny differences.
- On another processor the 3D drawing, the voice or the galaxies may differ in the last digit, which nobody would see.
- Plain Ubuntu's ffmpeg can give slightly different AAC bytes. A normal build therefore uses the published film's own sound, `audio/final-mix.m4a`.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The text needs the browser switches `--font-render-hinting=none --disable-lcd-text` in `render.mjs` and the fonts in `fonts/`. Liberation Serif is never seen, but
  without it the browser draws the arrow next to "rewinding" with a different weight.

## Not yet tested

- The apt steps of `setup.sh`, and any other type of processor.
- `REMAKE=1` for all 153 Blender pictures in one go, and starting from `egg-simulation.bin.xz`.

## Checks (optional)

- `venv/bin/python checks/check-four-atoms.py` measures how often four atoms are all on the left: 0.0589 of the time in 3,000 s, against 1/16 = 0.0625.
- `src/gas/gas.py` prints the test that reversing every speed brings all 100 atoms back to exactly where they started.
- `venv/bin/python checks/check-words.py src/film/out/vo.wav` writes down the speech with Whisper and prints the lines that differ. It needs `sherpa-onnx==2.0.4` and
  https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 unpacked in `models/`.
- `sources-and-accuracy.md` lists what was simulated, the numbers, the simplifications and the literature.
