# How to rebuild "Foucault's Pendulum"

Length 3:42.1, 1920x1080, 24 frames a second, 5,330 frames. Built on a 4-core Linux machine without a graphics card.

    bash setup.sh        # Python, Node packages and the browser, all inside this folder
    bash build.sh        # src/out/Foucault's Pendulum.mp4 and film.srt
    bash test.sh "Foucault's Pendulum.mp4"    # draws eight frames and compares them with a film file

A plain build uses the recorded narration and mix (recorded/) and the saved textures and 3D models. To make those again as well:

    bash setup.sh all    # also fetches the voice model (330 MB), the proofreading model and the original visitor files
    REMAKE=1 bash build.sh

| Step | Script | What it does | Time |
|---|---|---|---|
| physics | phys.py | solves the motion of a ball on a wire above a turning Earth, and the car's steering; writes phys.json. The film's numbers come from it | under a minute |
| script | script.py | narration text and pauses, to script.json | 1 s |
| voice | tts.py | Kokoro, voice af_heart, speed 0.95, to out/vo.wav and web/timeline.json (start of every sentence; all pictures are timed from it) | 2 min |
| sound | audio.py | music and effects made with numpy, random seed 4, mixed with the voice to out/mix.wav | under a minute |
| textures | tex.py | wood and sand; seed 3 (it also makes a few textures this film does not use) | 30 s |
| hall | hall.py | the hall as a mesh of 930,000 triangles, to hall.npz | under a minute |
| daylight | bake.py sky 72, bake.py sun 48 | Blender (Cycles): light from the sky, and sunlight bounced off the walls, at every corner of the mesh | 9 min for the sky |
| packing | pack.py | smooths the light and writes web/m/hall.bin | under a minute |
| visitors | people.py | Blender: seven Rocketbox people, posed looking at the ball | under a minute |
| pictures | render.sh, web/ | three.js drawn by headless Chrome, 4 workers, one JPEG per frame in src/fr; frames already there are skipped | about 1 hour (a few fast moves are drawn 8 times a frame for camera blur) |
| check | glitch.py | looks for missing frames and single-frame flashes | under a minute |
| film | finish.sh | ffmpeg, H.264 crf 17, AAC 256 kbit/s | 5 min |

In web/: film.js holds every shot, its timing and its lettering; hall.js the hall's light and the sun's shadows; pend.js the ball, wire, platform and sand; toy.js the turntable; globe.js the poles, the car and the three floors; kit.js the Earth, the stars and helpers. asr.py proofreads the narration with Whisper. st.sh, grid.py and mont.py make contact sheets.

This is the second cut. After an independent fact-check, the shot from 2:58 to 3:06 was redrawn so that the camera holds still with the swing, and a caption was added to the last shot. The scripts give this cut directly.

## What comes out the same
The pictures are a fixed function of time: no clock and no unseeded random numbers. Narration, music and textures use fixed seeds.

## What can differ
- Blender's light may differ in the last digits on another processor. The saved models avoid that.
- hall.py was changed a little after the light was computed (cores behind the cornices of the piers, and one strip of stone moved 3 cm forward so that it no longer flickers against the wall). pack.py fills in the light there from the stone beside it, and removes sunlight that had leaked in behind the cornices. Baking again lights those corners directly, so a REMAKE=1 hall can differ slightly at the tops of the piers. The saved hall is the one in the film.
- Another x264 version gives a slightly different file size.
- The film was rendered with a repackaged build of the same Chrome version that setup.sh downloads.

## Tested
The archive was unpacked into a new folder with a space in its path. setup.sh and test.sh were run there.

| Frame (time) | Against the original frame | Against the published mp4 |
|---|---|---|
| 120 (5.0 s) | 45.3 dB (grain during a crossfade, at most 12 of 255 levels) | 36.6 dB, SSIM 0.956 |
| 1000 (41.7 s) | identical | 38.1 dB, SSIM 0.964 |
| 1900 (79.2 s) | identical | 38.2 dB, SSIM 0.964 |
| 2700 (112.5 s) | 66.1 dB | 37.6 dB, SSIM 0.961 |
| 4000 (166.7 s) | 61.6 dB | 39.1 dB, SSIM 0.954 |
| 4370 (182.1 s) | 52.8 dB | 38.4 dB, SSIM 0.956 |
| 4950 (206.3 s) | identical | 38.3 dB, SSIM 0.966 |
| 5200 (216.7 s) | 61.7 dB | 37.9 dB, SSIM 0.969 |

The mp4 column is lower because H.264 smooths the fine film grain. These scripts were also run again in the new folder and gave exactly the same files: phys.py, script.py, tts.py (the whole narration), audio.py (the whole mix), tex.py, hall.py with pack.py, and people.py (the same model, bit for bit).

## Not yet tested
The daylight (bake.py) was not computed again in the test folder, and build.sh was not run there from start to finish. The full render and the final encode were run once, on the building machine, with the same scripts.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None known.
