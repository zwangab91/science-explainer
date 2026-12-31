# How to rebuild "What if you were a molecule?"

No video generation model was used. The molecules move as calculated by a physics simulation (OpenMM), and every picture of them is
drawn by a small renderer written for this film (`src/molr.cpp`, called from Python). The tea cup and the frosted window are
Blender pictures of a scene built in code (`src/cup.py`). The voice is the open Kokoro text-to-speech model reading `src/script.py`.
Music and effects are calculated in `src/audio.py`. The film is 5,437 frames, 24 per second, 1920 x 1080.

## Files

Three downloads: `source.tar.gz` (code, letters, stills, sound), and `motion.tar.part1` and `motion.tar.part2` (the recorded paths of the molecules, 151 MB together,
without any loss of precision). `setup.sh` joins the two parts.

## Commands

On Ubuntu 24.04, x86_64, with Python 3.13 (other versions may not have the pinned packages) and 16 GB of memory. Put the two `motion.tar` parts beside the unpacked folder or inside it.

    ./setup.sh             # pinned tools and downloads, each checked by SHA-256 (NO_VOICE=1 skips what only REMAKE=1 needs)
    ./build.sh             # makes what-if-you-were-a-molecule.mp4 and .srt
    ./test.sh film.mp4     # optional: draws seven frames and compares them with a finished film

`STEP=prepare`, `motion`, `stills`, `sound`, `render` or `encode` runs one step only. `test.sh` needs `prepare` and `motion` first.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | What runs | Writes | Time |
|---|---|---|---|
| prepare | compiles `molr.cpp`; `frost.cpp` grows four snowflakes | `src/libmolr.so`, `out/f1.bin` to `f3.bin`, `out/hero.bin` | 1.5 min |
| prepare, REMAKE=1 | `frosttex.py` lays snowflakes on the window panes | `tex/frost.png`, `tex/frost2.png` | under 1 min |
| motion | `traj.py` unpacks the recorded motion | `sim/liquid_film.npy`, `ice.npy`, `gas.npy` | 3 s |
| motion, REMAKE=1 | `liquid.py`, `liquid2.py`, `undrift.py`, `ice.py`, `gas.py`, `validate.py` | new motion, `sim/validation.json` | about 15 min |
| stills, REMAKE=1 | `cup.py`, Blender Cycles, 36 samples and denoising | `still/*.png` | 1 to 7 min a picture, 7 pictures |
| sound | unpacks the recorded mix; `srt.py` writes the captions | `audio/master.wav`, captions | seconds |
| sound, REMAKE=1 | `voice.py`, `revoice.py zoom1`, `audio.py`, ffmpeg for gain and limiter | narration, `audio/cues.json`, mix | 1.5 min |
| render | `drive.py`, two at once | `seg/000.mp4` to `seg/056.mp4`, 96 frames each | 1.5 to 2 hours |
| encode | the last ffmpeg command | the finished film | about 8 min |

`src/comp.py` holds the list of shots, all lettering, and `frame(t)`, which draws the picture at time t. `film.py` holds the scenes with molecules,
`zoom.py` the zooms and the window, `world.py` reads the motion, `mr.py` calls the renderer. Scene times follow `audio/cues.json`, the start of each sentence.

## Choices stored as numbers

`src/cfg.json` says which molecules are followed and when: `me` 472 is "you" in the liquid, `mev` 666 is the molecule that really evaporates
(at stored frame `fe`), `gme` 14 is "you" in the air from frame `g0`, `hits` and `lands` are film times of a collision and a landing.
They were picked with `find.py`, `gfind.py` and `setcfg.py`, then by eye. They belong to the recorded motion only.
`src/check_cuts.py` lists the cuts and any frozen frames in the joined pieces.

The first line of the zoom was recorded again after the rest was finished. `voice.py` therefore speaks the first wording (`FIRST` in `script.py`),
and `revoice.py` sets the final wording into the same slot.

## Random numbers

- Pictures: fixed seeds everywhere. Film grain and shadow sampling are seeded by the frame number, steam and ice texture by numpy generators with seeds 0 to 3, the panes with seed 4, the lights outside the window with seed 3. Blender uses its default seed 0.
- Sound: numpy generator with seed 7. The voice gave the same result each time.
- Simulations: starting positions and thermostats are seeded, but OpenMM adds up forces on several threads in no fixed order. Tiny rounding differences grow, so
  a new run gives a different, equally valid motion. That is why the recorded motion is supplied. Its physics can be checked again with `validate.py` after a new run.

## What should match

On the same type of processor: the drawn pieces, the sound and the captions come out bit for bit, except in the places listed at the end of this page.
On another processor, `-march=native` makes different machine code, so the renderer, the snowflakes, the voice and the encoder may round differently. Nobody would see it.
The snowflake growth is the most sensitive to rounding. Compiled with other options, its output also changed, so keep the options in `build.sh`.

## Tested

In a new, empty folder with another path (with a space in it), after `NO_APT=1 ./setup.sh`, on an Intel Xeon at 2.10 GHz with AVX2 and AVX-512, the same type of machine that made the film.

Seven frames against the published mp4, which is compressed, so 1.0 is not expected:

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 60 | 2.50 s | 0.997 | 52.3 dB |
| 636 | 26.50 s | 0.996 | 52.4 dB |
| 1092 | 45.50 s | 0.981 | 47.3 dB |
| 2040 | 85.00 s | 0.977 | 42.8 dB |
| 3660 | 152.50 s | 0.985 | 46.8 dB |
| 4524 | 188.50 s | 0.976 | 41.7 dB |
| 5244 | 218.50 s | 0.981 | 45.8 dB |

Closer checks against the original working files:

- 21 of the 57 pieces were drawn again in full (96 frames each). Byte for byte the original: 002, 003, 005, 010, 015, 016, 026, 030, 036, 044, 049, 053 and 055 (13 pieces).
  Slightly different: 012, 013, 014, 037, 038, 039, 040, 041 (SSIM 0.995 or higher; see the end of this page). In addition, one frame of each of the 57 pieces was compared, and all agree with the film.
- Unpacked motion: every stored number the film reads is identical to the original recording.
- Snowflakes, both window textures and the compiled renderer: identical files.
- `REMAKE=1 STEP=sound`: the whole narration, the replaced line, sentence times, mix, final sound and captions are all identical to the original.
- Blender stills: two of the seven (`cup4`, `frost4`) were rendered again. No pixel differs by more than 1 step of 255, and at most 1.7 % of pixels differ at all.
- `STEP=encode` with the original 57 pieces: the sound stream is identical to the published film (same MD5), and so are 4,516 of the 5,437 pictures.
  The rest lie in the three busiest stretches (33 to 44 s, 99 to 117 s, 198 to 207 s), where the encoder meets its bit-rate limit. There x264 shares out bits
  between threads in a different order each time: three runs in a row on one machine gave three different results. Over the whole film SSIM is 0.997.
  The worst single picture has SSIM 0.92, from compression alone.

Not tested: the full render from start to finish in one go, the apt lines of `setup.sh`, and new simulations with this copy of the scripts.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- New simulations will not follow the same paths (see "Random numbers"), and the molecules and moments in `cfg.json` would have to be picked again.
- The exact command that stopped the first water run was not recorded. It has 3,896 stored frames, and the second run started from its last one. `build.sh` asks for that number directly.
- The final compression is not repeatable to the bit in busy stretches, as measured above. The pieces in `seg/` are, and they are the better thing to compare.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- The film was drawn over several hours while the code was still being polished, and eight pieces were not drawn again with the final code.
  In 48 to 60 s (pieces 012 to 014) and 148 to 160 s (037 to 039) the dark halo behind small labels is slightly weaker in the published film.
  In 160 to 164 s (040) molecules very close to the camera were not yet faded out. In 164 to 168 s (041) part of the piece was compressed twice. The older code was not kept.
  The build draws these pieces with the final code. You would have to compare them closely to notice.
