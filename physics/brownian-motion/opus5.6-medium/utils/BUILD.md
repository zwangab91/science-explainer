# How to rebuild "Brownian Motion"

No video generation model was used. Every picture is calculated by the code in `src/`: `film.py` holds the scenes and their timing,
`eng.py` the drawing tools and lettering (OpenGL), `src/molr.cpp` paints molecules, `web/` draws the crowd in Chrome (three.js), and
`blender/` made six still pictures. The motion of the molecules comes from two physics simulations. The voice is the open Kokoro
text-to-speech model reading `script.py`. Music and effects are calculated in `audio.py`. `phys.py` works out the numbers quoted in the film.

## Commands

On Ubuntu 24.04, x86_64, with node 22 and Python 3.13 installed:

    bash setup.sh                  # pinned tools and downloads, each checked by SHA-256
    bash build.sh                  # makes src/out/Brownian Motion.mp4 and .srt
    bash test.sh "film.mp4"        # optional: draws eight frames and compares them with a finished film

`REMAKE=1 bash build.sh` also makes the simulations, people, still pictures and voice again. Without it, the included recordings are used.
`bash build.sh render join` runs only the named steps. `NO_APT=1` and `NO_VOICE=1` make setup leave out the system packages and the voice model.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | What runs | Writes (in `src/`) | Time |
|---|---|---|---|
| prepare (done by setup) | g++ twice, `pack.py unpack` | `src/libmolr.so`, `wca`, the recorded simulations, `audio/vo.wav` | 10 s |
| simulate (REMAKE) | `wca` four times: a ball among small balls | `sim/ball.*`, `fine.*`, `coarse.*`, `share.*` | 2.3 min |
| | `sim/water2.py 900`: 1,739 water molecules (TIP4P/2005) at a solid wall, 293 K, in OpenMM | `sim/water2.npz` | 14 min |
| people (REMAKE) | `people.py`: texture sheets from Microsoft Rocketbox | `web/a/p0..p7` | 15 s |
| stills (REMAKE) | Blender (Cycles) | `plates/*.png` | 1 to 2 min each |
| voice (REMAKE) | `vo.py`, voice af_heart, speed 0.96 | `audio/vo.wav`, `cues.json` | 1 min |
| sound | `audio.py`: music and effects, lowered under the voice | `audio/mix.wav` | 25 s |
| bake | `web/bake.mjs`: 32 poses of each of eight people | `web/a/p*.bin`, `people.json` | 10 s |
| crowd | `web/render.mjs`, three at a time: film frames 2162 to 2692 | `crowd/*.jpg` | 3 min |
| render | `seg.py`, four at a time: 120 pieces of 48 frames | `seg/000..119.mp4` | about 30 min |
| join | ffmpeg: joins, sets loudness (+4.4 dB and a limiter), encodes; `srt.py` | `out/Brownian Motion.mp4`, `.srt` | 3 min |

The scenes take their timing from `cues.json`, so a changed script or voice moves the pictures too. The crowd's start and end times are fixed
in `build.sh` (90.1 to 112.2 s) and `web/timeline.json`.

## Random numbers

All are seeded. Drawing: numpy generators with fixed seeds in `film.py`. Crowd: `rng(6)` in `web/ball.js`. Sound: seed 8. Ball simulations:
seeds 5, 3, 3 and 9 (the tenth number on each `wca` line of `build.sh`). Water: seed 4 for the start, but see "What can differ".
Blender: seeds 3 and 8, plus one unseeded dither of less than one grey level out of 255 in `lib.py`.

## Tested

In a new folder with a space in its path, after `setup.sh` with `NO_APT=1`, on the type of machine that made the film.

Eight frames against the published mp4. All eight are identical, pixel for pixel, to what the original working folder draws. The lower figures
(frames 1500, 1950 and 5400) come only from the compression of the finished file, which is limited to 10 Mbit/s, in busy pictures.

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 240 | 10.00 s | 0.981 | 46.8 dB |
| 700 | 29.17 s | 0.979 | 45.8 dB |
| 1500 | 62.50 s | 0.856 | 27.8 dB |
| 1950 | 81.25 s | 0.929 | 34.8 dB |
| 2400 | 100.00 s | 0.972 | 39.1 dB |
| 3300 | 137.50 s | 0.980 | 45.5 dB |
| 4300 | 179.17 s | 0.978 | 45.1 dB |
| 5400 | 225.00 s | 0.910 | 34.8 dB |

Drawing took 0.4 to 7 s a frame on one core (crowd frame 2400: 4 s in Chrome, start included).

Closer checks against the original working files:

- Against the lightly compressed original pieces,
  before the final encode, frames 1500, 1950, 2400 and 5400 score SSIM 0.991, 0.982, 0.994 and 0.982. Frame 1500 matches its neighbours 1499 and 1501 at only 0.37, so the frame numbers line up.
- Pieces 031 and 100 (48 frames each) drawn again: the files are byte for byte the originals.
- Crowd: all 531 pictures drawn again are byte for byte the originals (3 minutes, three at a time). This needs Chrome started exactly as in `web/render.mjs`:
  adding `--use-gl=angle --use-angle=swiftshader` changes the edges of fading parts very slightly.
- Voice: the whole narration made again is sample for sample the recording, and `cues.json` is identical.
- Sound: `mix.wav` made again is identical, and so is the finished sound stream (same MD5 as the published film).
- Join and encode, run on the full set of pieces: sound stream and subtitles identical. The picture stream is not (see below); 20 s of the busiest part compared with the
  published film give SSIM 0.956.
- The four ball simulations made again: all files byte for byte the recordings.
- People: texture sheets identical in every pixel, and the poses of the three people checked are byte for byte the same.
- Still pictures: drop, tray, spoon, glass and perrin differ from the originals by at most one level in 255 (the dither). The desk differs by 0.5 levels on average, with a few pixels
  much more (PSNR 47.8 dB).

## What can differ

- The water simulation (OpenMM on several cores) does not repeat exactly. A new run gives equally correct water, but other molecules hit the wall.
  To get the film's own frames, use the included recording (`REMAKE` not set).
- On another processor, `-march=native` code, the voice model and the software 3D drawing can round differently. In the ball simulations a rounding difference
  grows, so the balls end up elsewhere: use the included recordings for the same picture. The processor used was an Intel Xeon at 2.30 GHz (family 6, model 167, with AVX-512).
- x264 with a bit-rate cap and several threads writes a slightly different picture stream each run.
- `audio/mix.flac` is the mix rounded to 24 bits, for listening or as a spare. Encoding it gives a sound file that is compressed slightly differently from the published one, which is why `build.sh`
  makes the mix again.
- The published file may carry extra information added on upload, so compare pictures and sound, not file checksums.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing. The command lines of the four ball simulations had not been written down. They were found again by trying values until the output was identical, so
the lines in `build.sh` are proven, not guessed.

## Not yet tested

- The apt steps of `setup.sh` (the test machine already had those packages), and Python versions other than 3.13.
- A complete run of all 120 drawn pieces in one go from the package, and a second type of processor.
- The full 900 frames of the water simulation from the package. The first 24 were run.
