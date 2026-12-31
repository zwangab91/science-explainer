# Rebuilding "False Positives"

    bash setup.sh
    bash build.sh        # writes false-positives.mp4 and false-positives.srt

Ubuntu 24.04, x86_64. Times are for 4 cores.

| Step | Code | Time | Notes |
|---|---|---|---|
| People | `src/conv.py`, `src/web/bake.mjs` | 1 min | 16 people posed in 32 walking and 20 standing positions. Included; `REMAKE_PEOPLE=/path/to/Microsoft-Rocketbox` redoes it |
| Pictures | `src/bl/test.py`, `src/bl/kitchen.py` | about 15 min | six Blender 5.3.1 pictures (test, kitchen, smoke alarm). Included; `REMAKE_PICTURES=1` redoes them |
| Voice | `src/script.py`, `src/tts.py` | 1 min | Kokoro, voice af_heart, speed 0.98. Recording included as FLAC; `REMAKE=1` redoes voice and sound |
| Sound | `src/audio.py` | 1 min | music and effects made with numpy, timed from the narration and from `cues.json` |
| Frames | `src/web/film.js` (shots), `crowd.js` (people, square), `plate.js` (pictures, fire, smoke), `render.mjs`, `src/rend.sh` | about 45 min | 5,525 frames, 1920x1080, 24 a second, 4 browsers at once; stops and resumes |
| Join | `src/enc.sh` | 4 min | x264, crf 17, at most 14 Mbit/s |

`src/check.py` works out every number in the film and runs a random simulation; its output is `checks.txt`.

Random numbers: every arrangement of people uses a fixed seed in `film.js` (function `rng`). Sound: seed 4. Pictures: seeds in the two Blender files. Simulation: seed 1.

One narration line was changed after the pictures were made. `SLOT` in `tts.py` keeps it in the old line's time slot, so nothing after it moves.

## What can differ
- Another processor can round differently in the software drawing, so frames may differ by an invisible amount.
- x264 with a bit-rate cap and several threads gives a slightly different file each run.

## Tested
Unpacked into another folder (with a space in its path) on the machine that made the film, with the browser that setup.sh downloads. Six frames compared with the finished, compressed film (`bash test.sh film.mp4`, SSIM, 1 is identical):

```
frame 240: All:0.992537
frame 700: All:0.988016
frame 1320: All:0.962911
frame 2100: All:0.967859
frame 3090: All:0.988829
frame 5000: All:0.981177
```

The values are lowest for the wide crowd shots, where video compression loses the most fine detail. The same frames were also compared with the uncompressed drawings the film was joined from: 2100 and 3090 were identical, the others differed on average by at most 0.33 out of 255 levels, from small differences between browser builds.
One remade narration sentence matched the recording to within 0.00003 of full scale. The sound step was run from the package, and the join step was run there on the first 5 seconds.

The sound inside the published film is included as `audio/film-sound.m4a` and is copied unchanged when the film is joined, unless the sound was remade.

## Not yet tested
- A full rebuild of all 5,525 frames on another machine.
- Remaking the Blender pictures and the posed people from the package folder. The same scripts made the included files.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None known.
