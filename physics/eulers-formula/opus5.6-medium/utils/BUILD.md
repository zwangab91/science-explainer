# How to rebuild "Euler's Formula"

Length 3:51.2, 1920x1080, 24 frames a second, 5,549 frames (5,573 are drawn; the film ends with the sound, and the extra ones are black). Built on a 4-core Linux machine without a graphics card.

    bash setup.sh        # Python, Node packages and the browser, all inside this folder
    bash build.sh        # src/out/Euler's Formula.mp4 and film.srt
    bash test.sh "Euler's Formula.mp4"    # draws seven frames and compares them with a film file

A plain build uses the recorded narration and mix (recorded/) and the saved walker model. To make those again as well:

    bash setup.sh all    # also fetches the voice model (330 MB), the proofreading model and the original walker files
    REMAKE=1 bash build.sh

| Step | Script | What it does | Time |
|---|---|---|---|
| script | script.py | narration text and pauses, to script.json | 1 s |
| voice | tts.py | Kokoro, voice af_heart, to out/vo.wav and web/timeline.json (start of every sentence; all pictures are timed from it). say.json holds respellings | 2 min |
| walker | walker.py | Blender (bpy): one Rocketbox person with four recorded movements, to web/m/walker.glb | under a minute |
| shot times | render.mjs list=1 shots= | writes events.json: shot starts and footsteps, for the sound | under a minute |
| mathematics | check.py | checks every number and rule in the film, to check.txt | under a minute |
| sound | audio.py | music and effects made with numpy, random seed 138, mixed with the voice to out/mix.wav | under a minute |
| pictures | render.sh, web/ | three.js drawn by headless Chrome, 4 workers, one JPEG per frame in src/fr; frames already there are skipped | about 1 hour |
| check | glitch.py | looks for missing frames and single-frame flashes | under a minute |
| film | finish.sh | ffmpeg, H.264 crf 17, AAC 256 kbit/s | about 5 min |

In web/: film.js holds all 18 shots, their timing and their lettering; world.js the snow, footprints, firs, fire, sky and walker; side.js the guitar, the bulb and the electron wave; kit.js helpers. asr.py proofreads the narration with Whisper. look.py, st.sh and mont.py make contact sheets.

## How the walk is made
The walker's place is the exact solution of "speed = k times position" (e^t, e^-t, e^it and e^((-0.17+i)t)), never an animated guess. One unit is 3.5 metres and one beat of the clock is 2.6 seconds (4.4 in the minus scene, 1.9 in the last). The clock's number is computed from the two decimals of t that are shown next to it.

## What comes out the same
The pictures are a fixed function of time: no clock and no unseeded random numbers. Narration and music use fixed seeds.

## What can differ
- Another x264 version gives a slightly different file size.
- The film was drawn with a repackaged build of Chrome for Testing 159.0.8154.112. setup.sh downloads the official build of the same version. They round a few edge pixels differently (45 to 61 dB).
- The first frame that a browser draws can differ from the same frame drawn later in a run by a few last digits (62 dB).

## Second cut
After the fact-check, one sum was moved and held longer (2:52), the narrator says "clean off the number line" (1:43), and a caption explains "speed 1" (0:41 and 2:20). Only the 470 affected frames were drawn again. The odd length of the pause before line d1 in script.py keeps every later sentence at its old time, to the sample.

## Tested
The archive of the second cut was unpacked into a new folder with a space in its path. setup.sh and test.sh were run there (`setup.sh all` with the first cut), with the browser that setup.sh downloads.

| Frame (time) | Against the original frame | Against the published mp4 |
|---|---|---|
| 130 (5.4 s) | 46.5 dB | 37.4 dB, SSIM 0.948 |
| 1200 (50.0 s) | 45.9 dB | 37.7 dB, SSIM 0.967 |
| 2360 (98.3 s) | 55.6 dB | 38.7 dB, SSIM 0.959 |
| 3240 (135.0 s) | 45.8 dB | 38.6 dB, SSIM 0.960 |
| 4170 (173.8 s) | 51.6 dB | 39.1 dB, SSIM 0.960 |
| 4560 (190.0 s) | 61.4 dB | 38.0 dB, SSIM 0.951 |
| 5450 (227.1 s) | 44.7 dB | 36.5 dB, SSIM 0.961 |

The mp4 column is lower because H.264 smooths the fine grain of snow and needles. The other column is not "identical" because the film was drawn with another build of the same Chrome version (see What can differ): single pixels on fir needles and the soft shadow behind lettering change, nothing the eye can find. With the film's own browser build, frame 1200 came out identical, byte for byte.

With the first cut, these were also made again in the new folder and were exactly the same: script.json, web/timeline.json, the whole narration, events.json, check.txt, web/m/walker.glb and the whole sound mix.

## Not yet tested
build.sh was not run in the test folder from start to finish. The full render and the final encode were run once, on the building machine, with the same scripts.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None known.
