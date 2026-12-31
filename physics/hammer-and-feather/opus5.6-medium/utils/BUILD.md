# How to rebuild "The Hammer and the Feather"

No video generation model was used. Blender (Cycles, on the processor) draws photoreal still scenes and, for each moment of a fall, only the
small windows that change. `film/film.py` lays those on the scenes, moves the camera, adds arrows, words, glow and grain, and gives each frame to
ffmpeg. How things fall is worked out in `film/phys.py`. The voice is the open Kokoro model reading `film/lines.py`. Music and effects are
calculated in `film/audio.py`.

## Commands

On Ubuntu 24.04, x86_64, with node 22 and Python 3.13:

    ./setup.sh             # pinned tools and downloads, each checked by SHA-256
    ./build.sh             # makes the mp4 and the srt in this folder
    ./test.sh film.mp4     # optional, after the render step: draws a few frames and compares them with a finished film

`QUICK=1 ./test.sh film.mp4` needs no render step: it draws seven frames from scratch in about 5 minutes.

`REMAKE=1 ./build.sh` also records the narration again and rebuilds the sound. Without it the recordings in `film/audio/` are used.
`STEP=render`, `sound`, `draw` or `encode` runs one step only. A stopped build carries on where it left off.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command | Writes | Time |
|---|---|---|---|
| render | `bl/moon.py`, `bl/earth.py`, two queues of two threads | `film/o/*.exr` (scenes `M_ E_ T_ S_ W_`, falling frames `am al ar at ap af`) | about 1 h 45 min |
| sound (REMAKE=1) | `film/vo.py`, `film/audio.py` | `audio/vo.wav`, `cues.json`, `audio/mix.flac` | about 3 min |
| captions | `film/srt.py` | the srt | under 1 s |
| draw | `film/seg.py`, four at a time, 120 frames each | `film/seg/*.mp4` | about 15 min |
| encode | `film/master.sh` | the finished mp4: joins the pieces, x264 at crf 20, adds 3.1 dB, limits peaks, AAC 256 kbit/s | about 4 min |

`film/asr.py` (types out the narration with Whisper) and `film/flick.py` (looks for single-frame flashes) are checks and not needed for the film.

## Random numbers

All fixed. Blender uses its default sampling seed 0 for every frame. Rocks, craters, planks, stone blocks and stars use numpy generators with seeds
written in the code. Film grain uses the frame number as its seed. The music uses seed 8.

## What should match

On the same kind of processor the frames before video compression should come out the same. On another processor Blender's noise removal and
the rounding of sums can differ in the last digits, which the eye cannot see. ffmpeg 6.1.1 was used; another x264 version gives another file
with the same picture.

## Tested

The package was unpacked into a new folder with another path, on the same machine and with the same installed versions. `setup.sh` itself was not
run there: the tools were already installed, and the checksums of all inputs passed.

- 25 Blender pictures were drawn again (tower wall, Moon globe, stones, bricks, hammer, feather, astronaut, and one frame each of the two Moon
  drops, the workshop drop and the glass tubes). 24 were identical in every pixel. One window of one Moon frame
  differed by at most 0.0044 in brightness.
- The whole narration was recorded again: identical to `film/audio/narration.flac`.
- The whole music and mix was made again: the same to 1 part in 8 million, which is the rounding of the 24-bit file.
- These film frames were drawn again and compared with the published mp4, which is compressed twice, so 1.0 is not expected. The brick wall with film
  grain is the hardest picture to compress:

| Frame | Time (s) | PSNR (dB) | SSIM |
|---|---|---|---|
| 1480 | 61.67 | 44.277526 | 0.969872 |
| 1700 | 70.83 | 44.133099 | 0.970042 |
| 2100 | 87.50 | 44.479556 | 0.970154 |
| 2400 | 100.00 | 44.293518 | 0.969881 |
| 4250 | 177.08 | 45.932287 | 0.982073 |
| 4500 | 187.50 | 44.063967 | 0.968462 |
| 4700 | 195.83 | 43.808372 | 0.970427 |


Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- `nasa/Apollo_15_-_Landing_Site.npy` was read from NASA's STL model with a short one-off script that was not kept. The grid itself is included, so
  the film does not need the script. Each point is the height of the model's upper surface on an even 1000 x 1000 grid.
- During production the two render queues were split slightly differently, and frames were made in another order. Each frame is drawn on its own,
  so the order should not matter.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- The whole render step was not run a second time from this package; only the parts listed under "Tested" were.
