# How to rebuild "Gradient and Curl"

No video generation model was used. Every picture is drawn by the Python code in `src/`: `engine.py` is a small 3D renderer (light,
shadows, focus, glow, lettering) and `scenes.py` holds every shot, the camera moves and the edit. It asks for frame 0, 1, 2 and so on and
passes each picture to ffmpeg. Drawing uses OpenGL in software, so no graphics card is needed.
The voice is the open Kokoro text-to-speech model reading `src/script.py`. The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    ./setup.sh             # pinned tools and downloads, each download checked by SHA-256
    ./build.sh             # makes gradient-and-curl.mp4 and gradient-and-curl.srt
    ./test.sh film.mp4     # optional: draws seven frames and compares them with a finished film

`REMAKE=1 ./build.sh` also records the narration again and rebuilds the sound. Without it, the recorded sound in `audio/` is used.
`STEP=sound`, `STEP=render` or `STEP=encode` runs one step only. `JOBS=8` draws eight parts at once instead of four.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Voice (REMAKE=1) | `tts.py af_heart 0.94` | `vo/af_heart/*.wav`, `timing.json` (start and end of every line) | the whole sound step takes about 2 min |
| Effect times (REMAKE=1) | `mkcues.py` | `cues.py` | |
| Music and mix (REMAKE=1) | `audio.py` | `mix.wav` | |
| Captions | `srt.py` | `sub.srt` | under 1 s |
| Pictures | `part.py`, once for each of the 31 lines in `jobs.txt`, four at a time | `seg/*.mp4`, 225 frames each | about 55 min |
| Join and encode | the last ffmpeg command, which also lowers the sound by 1.1 dB | `../gradient-and-curl.mp4` | about 4.5 min |

The film has 6,802 frames at 30 per second. After a fact-check, the generator shots were corrected and six of the 31 parts were drawn again.
The code here already contains that correction, so the build gives the final cut directly.

## Settings that matter

`build.sh` sets `RW=1920 RH=1080` (picture size) and `GR=420` (fineness of the ground mesh). Without `GR=420` the mountain is drawn with a
finer mesh than in the film. `LP_NUM_THREADS=1` only shares the processor between parts.

## Random numbers

All are seeded, so nothing changes from run to run. `scenes.py` and `engine.py` use numpy generators with fixed seeds (rocks, rain, foam, city lights).
Film grain is seeded by the frame number, so a frame must be drawn with its own number, as `part.py` and `frames.py` do.
`audio.py` uses numpy's generator with seed 1. The voice gave the same result each time.

## What should match

With the same packages, Mesa and ffmpeg, the pictures, voice and sound came out identical on the machine that made the film.
Another processor or another Mesa version may differ in the last digit, which nobody would see. The software renderer adapts itself to the processor.

## Tested

In a new, empty folder with another path (with a space in it), after `setup.sh` (with `NO_APT=1`), on the machine that made the film.

- Sound, with `REMAKE=1`: all 41 narration lines, `timing.json`, `cues.py`, the mix and the captions are byte for byte the original.
- Pictures: 7 of the 31 parts were drawn again in full (starting at frames 0, 900, 2700, 3375, 4275, 6300 and 6525). Each file is byte for byte the original.
- Join and encode, given the original parts: sound and caption streams are identical to the published film. The first 60 seconds of picture are identical after decoding.
- One frame was also drawn with Python 3.12 and is identical to the one drawn with Python 3.13.

Seven single frames, compared with the published mp4 and with the lightly compressed working files it was made from:

| Frame | Time | SSIM, published | PSNR, published | SSIM, working file | PSNR, working file |
|---|---|---|---|---|---|
| 90 | 3.000 s | 0.978 | 45.8 dB | 0.986 | 47.9 dB |
| 600 | 20.000 s | 0.975 | 44.6 dB | 0.984 | 46.9 dB |
| 1500 | 50.000 s | 0.975 | 45.0 dB | 0.984 | 46.9 dB |
| 2900 | 96.667 s | 0.914 | 34.5 dB | 0.971 | 40.8 dB |
| 4400 | 146.667 s | 0.955 | 39.7 dB | 0.979 | 43.9 dB |
| 5550 | 185.000 s | 0.976 | 44.2 dB | 0.985 | 46.6 dB |
| 6750 | 225.000 s | 0.978 | 46.0 dB | 0.987 | 48.6 dB |

Frames 2900 and 4400 score lower because the published file is compressed harder there: moving water and film grain hit the bit-rate limit.
The code draws the right picture: the parts holding both frames were drawn again and are byte for byte the originals.

A frame from two places in each of the 30 full parts, and two from the last, was also compared with the working files: SSIM 0.971 to 0.994 for all 62.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The final encode limits the bit rate and uses several threads, so its picture stream is slightly different each run. The published file also carries
  extra provenance information added on upload. Compare pictures and sound, not file checksums.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine (3.12 or newer).

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- The whole film was not rebuilt in one go. The other 24 parts were checked by two frames each, not in full.
- `setup.sh` was tested without its apt step. Ubuntu may give a newer Mesa or ffmpeg than those in `versions.txt`.

## Checking the physics

From `src/`: `../venv/bin/python check_physics.py` checks each claim from first principles (steepest direction, closed loops, paddle wheels, whirlpool,
generator). `../venv/bin/python check_generator.py` checks that the arrows, beads and marble around the wire follow the electric field.
`../venv/bin/python check_speech.py` (after `SPEECH=1 ./setup.sh` and the sound step) reads the mix back with a speech recogniser.
