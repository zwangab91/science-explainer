# How to rebuild "Magnets and Phase Transitions"

No video generation model was used. Every picture is calculated by the Python code in `src/`:

- The colored crowds are real simulations of the Ising model (`sims.py`, `crit2.py`), drawn by `s_sim.py`.
- The atoms, coins, cut-open nail and 3D crowd are drawn with OpenGL through moderngl (`gfx.py`, `s_atoms.py`, `s_coins.py`, `s_xray.py`, `s_three.py`).
- The nail, magnet and table are Blender pictures (`bl.py`, `nailscene.py`, `nailrun.py`, `nailend.py`). `s_nail.py` adds the torch flame, the glow and the lettering.
- `main.py` holds the order of the scenes and passes finished frames to ffmpeg.

The voice is the open Kokoro text-to-speech model. The music and effects are calculated in `mix.py`.

## Commands

On Ubuntu 24.04, x86_64:

    ./setup.sh             # pinned tools and downloads
    ./build.sh             # makes magnets-and-phase-transitions.mp4 and .srt

`REMAKE=1 ./build.sh` also records the voice again and remakes the sound, the critical-point pictures and every Blender picture.
Without it, the recordings in `audio/`, the data in `data/` and the Blender pictures in `plates/` are used.
`STEP=voice`, `sims`, `blender`, `sound`, `render` or `encode` runs one step only.

To compare a few frames with a finished film:

    for s in voice sims; do STEP=$s ./build.sh; done
    ./test.sh film.mp4

**Optional, for the closest match:** three archives, `blender-frames-1.tar` to `-3.tar`, hold the original 121 Blender pictures of
the fall and the ending. Unpack them where you unpacked this one, before `build.sh`. It keeps any picture it finds in `src/nail/`.
Do not use `REMAKE=1` with them, because it deletes them.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Code | Writes (in `src/`) | Time |
|---|---|---|---|
| voice | `tts.py` (REMAKE=1), `fin.py` | `vo.wav`, `timing.json`, `subs.srt` | 1 s, or 70 s with REMAKE=1 |
| sims | `sims.py`, `crit2.py`, `s_three.py` | `sim/` | 2.5 min, about 2 min more with REMAKE=1 |
| blender | `nailrun.py`, `nailend.py` | `nail/*.exr` | about 20 min (estimate from single pictures), 5 min more with REMAKE=1 |
| sound | `mix.py` (REMAKE=1) | `mix.wav` | 1 s, or 46 s with REMAKE=1 |
| render | `main.py`, several at once | `ch/000.mp4` to `ch/117.mp4`, 48 frames each | about 28 min (estimate from 25 pieces) |
| encode | the last ffmpeg command | `../magnets-and-phase-transitions.mp4` | 5 min |

The film has 5,649 frames, 24 per second. `timing.json` holds the start and end of every sentence. Scene times are written in the code
and were set by hand against it.

## Random numbers

Everything has a fixed seed.

- Simulations: cooling 2, heating 5 (start state 3), side-by-side pair 9 and 3, patches in the nail 3 and 2, 3D crowd 1 and 11,
  critical picture 1 and 7, then 100 and up. Cooling runs with seeds 1, 2 and 3 were made. Seed 2 is shown because it reached a single color in time.
- Pictures: fixed seeds inside each scene file. Film grain depends on the frame number.
- Sound: 0, plus fixed seeds for echo and metal sounds.

## What should match

On the same type of processor, everything except the Blender pictures and part of the final video compression came out identical (see below).
On another processor, the software OpenGL renderer, the voice model and the simulations' average pictures may differ in the last digit.
A different Mesa version may also change edge pixels slightly. `versions.txt` names the one used.

## Tested

In a new folder with another path, after `NO_APT=1 ./setup.sh`, on the same kind of machine that made the film.

Compared with the original working files:

- **Voice** (REMAKE=1): narration and `timing.json` identical. One line is a kept recording, see the end of this page.
- **Simulations:** all identical, including the critical-point and 3D pictures made again from nothing.
- **Sound mix** (REMAKE=1): identical. The finished sound and subtitle tracks have the same MD5 as the published film.
- **Pictures:** pieces 044 ("start hot") and 100 (water) were drawn again in full. Both files are byte for byte the originals.
- **Blender:** a picture made again differs from the original by about 0.00002 to 0.0004 on average, where white is about 1. In the two finished frames that
  used remade pictures (411 and 5476), no pixel was off by more than 2 steps out of 255.
- **Encode**, given the original pieces: 4,643 of 5,649 compressed frames identical, see the end of this page.

Frames drawn in the new folder against the published mp4, which is compressed, so 1.0 is not expected:

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 48 | 2.000 s | 0.977 | 46.0 dB |
| 288 | 12.000 s | 0.977 | 46.0 dB |
| 411 | 17.125 s | 0.976 | 45.9 dB |
| 1000 | 41.667 s | 0.973 | 41.8 dB |
| 1500 | 62.500 s | 0.976 | 42.3 dB |
| 2160 | 90.000 s | 0.771 | 27.6 dB |
| 2600 | 108.333 s | 0.964 | 41.3 dB |
| 2976 | 124.000 s | 0.982 | 41.7 dB |
| 3150 | 131.250 s | 0.975 | 31.4 dB |
| 3500 | 145.833 s | 0.972 | 45.5 dB |
| 3700 | 154.167 s | 0.969 | 41.7 dB |
| 4200 | 175.000 s | 0.990 | 42.9 dB |
| 4850 | 202.083 s | 0.973 | 42.9 dB |
| 5025 | 209.375 s | 0.992 | 43.9 dB |
| 5280 | 220.000 s | 0.983 | 44.1 dB |
| 5476 | 228.167 s | 0.976 | 45.9 dB |
| 5580 | 232.500 s | 0.977 | 46.1 dB |

Frame 2160 scores low because it is flickering static, which video compression cannot keep exactly. The new frame is identical, pixel for pixel,
to the one the original code draws. So are frames 48, 288, 1000, 1500, 2976, 4850, 5025 and 5580.

The whole film was not drawn again from start to finish. The apt part of `setup.sh` was not run, nor was a complete `REMAKE=1` of the
`sims` and `blender` steps in one go: their commands were run one by one, with sample pictures for the fall and the ending.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- **One narration line.** "So it's a tug of war: agreement, versus noise." (1:15) was recorded again during editing, and its exact input to the voice model
  was not kept. Several hundred variants were tried without a match. `tts.py` uses the recording `audio/line-m5.flac`.
- **Coin clicks.** `data/flips.npz` lists 813 coin flips that get a click in the sound mix. The script that picked them from the simulated flips
  was not kept, so the list is shipped as data. The pictures do not use it.
- **Place of the critical zoom.** `data/crc.txt` (2620 2060) is where the zoom starts in the critical picture. No script for this choice was kept.
- **Final compression.** x264 with a bitrate limit and several threads is not fully repeatable. With the same input, 1,006 frames in
  the busiest passages were compressed slightly differently from the published file.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.

## Checking the physics

After the `sims` step, in `src/`: `PYTHONPATH=. ../venv/bin/python ../checks/verify.py` compares the simulations with the exact
Onsager and Yang results. `../venv/bin/python ../checks/nailphys.py` estimates how strongly a magnet pulls the nail at several distances.
