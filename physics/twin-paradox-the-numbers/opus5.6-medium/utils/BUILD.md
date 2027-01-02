# How to rebuild "The Twin Paradox: The Numbers"

No video generation model was used. Every picture is drawn by the JavaScript in `src/`: `main.js` holds the scenes and their
timing, `lib.js` the people, candles, clocks and lettering, and `three3d.js` the 3D objects (Earth, rocket, star, cakes, plane).
A script opens the page in Chrome without a window, asks for frame 0, 1, 2 and so on, and passes each picture to ffmpeg.
The voice is the ElevenLabs library voice "Miles - Clear Explainer Narrator" (model `eleven_v4`), reading `src/script.txt`. The music and effects are calculated in `src/music.py`.

## Commands

On Ubuntu 24.04, x86_64, with node 22 installed:

    ./setup.sh             # pinned tools and downloads, each checked by SHA-256
    ./build.sh             # makes twin-paradox-the-numbers.mp4 and twin-paradox-the-numbers.srt
    ./test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 ./build.sh` also assembles the narration again from the recorded takes in `src/takes/` and rebuilds the sound. It needs no ElevenLabs account.
Without it, the finished sound in `audio/` is used, already compressed as in the published film.
`STEP=sound`, `STEP=render` or `STEP=encode` runs one step only.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Voice (REMAKE=1) | `tts.py eleven wL5XZMjDi4k4GNoG3ZFW` | `a/vo.wav`, `cues.json` (start of every sentence) | the whole sound step takes up to 5 min |
| Effect times (REMAKE=1) | `shot.mjs events` | `events.json` | |
| Music and mix (REMAKE=1) | `music.py`, then ffmpeg for gain and limiter | `a/mix.wav`, `a/final.wav` | |
| Captions | `srt.py` | `sub.srt` | under 1 s |
| Pictures | `shot.mjs video`, four at a time | pieces of 1000 frames, `r/00000.mp4` and so on, joined as `r/p.mp4` | about 50 min |
| Join and encode | the last ffmpeg command | `../twin-paradox-the-numbers.mp4` | about 4 min |

## Timing and play order

`src/cues.json` holds the start of every sentence, and the scenes are timed from it. `src/cues_old.json` holds the sentence times of the very
first cut. Some scene times in `main.js` were set by hand against it, and the code converts them. It is data and is not remade by the build.
In `src/script.txt`, each line is `id|gap|text`. `gap` is the silence before the line in seconds, and `+` in front of it means that the line belongs to the
same recording as the line before. `{1.5}` is a silence of 1.5 seconds, and `{#name}` marks a word that the pictures wait for (saved in `cues.json` under `marks`).

The scenes were written with the birthday cakes first. `order()` in `main.js` plays the title card (120 frames) before it, and `music.py` and `srt.py`
shift the sound and captions in the same way. The title's first and last frame follow the narration's
timing and are saved in `events.json` under `cut`. `music.py` stops with an error if that cut would fall inside a spoken line.

## The voice

`tts.py` asks ElevenLabs for one recording per passage, 20 in all, so that the melody carries on from sentence to sentence. The answer includes the time of every
letter, which is how numbers appear on the spoken word. Pauses are added afterwards as silence, and the hardest passages are slowed by 7% (others by 3.5%) at the
same pitch, as listed under `PACE` in `tts.py`. ElevenLabs does not promise the same recording twice, even with the same seed, so the original takes are included in
`src/takes/`. A line that you change is recorded again: that needs an ElevenLabs key in the environment variable `ELEVENLABS_API_KEY`, and `pip install requests`.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `rng(n)` in `lib.js` is called with fixed numbers (stars, clouds, grain,
crowd of clocks, muon decays). In the sound, `music.py` uses numpy's generator with seed 4. The voice is not remade (see above).

## What should match

With the same Chrome, ffmpeg and packages, the pictures, voice and sound should come out identical, as tested below on the
same type of processor. On another processor the 3D drawing or the encoder may differ in the last digit, which nobody would see.
The finished file may not have the same checksum as the published one, for the reason at the end of this page.

## Tested

In a new, empty folder with another path, after `setup.sh` (with `NO_APT=1`), on the same machine that made the film.

Frames against the finished mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 47 | 1.567 s | 0.978 | 43.0 dB |
| 4222 | 140.733 s | 0.993 | 48.0 dB |
| 9851 | 328.367 s | 0.991 | 46.8 dB |
| 15480 | 516.000 s | 0.992 | 46.7 dB |
| 21110 | 703.667 s | 0.997 | 54.4 dB |
| 25331 | 844.367 s | 0.992 | 46.4 dB |

- `REMAKE=1 STEP=sound`: the narration, `cues.json`, `events.json`, the final sound and the captions are all byte for byte the original.

This film was later rebuilt in full on an empty Ubuntu 24.04 system, from the public package, on 2 January 2027, in 51 minutes. All 28,146 frames of the compressed picture came out identical, bit for bit, and so did the subtitles. The narration was put together again from the recorded takes, and the music and effects were made again: the sound mix came out identical. The last step, compressing the sound, came out very slightly different, because Ubuntu's build of ffmpeg differs a little from the one used for the film. The package includes the published compressed sound.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Checking the physics

`python checks/check-sums.py` recalculates every sum in the film, and gets the same results from the Lorentz transformation.
`python checks/check-numbers.py` (use `venv/bin/python`) calculates the ages, the flash times and the effect of a turn that takes time.
`checks/check-frames.py` repeats the ages in frames moving with Ada and works out every number shown on the three maps. `cd src && CHROME=../chrome-linux64/chrome node check-flashes.mjs` reads the
arrival times out of the animation itself.
