# Rebuilding "Why Fast Objects Look Rotated" (4:28, 1920x1080, 24 frames a second)

    bash setup.sh        # pinned Python packages, about 2 minutes. NO_APT=1 and NO_VOICE=1 skip parts
    bash build.sh        # sound, pictures, encode: film.mp4 and film.srt
    bash test.sh film.mp4   # draws six frames and compares them with a film file

| step | file | what it does | time on 4 cores |
|---|---|---|---|
| narration (REMAKE=1) | src/vo.py | Kokoro voice af_heart, speed 0.95; writes cues.json, which times every shot | 1 min |
| sound (REMAKE=1) | src/audio.py | music and effects in numpy, random seed 8 | 1 min |
| slices | src/lab.py | what the fast camera records, 32 positions x 32 slices; cached in src/cache | 35 s |
| pictures | src/seg.py, film.py, scene.py, lab.py, eng.py | 27 pieces of 240 frames, OpenGL shaders on the processor (Mesa llvmpipe) | about 35 min |
| encode | build.sh | x264, crf 19 | 3 min |

Checks: `cd src; ../venv/bin/python ../checks/physics.py` and `../venv/bin/python ../checks/pictures.py`.

Identical on the same machine: narration, sound, pictures. Film grain comes from a formula of the frame number.

## What can differ
Another processor or Mesa version can round differently in the last digit of a colour. build.sh joins the published sound (audio/final-mix.m4a), because AAC bytes depend on the ffmpeg build.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None.

## Tested
In a new folder with a space in its path, on the same machine:
- setup.sh (NO_APT=1 NO_VOICE=1) and the sound step ran; captions came out identical.
- Six frames drawn by test.sh against the published mp4 (PSNR, limited by compression):
  - frame 100: average:41.239843
  - frame 1700: average:42.766329
  - frame 3200: average:42.300243
  - frame 5500: average:42.800824
  - frame 5660: average:42.999978
  - frame 6360: average:39.753815
- The join and encode step, on the original 27 pieces, gave the published picture and sound streams exactly.
- The last narration line, remade, matched the recording sample for sample.

## Not yet tested
Drawing all 6,425 frames again from the package, and any run on another machine.
