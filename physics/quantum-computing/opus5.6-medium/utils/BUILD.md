# How to rebuild "Quantum Computing"

No video generation model was used. Every picture is drawn by the JavaScript in `src/web/`: `sets.js` holds the objects (the wall of 64
boxes, coins, refrigerator, padlocks, chips, the sheet of waves), `shots.js` the scenes and their timing, `main.js` the camera, lights,
blur and glow, and `util.js` small helpers. A script (`render.mjs`) opens the page in Chrome without a window and saves frame after frame.
The voice is the open Kokoro text-to-speech model reading `src/script.py`. The music and effects are calculated in `src/audio.py`.
The wave heights and percentages come from a simulation of the quantum steps in `src/phys.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked
    bash build.sh             # makes quantum-computing.mp4 and quantum-computing.srt
    bash test.sh film.mp4     # optional: draws eight frames and compares them with a finished film

`REMAKE=1 bash build.sh` also repeats the simulation, records the narration again and rebuilds the sound. Without it, the stored results are used,
with the sound already compressed as in the published film. `STEP=prepare`, `sound`, `render` or `encode` runs one step only.
`START=100 END=102` draws only those seconds. If drawing is interrupted, run it again and it continues where it stopped.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes | Time |
|---|---|---|---|
| prepare (REMAKE=1) | `prime.py`, `phys.py` | `src/web/n2048.txt`, `src/web/phys.json`, `src/results.txt` | 5 s |
| sound (REMAKE=1) | `tts.py`, `audio.py`, then ffmpeg for gain and limiter | `src/out/vo.wav`, `src/web/timeline.json`, `src/out/mix.wav`, `src/out/master.wav` | about 3 min |
| sound, always | `srt.py` | `quantum-computing.srt` | under 1 s |
| render | `web/render.mjs`, four at a time, each drawing every fourth frame | `frames/000000.jpg` to `006309.jpg` | about 20 min |
| encode | the last ffmpeg command | `quantum-computing.mp4` | 2 to 3 min |

All scenes are timed from `src/web/timeline.json`, the start and end of every spoken line. The frame blur and labels can depend on the frame
drawn just before by the same browser. So keep `WORKERS=4`, as in the original. `test.sh` draws two run-up frames before each test frame for the same reason.

Optional checks: `cd src && ../venv/bin/python qc.py ../quantum-computing.mp4` looks for dark frames and one-frame glitches.
After `WITH_CHECK=1 bash setup.sh` and a remade sound, `../venv/bin/python asr.py out/vo.wav` listens to the narration and lists words that differ from the script
(numbers written as digits are normal, and the recogniser sometimes adds "buzzer" to a line that ends abruptly).

## Random numbers

All are seeded, so nothing changes from run to run: `audio.py` uses numpy generators with seeds 4 and 8, `prime.py` uses seed 5, and the drawing code uses only
its own fixed-seed generator. The voice gave the same result each time.

## Tested

In a new, empty folder with another path that contains a space, after `NO_APT=1 bash setup.sh`, on the same type of machine that made the film.

Eight frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR | Against the original uncompressed frame file |
|---|---|---|---|---|
| 120 | 5.000 s | 0.986 | 44.1 dB | same bytes |
| 470 | 19.583 s | 0.990 | 47.1 dB | same bytes |
| 1700 | 70.833 s | 0.992 | 46.8 dB | same bytes |
| 2700 | 112.500 s | 0.991 | 44.3 dB | same bytes |
| 3120 | 130.000 s | 0.992 | 45.5 dB | same bytes |
| 4200 | 175.000 s | 0.989 | 45.4 dB | same bytes |
| 5200 | 216.667 s | 0.987 | 44.7 dB | same bytes |
| 5760 | 240.000 s | 0.990 | 42.1 dB | same bytes |

- 98 more frames, spread over the whole film and packed around the three places that were corrected during production (18 to 26 s, 111 to 132 s, 238 to 244 s): all 98 are byte for byte the originals.
- `STEP=render START=100 END=101`: all 24 frames byte for byte the originals.
- `REMAKE=1`, prepare and sound: the whole narration, its timings, the simulation results, the long number, the music and effects mix, the finished sound and the captions are all byte for byte the originals.
- Compressing the finished sound again gives the published sound packet for packet, up to the very last packet, where the film is cut.
- `STEP=encode` on the original 6,310 frames: the sound stream is identical to the published film. The picture stream is not (see below).

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. Every file the final film uses is here or is fetched by `setup.sh`.

## What can differ

- The mp4 is compressed with a bit-rate limit on several threads, and x264 then gives a slightly different file each run. Judge a rebuild by its frames, not by the checksum of the mp4.
- The published file may also carry extra provenance information added on upload.
- The compressed sound can differ in tiny ways if it is made with another build of ffmpeg (only with `REMAKE=1`; otherwise the published one is used).
- On another type of processor the 3D drawing or the voice model may differ in the last digit, which nobody would see.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Not yet tested

- A full rebuild of all 6,310 frames in one go, and any rebuild on another type of machine.
- The part of `setup.sh` that installs Ubuntu packages (skipped here with `NO_APT=1`).
