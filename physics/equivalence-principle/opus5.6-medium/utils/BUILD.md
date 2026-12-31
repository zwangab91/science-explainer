# How to rebuild "The Equivalence Principle"

No video generation model was used. Every picture is drawn by the JavaScript in `src/web/`, using three.js: `shots.js` holds the 37 shots
and their timing, `car.js` the car, `props.js` the bear, balloon, candle and apple, `room.js` the lift and rocket, `space.js` the Earth, station,
satellite, Sun and flight simulator, `world.js` the road and hill, `phys.js` the calculated motion, and `main.js` the camera, lighting effects and lettering.
A script opens the page in Chrome without a window, asks for frame 0, 1, 2 and so on, and saves each picture.
The voice is the open Kokoro text-to-speech model reading `src/script.py`. Music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked
    bash build.sh             # makes equivalence-principle.mp4 and equivalence-principle.srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also records the narration again and rebuilds the sound. Without it, the published sound in `audio/` is used.
`STEP=sound`, `STEP=render` or `STEP=encode` runs one step only.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Voice (REMAKE=1) | `tts.py` | `out/vo.wav`, `web/timeline.json` (start and end of every line) | the whole sound step takes 1.7 min |
| Music and mix (REMAKE=1) | `audio.py`, then ffmpeg for gain, limiter and AAC | `out/mix.wav`, `out/sound.m4a` | |
| Captions | `srt.py` | `out/film.srt` | under 1 s |
| Pictures | `render.mjs`, four at a time | `out/frames/000000.jpg` to `006131.jpg` (several GB free disk is wise) | about 70 min |
| Encode | the last ffmpeg command | `../equivalence-principle.mp4` (358 MB) | 5.5 min |

If the render step stops, run it again: it keeps the frames it has.

**Keep four browsers.** A label is placed with the camera of the frame that the same browser drew just before, which is four frames earlier.
With another number of browsers, labels in moving shots shift by a few pixels. After a start or a gap, `render.mjs` first draws that
earlier frame without saving it.

**Line starts.** Two narration lines were reworded after the first cut and recorded into the same places. `line-starts.json` holds the
fixed start of every line, so the final timing comes out directly. Some shots were also redrawn for the final cut; the code here is the
final state and draws all of them.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `rng(n)` in `util.js` is called with fixed numbers (fur, trees, grass, stars, wood).
In the sound, `audio.py` uses numpy's generator with seed 4. The voice gave the same result each time.

## Tested

In a new, empty folder with a space in its path, after `setup.sh` (with `NO_APT=1`), on the same type of machine that made the film.

Six frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 48 | 2.000 s | 0.981 | 44.1 dB |
| 744 | 31.000 s | 0.985 | 46.2 dB |
| 1536 | 64.000 s | 0.985 | 44.6 dB |
| 2280 | 95.000 s | 0.983 | 45.5 dB |
| 3408 | 142.000 s | 0.990 | 47.0 dB |
| 4944 | 206.000 s | 0.982 | 44.0 dB |

Closer checks against the original working files:

- These six frames are byte for byte the original pictures. So are 60 more at the start, the end and around every redrawn passage,
  and 8 spread over the film that were drawn by `STEP=render`.
- `REMAKE=1`: the whole narration, `timeline.json`, the mix, the final compressed sound and the captions are all identical to the original.
- `STEP=encode`, given the original pictures: the sound stream is identical to the published film. The picture stream has the same 6,132 frames
  but not the same bytes (average SSIM 0.998 against the published film, lowest frame 0.971), for the reason below.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing.

## What can differ

- The H.264 encoder runs on several threads with a bit-rate limit, so it gives a slightly different file each time. Expect the same pictures, not the same checksum.
- The film was drawn with a Chrome of the same version that carried a rebuilt graphics library. That library cannot be shared, so `setup.sh` fetches the ordinary
  Chrome, which gave identical pictures in every frame compared. Use exactly the switch in `render.mjs`; adding `--use-angle=swiftshader` changes pixels slightly.
- On another processor the 3D drawing or the voice model may differ in the last digit, which nobody would see.
- With another ffmpeg build, `REMAKE=1` may give slightly different compressed sound.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Not yet tested

- The whole film has not been drawn again in one go from this package; 74 frames have.
- The apt steps and the node download in `setup.sh`, and any other type of processor.

## Checking the physics

`venv/bin/python checks/verify.py` recalculates the numbers spoken or shown, including the fall of two metals to the Sun (`checks/fall.py`).
