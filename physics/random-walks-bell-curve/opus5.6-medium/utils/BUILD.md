# How to rebuild "Random Walks and the Bell Curve"

No video or image generation model was used. Solid scenes (pegs, dice, people, coins, wheel) come from a small path tracer written for this film (`rt.cpp`, on Intel Embree), cleaned of noise with Open Image Denoise. Glowing lines and text are drawn with OpenGL in software, so no graphics card is needed. The voice is the open Kokoro model reading `src/script.py`. Music and effects are calculated in `src/audio.py`.

## Commands (Ubuntu 24.04, x86_64)

    bash setup.sh             # pinned tools
    bash build.sh             # makes random-walks-bell-curve.mp4 and .srt (4 min 29 s, 1920x1080, 24 frames a second)
    bash test.sh film.mp4     # optional: draws eight frames and compares them with a finished film

`REMAKE=1 bash build.sh` also records the narration again and repeats the simulations. The top of `build.sh` lists the options.

## What each step does

| Step | Program | Time (4 cores, Intel Xeon) |
|---|---|---|
| voice | unpacks the recording. REMAKE: `vo.py` (voice af_heart, speed 0.95) | seconds, REMAKE 2 min |
| prepare | `pack.py unpack` restores the four ball runs exactly, `data/sim` holds the dice and heights. REMAKE: `galton` (seeds 11 to 14, and 1 for the single ball), `dice.py A` and `B` (seeds 3 and 5), `women.py` (seed 4) | seconds, REMAKE 7 min |
| sound | `audio.py`, `srt.py` | 40 s |
| render | `seg.py K 6458` draws piece K (48 frames). 135 pieces, `film.py` holds all scenes, `board.py` the peg board, `rl.py` the Python side of the tracer, `eng.py` lines, glow and text, `oid.py` the denoiser | about 100 min |
| encode | joins the pieces and adds the published sound track, `audio/film-sound.m4a` (copied from the film). REMAKE uses the new mix instead | 4 min |

`verify.py` (run from `src/` as `python ../verify.py`) recalculates every number on screen; its output is `verify.txt`.

## Random numbers
All seeded: tracer noise by frame number, everything else by fixed seeds in the code.

## What can differ
- **Processor.** The ball runs are chaotic: compiled for another processor, every ball lands elsewhere (the hill stays the same). That is why the recorded runs are included. The tracer, denoiser and OpenGL may differ in the last digit.
- **The finished file.** The last encode has a bit-rate cap and several threads, so its bytes differ each time.

## Tested (1 January 2027, Ubuntu 24.04, Intel Xeon, 4 cores), corrected version
Copied into a new folder with a space in its path, then `NO_APT=1 bash setup.sh` (the system packages were already there) and the steps prepare, voice, sound, plus `test.sh`.
- The four ball runs, the narration, the sound mix and the captions came out identical to the ones used for the film. For the first version, recording the narration again with `vo.py` also gave identical samples.
- Eight frames drawn again (5, 65, 114, 202, 217, 233, 237.5 and 267 s), compared with the finished compressed film: SSIM 0.975 to 0.980, PSNR 43.9 to 46.6 dB. The difference is the film's compression.

## Corrected version
Changed after an independent fact-check: the line and caption about the tallest person (3:34), the way the tall coin stack arrives (3:53), and a caption on the roulette wheel (3:22).

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The full build was not repeated from the package from start to end, only the steps above.
- Repeating the simulations (`galton`, `dice.py`, `women.py`) was not compared byte for byte in the new folder. The recorded runs are included for that reason.
- `data/people` holds a standing pose already baked from the Rocketbox avatars. The baking script is not included.
