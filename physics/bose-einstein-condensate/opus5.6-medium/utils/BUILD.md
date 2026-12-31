# How to rebuild "Bose–Einstein Condensate"

No video or image generation model was used. Every picture is calculated by the code in `src/`. Shots of the laboratory, the coins
and the paper come from a small ray tracer written for this film (`pt.cpp`), cleaned of noise with Open Image Denoise. Waves,
hills and spikes are drawn with OpenGL in software (Mesa llvmpipe), so no graphics card is needed.
The voice is the open Kokoro text-to-speech model reading `src/script.py`. Music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes bose-einstein-condensate.mp4 and .srt (4 min 49 s, 1920x1080, 24 frames a second)
    bash test.sh film.mp4     # optional: draws eight frames and compares them with a finished film

`REMAKE=1 bash build.sh` also records the narration again and repeats every simulation. Without it, the recording in `audio/` and
the saved results in `data/` are used. `STEP=render bash build.sh` runs one step only. The top of `build.sh` lists all options.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz (family 6, model 207).

| Step | Program | Writes (in `src/`) | Time |
|---|---|---|---|
| prepare | copies `data/` | `cache/` | seconds |
| voice | ffmpeg unpacks the recording. With REMAKE=1: `vo.py`, voice af_heart, speed 0.96, with the pronunciation of a few names corrected | `audio/vo.wav`, `cues.json` (start and end of every sentence) | seconds, REMAKE about 2 min |
| simulate | `gp.py both`, `gp.py one`: two sodium condensates meet, Gross-Pitaevskii equation | `cache/gp_both.npz`, `cache/gp_one.npz` (144 MB each, so not included) | 2 min 40 s |
| simulate, REMAKE=1 only | `phys.py`: rubidium cloud released from its trap. `evap.py`: cooling by evaporation, 5,000 atoms with collisions (`evap_rim.py` holds the height of the rim) | `cache/tof.npy`, `cache/evap.npz` | under 1 min |
| sound | `audio.py`, then `srt.py` for the captions | `audio/mix.wav`, `out/film.srt` | 45 s |
| render | `seg.py K 6933` draws piece K: 48 frames, 2 seconds. 145 pieces, four at a time, in a fixed shuffled order. `film.py` holds all scenes | `seg/000.mp4` to `seg/144.mp4` | about 95 min |
| encode | one ffmpeg command joins the pieces, adds the sound (+4.82 dB and a limiter, about -14.5 LUFS) and compresses | `../bose-einstein-condensate.mp4` | about 5 min |

Other files: `eng.py` (text, glow, film grain), `gl3.py` (surfaces and wave packets), `ptlib.py` (Python side of the ray tracer, coin faces),
`oid.py` (denoiser), `lab.py` (laboratory), `coins.py` (coin toss). `still.py` and `sheet.sh` make preview stills. `asr.py` was used to
check the narration by speech recognition. The film does not need these last three.

The render can be stopped and started again: finished pieces are kept.

## Random numbers

All are seeded, so nothing changes from run to run.

- Ray tracer noise: the frame number.
- Pictures: numpy generators with fixed seeds in `film.py` (3 to 9, 21, 50 and up, 100 and up), `lab.py` (4) and `phys.py` (11).
- Cooling simulation: seed 1. Sound: seed 8. The condensate simulation uses no random numbers.
- Resting coins: a picture in which every coin lies still is drawn once and reused. In the first run, four processes shared the work, so
  which frame drew it was partly chance. Those 307 frame numbers were recovered from the working files and are kept in
  `src/coin_seeds.json`, so the build gives the original pictures in any order.

## What can differ

- **Processor.** `pt.cpp` is compiled with `-march=native -ffast-math` for your processor, and the denoiser, the voice model and
  llvmpipe also choose their arithmetic by processor. On another type of processor expect differences in the last digit, which nobody would see.
- **The finished file.** The last encode has a bit-rate cap and uses several threads, so it gives a slightly different file each time. The
  pictures going into it and the sound do not change. Compare pictures and sound, not checksums. The published file may also carry
  provenance information added on upload.
- **Packages.** The film was made with Pillow 13.0.0.post1 and a rebuilt x264 (0.164.3108), both from the machine it was made on. `setup.sh` installs the
  public Pillow 13.0.0, which gave identical pictures (see below). Ubuntu's own x264 is the same version, but was not tried.

## Tested

On 31 December 2026, in a new, empty folder with another path (with spaces in it), after `setup.sh` with `NO_APT=1`, on the same type of processor that made the film.

**Whole pieces.** 12 of the 145 two-second pieces were drawn again: 6, 12, 24, 53, 62, 67, 80, 92, 101, 116, 129 and 143. They cover the laboratory, single waves, coins, counting,
the cooling sea, the 1995 spikes and the stripes. All 12 files are byte for byte the original.

**Eight frames against the published mp4** (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 288 | 12.00 s | 0.979 | 45.7 dB |
| 912 | 38.00 s | 0.982 | 46.9 dB |
| 1704 | 71.00 s | 0.976 | 42.9 dB |
| 2568 | 107.00 s | 0.979 | 46.4 dB |
| 3400 | 141.67 s | 0.976 | 43.7 dB |
| 4416 | 184.00 s | 0.953 | 38.4 dB |
| 5160 | 215.00 s | 0.978 | 45.0 dB |
| 6168 | 257.00 s | 0.981 | 46.3 dB |

Frame 4416 scores lower because thousands of moving grains are hard to compress. It belongs to piece 92, which is identical to the original.

**Voice, simulations, sound.** `vo.py` remade the whole narration (89 sentences) and `cues.json`: identical. `gp.py` both ways, `phys.py`, `evap.py` and the coin faces: identical.
The mix (every sample) and the captions: identical.

**Join and encode**, run on the original pieces: the sound stream is identical to the published film, 6,933 frames, picture SSIM 0.993 to 0.996
in three 8-second stretches (the encoder gives a slightly different file each run, see "What can differ").

## Not yet tested

- `setup.sh` with its apt step (it was run with `NO_APT=1`), and with the voice model freshly downloaded (the files were already there and passed the checksum).
- The whole film in one go, or on a second machine.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. Every program and input used for the final cut is here or fetched by `setup.sh`. The only thing not kept is the command that
converted the web fonts to TTF, and the TTF files themselves are included.

## Checking the physics

`python phys.py`, `python evap.py` and `python gp.py both` (in `src/`) print the figures behind the film, such as the spacing of the stripes.
