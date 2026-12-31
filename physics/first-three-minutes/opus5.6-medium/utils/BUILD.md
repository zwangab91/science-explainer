# How to rebuild "The First Three Minutes"

No video generation model was used. Every picture is drawn by the Python code in `src/`. `film.py` holds the scenes and their timing,
`core.py` the lit balls and the glowing fog, and `eng.py` the camera, glow, lines and lettering. They draw with OpenGL on the
processor, so no graphics card is needed. The glass of water is three still pictures made in Blender by `glass/glass.py`.
The voice is the open Kokoro text-to-speech model reading `lines.py`. The music and effects are calculated in `audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh                                   # pinned tools and downloads, each file checked by SHA-256
    bash build.sh                                   # makes "The First Three Minutes.mp4" and ".srt"
    bash test.sh "The First Three Minutes.mp4"      # optional: draws eight frames and compares them with a finished film

- `REMAKE=1 bash build.sh` also does the physics, the particle motion, the voice and the sound again. Without it, the saved results are used.
- `BLENDER=1 bash setup.sh`, then `BLENDER=1 bash build.sh`, also draws the three glass pictures again.
- `STEP=prepare`, `STEP=render` or `STEP=encode` runs one step only. `WORKERS=8` draws eight pieces at once (default 4).

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz. Files are in `src/` unless another place is given.

| Step | Command inside build.sh | Writes | Time |
|---|---|---|---|
| Glass pictures (BLENDER=1) | `glass/glass.py`, three times | `glass/wide.jpg`, `low.jpg`, `x4.jpg` | about 15 min |
| Voice (REMAKE=1) | `vo.py` | `audio/vo.wav`, `cues.json` (start and end of every sentence) | this and the next four rows: 2 min together |
| Nuclear reactions (REMAKE=1) | `phys/bbn.py` | `phys/bbn.json`, `phys/therm.npz` | |
| Particle motion (REMAKE=1) | `sim.py A`, `sim.py B` | `cache/A.npz` (quarks), `cache/B.npz` (160 protons and neutrons) | |
| Flash times (REMAKE=1) | `flash_times.py` | `film_times.py` | |
| Music and mix (REMAKE=1) | `audio.py` | `audio/mix.wav` | |
| Captions | `srt.py` | `The First Three Minutes.srt` | under 1 s |
| Pictures | `seg.py 0` to `seg.py 31` | `seg/000.mp4` to `031.mp4`, 240 frames each | about 15 min |
| Join and encode | the last two ffmpeg commands | `master.mp4`, then the finished film | about 4.5 min |

The film time is turned into a time since the Big Bang in `clock.py`, and the on-screen temperature comes from the calculation in `bbn.py`.
In the helium scene, the number of free neutrons and the moment each helium nucleus forms follow that calculation too. How the balls
move toward one another is staged.

## Random numbers

All are seeded, so nothing changes from run to run. `film.py` uses numpy generators with fixed seeds (11 for most scenes, others for single
objects), `sim.py` seed 3, `audio.py` seed 8, `glass.py` seed 5 for the distant lights. `sim.py A` and `sim.py B` must be run as two separate
commands, as in `build.sh`, because each starts the generator afresh. The voice gave the same result each time.

## Tested

On 31 December 2026, in a new folder with another path (with a space in it), after `setup.sh` with `NO_APT=1`, on the same type of machine that made the film.

Eight frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 60 | 2.0 s | 0.979 | 46.1 dB |
| 630 | 21.0 s | 0.979 | 44.5 dB |
| 1500 | 50.0 s | 0.977 | 44.8 dB |
| 2400 | 80.0 s | 0.979 | 45.5 dB |
| 3150 | 105.0 s | 0.980 | 46.0 dB |
| 3990 | 133.0 s | 0.977 | 44.6 dB |
| 4650 | 155.0 s | 0.979 | 45.9 dB |
| 5460 | 182.0 s | 0.980 | 46.4 dB |

Closer checks against the original working files:

- Eight of the 32 pieces (002, 005, 007, 009, 010, 017, 020, 027: 1,920 frames) were drawn again in full. Each file is byte for byte the original.
- Every piece was also sampled at two or three frames (95 in all) with the final code: 93 are at 39 dB or better. The other two, at 87.2 s and 220.3 s,
  give 33 and 32 dB. Both show thousands of tiny dots, which compress poorly, and both lie in pieces that came out byte for byte the same.
- `REMAKE=1 STEP=prepare`: the whole narration, sentence times, nuclear calculation, both particle motions, flash times, captions and the sound mix
  are all identical to the original, sample for sample.
- `STEP=encode`, given the original pieces: picture and sound streams identical to the published film (same MD5 of both streams).
  The AAC sound made afresh from the mix is identical as well.
- `BLENDER=1`: the long-lens glass picture (`x4.jpg`) was drawn again with the pinned Blender. It is not bit for bit the same, but no pixel value differs by more than 6 out of 255 (56 dB).
- `setup.sh` was also run from nothing with every download, on the path that fetches its own Python (3.13.14 instead of the original 3.13.18).
  With it, the narration and its timings were remade and are identical, and piece 028 is byte for byte the original.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing. All code, data and settings used for the final cut are here.

## What can differ

- The glass pictures, if drawn again, differ by an invisible amount (see above). The original ones are included and used by default.
- The 3D drawing uses Mesa's software renderer (llvmpipe). The film was made with Mesa 25.2.8 and LLVM 20.1.2, from Ubuntu 24.04's updates.
  A later Mesa, or another type of processor, may change a pixel value in the last digit.
- The film was made with Python 3.13.18. `setup.sh` uses your Python if it is 3.13, and otherwise fetches 3.13.14, which gave the same results.
- The voice model and the number libraries can also round differently on another processor.
- Ubuntu's own ffmpeg may write slightly different AAC bytes. Without `REMAKE=1` the film's original compressed sound is used, so it stays the same.
- x264 is told to use 6 threads, the number it chose by itself on the original machine. Another number changes the file slightly.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.

## Not yet tested

- A full run of all 32 pieces in one go from this package. The same command was run for nine of them.
- The apt step of `setup.sh`, and the whole package on another machine or processor.
- Drawing `wide.jpg` and `low.jpg` again. The same script and settings made `x4.jpg`.

## Checking the physics

- `src/phys/bbn.py` solves the expansion, the electron-positron annihilation, the neutron-proton conversion and the nuclear reactions, and prints
  the helium share (24.5%), heavy hydrogen and lithium.
- `venv/bin/python checks/check-numbers.py` works out the matter-antimatter excess, the size of today's visible universe at one second and other figures in the narration.
- `checks/check-voice.py` lets an open speech recogniser listen to the narration (how to install it is written in the file).
- `checks/sources-and-accuracy.md` lists the sources and the simplifications.
