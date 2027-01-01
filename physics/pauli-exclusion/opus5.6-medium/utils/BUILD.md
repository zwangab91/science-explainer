# How to rebuild "The Pauli Exclusion Principle"

No video generation model was used. Every picture is calculated by the Python and C++ code in `src/`: `scenes.py` holds the scenes and
their timing, `ring.cpp` is a small ray tracer for the gold ring, `atoms.py` solves the quantum mechanics of the atoms, and `gfx.py` draws
the electron clouds and the lettering. The pictures go to ffmpeg. The voice is the open Kokoro text-to-speech model reading `src/script.py`.
The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked
    bash build.sh             # makes pauli-exclusion.mp4 and pauli-exclusion.srt
    bash test.sh film.mp4     # optional: draws seven frames and compares them with a finished film

`REMAKE=1 bash build.sh` also recalculates the atoms, records the narration again and rebuilds the sound. Without it, the included results are used.
`STEP=atoms`, `sound`, `render` or `encode` runs one step only. `SEGS="40 110" STEP=render bash build.sh` draws only those two-second pieces.
Finished pieces are kept in `src/cache/seg`, so a stopped build goes on where it was. Allow about 7 GB of disk.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Ring renderer | `g++` in `setup.sh` | `ring.so` | seconds |
| Atoms (REMAKE=1) | `pre.py` | `atoms.npz`: electron clouds of elements 1 to 86 with the exclusion rule, and with it switched off | 20 s |
| Voice (REMAKE=1) | `mkvo.py` | `vo/*.wav`, and `vo/cues.json`, the time of every line | about 2 min with the next step |
| Music, effects, mix (REMAKE=1) | `audio.py` | `cache/mix.wav` | 40 s |
| Captions | `srt.py` | `out/film.srt` | under 1 s |
| Pictures | `render.py`, four pieces at a time | `cache/seg/000.mp4` to `138.mp4` | about 1 hour |
| Join, and loudness to -15 LUFS | `assemble.py` | `out/film.mp4`, 1.7 GB | about 20 s |
| Final encode | the last ffmpeg command | `../pauli-exclusion.mp4`, 305 MB | about 5 min |

## Order and patches

The scenes are timed from `vo/cues.json`, so the voice comes before the sound and the pictures.

One line of narration was corrected after the first cut; this folder gives the corrected film directly. While the film was first being
drawn, the outer edge of the soft glows was improved (`splat_a` became `splat_b` in `gfx.py`), and pieces that were already finished were
kept. The code therefore holds both versions, and `LATER` in `scenes.py` lists the pieces that use the newer one (10 to 17, and 135 to 138).

## Random numbers

All are seeded. Film grain uses the frame number, and so do the rays of the ring renderer. Dust, sparks and stars come from the fixed hash `h01`. The
sketched X-ray graph uses seed 4, and the music and effects seed 5. The voice gave the same result each time.

## Tested

In a new folder whose path contains a space, on the same type of machine that made the film:

- **All 139 pieces drawn again: every file is byte for byte the original.**
- `REMAKE=1`: the atoms, all 33 narration lines, the line times, the sound mix, the compressed sound and the captions are identical to the originals.
- Join and encode: the sound stream is identical to the published film (same MD5). The pictures differ by the encoder only: 47.4 dB average
  over the whole film, 42.9 dB for the worst frame.

`test.sh` against the published mp4:

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 240 | 10.000 s | 0.974 | 44.9 dB |
| 660 | 27.500 s | 0.944 | 42.2 dB |
| 1800 | 75.000 s | 0.944 | 42.3 dB |
| 3000 | 125.000 s | 0.947 | 42.1 dB |
| 4080 | 170.000 s | 0.950 | 42.0 dB |
| 5400 | 225.000 s | 0.950 | 42.2 dB |
| 6480 | 270.000 s | 0.953 | 42.5 dB |

SSIM is a little low because the drawn frames carry fine film grain, and the final compression removes part of it.

## What can differ

- The final encode has a bit-rate cap and uses several threads, so x264 writes a slightly different file each run. The pieces before it do not change.
- `ring.cpp` is compiled with `-march=native`, and numba and the denoiser also adapt to the processor (here Intel Sapphire Rapids). On another
  processor the last digits can differ, which nobody would see.
- Another build of ffmpeg can compress the sound a hair differently. The published film's own sound stream is therefore included and used unless `REMAKE=1`.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None.

## Not yet tested

- A rebuild on a second machine or on another processor.
- `setup.sh` with its `apt-get` step (it was run with `NO_APT=1`), and Python 3.12, which Ubuntu 24.04 installs. The film was made with Python 3.13.18.
  All pinned packages are published for 3.12 as well.

## Checking the physics

`cd src && ../venv/bin/python atoms.py` compares the atom solver with published energies for hydrogen, helium, neon and argon. `pre.py` prints the size of each
atom with the rule on and off, the energy released by 5 grams of gold (at least 1.8 tons of TNT, counting each atom on its own), the
pressure of the electrons in gold, and the size of a dead Sun.
