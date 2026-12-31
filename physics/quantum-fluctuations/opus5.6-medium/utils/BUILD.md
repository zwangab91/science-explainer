# How to rebuild "Quantum fluctuations"

No video generation model was used. Every picture is drawn by the Python and OpenGL code in `src/`, without a graphics card:
Mesa's software renderer does the drawing. The voice is the open Kokoro text-to-speech model reading `src/script.py`.
The music and effects are calculated in `src/music.py`.

## Commands

On Ubuntu 24.04, x86_64:

    ./setup.sh             # pinned tools and downloads, each file checked by SHA-256
    ./build.sh             # makes quantum-fluctuations.mp4 and quantum-fluctuations.srt
    ./test.sh film.mp4     # optional, after STEP=simulate: draws six frames and compares them with a finished film

`REMAKE=1 ./build.sh` also records the narration again, rebuilds the sound mix and recalculates the atom motion.
Without it, the recordings in `audio/` and `data/` are used.
`STEP=simulate`, `STEP=sound`, `STEP=render` or `STEP=encode` runs one step only.
Allow about 6 GB of disk.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Electric field of empty space | `phys.py efield` | `fields.npy`, `zoom.npy` | all of `phys.py`: 1 min |
| Oldest light (Planck 2018 values, CAMB and healpy) | `phys.py cmb` | `sky.npy` | |
| Growth of galaxies, 2 million particles | `phys.py nbody` | `nb_x.npy`, `nb_d.npy` | |
| Atoms in the jars (REMAKE=1) | `atoms.py` | `atoms.npz` | 16 s |
| Narration (REMAKE=1) | `tts.py`, `phr.py` | `au/*.wav`, `timing.json`, `phr.json` | whole sound step: 2 min |
| Music, effects and mix (REMAKE=1) | `music.py` | `mix.wav` | |
| Captions | `srt.py` | `subs.srt` | under 1 s |
| Pictures, 7982 frames in 35 parts, four at a time | `rnd.py r` | `seg/*.mp4` | about 25 min |
| Join, loudness, final compression | two ffmpeg commands | `../quantum-fluctuations.mp4` | about 5 min |

## The code

- `main.py`: list of scenes with their times. `scenes1.py`: box, marble, cloud, atoms. `scenes2.py`: fields, LIGO, early universe, galaxies, ending.
- `eng.py`: camera, points, lines, text, glow and film grain. `rnd.py`: draws a run of frames and hands them to ffmpeg.
- `phys.py`, `sim_util.py`: the simulations. `phys.py` prints each result beside the value theory predicts.
- `warp.py`, `t_old.json`, `p_old.json`: the scenes were first timed to an earlier recording. When lines were corrected, `warp.py` was
  added to convert film time into that earlier time. The two JSON files hold the earlier sentence times. They are data, and the build does not remake them.

## Random numbers

All are seeded, so nothing changes from run to run: `phys.py` (snapshots 0 to 11, zoom 99, sky 2015, galaxies 7), `atoms.py` (3),
`scenes1.py` (11; the 600 simulated looks use 1), `scenes2.py` (1 to 5, 8, 9, 21), `music.py` (2 and 5).

## What should match

On the same type of processor, with the pinned packages, the simulations, voice, mix, captions and drawn parts come out byte for byte the same.
On another processor, the simulations, voice model and software renderer may round differently. The galaxy simulation can then place
single particles slightly differently, but the pattern stays. The particle code is compiled for the processor it runs on.

The final compressed picture is never bit-identical, even on the same machine: see the end of this page.

## Tested

In a new, empty folder with another path, after `NO_APT=1 ./setup.sh`, on the same machine that made the film.

Six newly drawn frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 60 | 2.00 s | 0.980 | 44.2 dB |
| 450 | 15.00 s | 0.979 | 46.6 dB |
| 2490 | 83.00 s | 0.980 | 46.6 dB |
| 3930 | 131.00 s | 0.975 | 40.4 dB |
| 5300 | 176.67 s | 0.983 | 44.6 dB |
| 7050 | 235.00 s | 0.858 | 32.3 dB |

The last frame is low because of the final compression: hundreds of thousands of tiny dots do not survive it well. The part holding
that frame was drawn again and is byte for byte the original, which itself scores 0.866 against the published file.

Closer checks against the original working files:

- `STEP=simulate`: all five files are byte for byte the original. `atoms.py`: every number identical.
- `REMAKE=1 STEP=sound`: all 29 narration lines, the timings, the mix and the captions are byte for byte the original.
- Parts of 8 seconds drawn again in full, starting at frames 240, 480, 6720 and 6960, and the 4 seconds from frame 0: byte for byte the original.
- `STEP=encode`, given the original parts: the sound stream is identical to the original encode. The picture has the same 7982 frames and an average SSIM
  of 0.997 against it (lowest single frame 0.90, in grainy scenes).

The other 30 parts were not drawn again, and the apt step of `setup.sh` was not run.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The last compression step limits the bitrate, and x264 does that slightly differently on every run when it uses several threads.
  Three runs of the same command gave three different files. So the published picture cannot be repeated bit for bit. The parts it is made from can.
- The published file carries a few extra bytes added on upload, so its checksum differs from the original encode.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- The film was made with Python 3.13. If only another version is installed, `setup.sh` uses that, which was not tested.
- The ffmpeg and x264 packages on the original machine were Ubuntu's with a vendor patch suffix (see `versions.txt`). Stock Ubuntu packages were not tested.
