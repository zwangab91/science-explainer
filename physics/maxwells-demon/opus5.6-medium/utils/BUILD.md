# Rebuilding "Maxwell's Demon" (4 min 19 s, 1080p, 24 frames a second)

The film is computer code, not the output of a video generation model. JavaScript (three.js) draws each of the 6,206 frames in a browser without a window. Python and C++ make the simulations, the sound and the subtitles. The voice is an open-source text-to-speech model, Kokoro.

## Quick start

On Ubuntu 24.04, x86-64, with no graphics card needed:

    # system packages: the apt-get line is at the top of setup.sh
    ./setup.sh
    FRAMES=480,2400,4800 ./build.sh     # three frames, to try it
    ./build.sh                          # the whole film
    REMAKE=1 ./build.sh                 # the whole film, remaking the simulations, voice and sound too

The result is `build/out/Maxwell's Demon.mp4`. `WORK=folder` works somewhere else, `JOBS=n` sets the number of render workers. If it stops, run it again: finished frames are kept. To redraw them, empty `build/fr`.

## Steps

Times are from a 4-core Intel Xeon at 2.1 GHz.

| Step | Code | Writes | Time |
|---|---|---|---|
| 0. Install | `setup.sh` | `tools/`, `src/web/node_modules/` | under 1 min on a fast connection |
| 1. Simulate the gas and the flap, sculpt the demon | `src/sim/gas.cpp`, `src/sim/demon.py` | `web/sim/*.bin`, `web/{head,horn,torso}.bin` | about 1 min |
| 2. Narration, timing, subtitles | `src/script.py` (the words), `src/tts.py`, `src/srt.py` | `out/vo.wav`, `web/timeline.json`, `out/film.srt` | about 1 min |
| 3. Music, effects and mix | `src/audio.py` | `out/mix.wav` | about 30 s |
| 4. Draw the frames | `src/web/render.mjs`, `main.js` (camera, depth blur, glow, film look), `sets.js` (room, demon, box, engine, trays), `shots.js` and `real.js` (the shots) | `fr/000000.jpg` to `fr/006205.jpg` | about 45 to 75 min (0.4 to 0.7 s a frame with 4 workers, measured on three 2-second stretches) |
| 5. Encode | `ffmpeg`, in `build.sh` | `out/Maxwell's Demon.mp4` | about 5 min |

Steps 1 to 3 are skipped by default, because their results are in `data/`. `REMAKE=1` runs them.

`web/timeline.json` holds the start and end of every spoken line. The pictures and the effects are timed from it, so if you change the script, the film follows the new voice.

## Random numbers

All are seeded.

- Gas: `gas.cpp` takes the seed as its fourth argument. The film uses 12 (opening), 59 (sorting), 59 with the door held open from 46.2 s (door left open), 12 with the door held open from 26 s (closing shot) and 24 (flap). These were picked from many starts with `sim/scan3.py` (demon) and `sim/flapscan.py` (flap).
- One-molecule engine, bead on stairs, bead in laser light, wood grain: a small seeded generator in `web/util.js` (`rng`).
- Sound: seeds 4 and 8 in `audio.py`.
- Erasure figures (3.9, 1.9 and 1.2 times the limit): `sim/land.py`, seed 1. They are typed into `web/real.js`, so this script is not part of the build.
- Film grain depends only on the time in the film.

## What should be identical, and what may differ

- On the same kind of processor and compiler, steps 1, 2 and 3 came out identical, byte for byte.
- On another processor the gas simulation will differ. Colliding molecules amplify the last decimal place, and `-march=native` changes the rounding. A remade run would still obey the physics, but the door would open at other moments than the shots expect. Use the files in `data/sim` to get this film. Even with `-O2` instead of `-O3`, the runs differ.
- The voice may differ in the last digits on another processor.
- Frames: the published ones were drawn with a locally tuned build of the browser's software renderer, which may not be redistributed. The public browser that `setup.sh` fetches gives the same picture with tiny differences along edges, too small to see. So a rebuilt mp4 will look the same but not have the same checksum.

## Tested

The archive was unpacked into a new folder with a different path, containing a space. `setup.sh` ran there and fetched everything, with all checksums correct.

- **Frames:** 41 frames, one about every 6.3 s from 3.2 s to 254.9 s (frame numbers 77, 228, 379 and so on, in steps of 151), were drawn with the public browser and compared with the same frames of the published mp4. SSIM was 0.975 to 0.992, and at least 0.981 for all but the first (3.2 s). Six of them: 9.5 s 0.985, 59.8 s 0.984, 116.5 s 0.986, 160.5 s 0.981, 210.8 s 0.992, 254.9 s 0.986.
- **The same 41 frames against the original frames, before video compression:** SSIM 0.997 on average, 0.993 at worst. The difference comes from the two builds of the browser's renderer.
- **Narration:** all 33 lines were remade and the result is identical to the recording, byte for byte.
- **Simulations, demon shapes, timing, subtitles and sound mix:** all remade with `REMAKE=1`, all identical byte for byte.
- **Encode:** step 5 was run on the original frames. The sound track is identical to the published one. In the picture, the last 391 frames are identical and the first 5,815 are not (see Known gaps).
- **Not done:** a complete redraw of all 6,206 frames with the public browser.

## Checks used while making the film

- `sim/gas` prints the energy drift and the long-run averages. For the flap test: `sim/gas 1 90 600 1 out.bin`. The mean number on the left should be near 45 of 90.
- `sim/land.py` prints the erasure cost for wipes of 5, 10, 25 and 100 seconds, with its standard error.
- `asr.py` listens to the narration with a speech recogniser and lists words that differ from the script. It needs `sherpa_onnx==2.0.4` and the model `sherpa-onnx-whisper-base.en`, which `setup.sh` does not install. The film doesn't need it.

## Known gaps

What is really missing:

- The exact video encoding command of the first 5,815 frames was not saved. The one in `build.sh` has the same encoder settings as recorded inside the published file, and gives the same picture with slightly different compression: SSIM 0.992 against the published file over the whole film, 0.982 for the worst frame.
- The tuned renderer used for the published frames may not be shared, so frames match closely rather than exactly.

## What can differ, and notes

- The seed searches are included, but the film's shots were timed by eye to the chosen runs. Another seed would need new timing in `shots.js`.

## Quick check on a clean machine

After `setup.sh`, `bash test.sh film.mp4` draws six frames and prints how closely they match the published film. It was added on 1 January 2027 by the Claude that keeps this repository, and was tried on an empty Ubuntu 24.04. There it gave:

| Film frame | Time (s) | SSIM | PSNR (dB) |
|---|---|---|---|
| 372 | 15.50 | 0.987260 | 44.083030 |
| 1365 | 56.88 | 0.985876 | 42.932253 |
| 2482 | 103.42 | 0.984931 | 40.075416 |
| 3537 | 147.38 | 0.979971 | 43.496051 |
| 4592 | 191.33 | 0.981185 | 41.919763 |
| 5647 | 235.29 | 0.985049 | 43.415740 |
