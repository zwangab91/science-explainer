# How to rebuild "The Big Bang's Afterglow"

No video generation model was used. Most pictures are drawn by the JavaScript in `src/web0/`. A script opens the page in Chrome without
a window, asks for frame 0, 1, 2 and so on, and saves each picture. The galaxy pictures come from a gravity simulation written in
Python (`src/sim/nb.py`) and drawn by `src/nbr.py`. The voice is the open Kokoro text-to-speech model. The music, effects and hiss
are calculated in `src/audio.py`.

| File in `src/web0/` | Scenes |
|---|---|
| `s_horn.js` | the horn antenna, pigeons, New York skyline, night map, glowing sky, ending |
| `s_gas.js` | the universe run backward, the glowing gas, galaxies growing |
| `s_micro.js` | electrons, protons and light |
| `s_shell.js` | the rings of light reaching us, and the map from the antenna to Princeton |
| `s_data.js` | the stretching wave, COBE and its data, the Planck map |
| `s_hand.js` | the hand |
| `cosmo.js`, `util.js`, `main.js`, `render.mjs` | expansion history and colors, helpers, the shot list, the frame saver |

## Commands

On Ubuntu 24.04, x86_64, with node 22 installed:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes cmb-afterglow.mp4 and cmb-afterglow.srt
    bash test.sh film.mp4     # optional: draws seven frames and compares them with a finished film
                              # (first run STEP=prepare and STEP=sim of build.sh)

`REMAKE=1 bash build.sh` also records the narration again, rebuilds the sound and remakes the pigeons. Without it, the recorded mix in
`audio/` is used. `STEP=sim bash build.sh` runs one step only. The build needs about 4 GB of disk.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.6 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| sound (REMAKE=1) | `tts.py`, `patch8.py`, `patch5.py`, `audio.py`, then ffmpeg loudnorm | `out/vo.wav`, `timeline.json`, `out/mix.wav`, `out/final.wav` | under 4 min |
| captions | `srt.py` | `out/film.srt` | under 1 s |
| prepare | `cube.py` (and `pigeon.py`) | `web0/tex/cmb/`, `web0/tex/pig*` | under 1 min |
| sim | `sim/nb.py`: 4.1 million particles, 100 steps | `sim/nb_x.npy`, `sim/nb_d.npy` (1.3 GB) | 3 min |
| gas | `nbr.py rew` and `nbr.py web`, three at a time | `web0/seq/` (784 pictures) | about 15 min |
| render | `render.mjs`, four at a time | `fr/` (7,272 pictures) | about 25 min |
| encode | the last ffmpeg command | `../cmb-afterglow.mp4` | 6 to 7 min |

Two lines of narration were reworded after the first recording. `script-first.json` is the first text. `patch8.py` and `patch5.py` record
the new wording and set it into the same gaps, so that no other timing moves. `script.json` is the final text.

## Random numbers

All are seeded. Simulation: numpy generator, seed 7. Galaxies and picture grain in `nbr.py`: seeds 4 and 9. Sound: seed 1. Pigeon
colors: seed 1. In the JavaScript, `rng(n)` in `util.js` is called with fixed numbers.

## Tested

In a new, empty folder with a space in its path, after `setup.sh` (with `NO_APT=1`), on the kind of machine that made the film.

Seven frames against the finished mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR | Against the original picture, before compression |
|---|---|---|---|---|
| 90 | 3.000 s | 0.981 | 45.2 dB | same file, byte for byte |
| 1470 | 49.000 s | 0.981 | 46.1 dB | same file, byte for byte |
| 2010 | 67.000 s | 0.970 | 38.6 dB | same scene, different grain |
| 3000 | 100.000 s | 0.980 | 46.3 dB | same file, byte for byte |
| 5580 | 186.000 s | 0.999 | 56.6 dB | same file, byte for byte |
| 6120 | 204.000 s | 0.907 | 37.2 dB | same scene, different grain |
| 6870 | 229.000 s | 0.967 | 40.9 dB | same file, byte for byte |

- `REMAKE=1`: narration, timings, mix, final sound, captions and pigeons are all byte for byte the original.
- Prepare and sim: the six map faces and both simulation files are byte for byte the original.
- Gas, render and encode were each run through `build.sh` on a short stretch (six gas pictures, 30 frames).

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. All code and inputs used by the final cut are here or fetched by `setup.sh`.

## What can differ

- **Grain in the galaxy scenes** (about 0:57 to 1:12 and 3:19 to 3:31, and the faint background of the wave scene). `nbr.py` adds a very fine random
  grain, drawn in sequence, so it depends on which pictures one process has made before. The original was made in several runs. Galaxies and gas are the
  same: after a slight blur the two versions differ by about 0.2 levels out of 255 on average. This is why frames 2010 and 6120 score lower.
- **The encoded file.** x264 with a bit-rate cap and several threads gives a slightly different file each run. The published file may also carry
  provenance information added on upload. Compare pictures and sound, not checksums.
- **Another processor.** The browser's software drawing, the voice model and the simulation may round differently in the last digit.
- **The browser.** The film was drawn with a repackaged Chrome Headless Shell 159.0.8154.112 started with `--use-angle=swiftshader`. The stock download gives
  the same pictures only without that switch, which is how `render.mjs` starts it here.
- **Pillow.** The film used a local build of Pillow 13.0.0. The public 13.0.0 gives the same map faces.

## Not yet tested

- The whole film from start to finish in one go, and the apt steps of `setup.sh`.

## Checking the physics

From `src/`: `../venv/bin/python rigor/verify.py` works out the age, temperature, stretch, clearing of the fog, photon counts and the fit to the COBE data
(it rewrites `rigor/bb.json` and `rigor/recomb.json`). `rigor/results.txt` holds the original output. `../venv/bin/python flick.py` looks for flicker in `fr/`.
Sources and simplifications are in `docs/sources-and-accuracy.md`.
