# How to rebuild "Nash equilibrium"

No video generation model was used. Every picture is drawn by the JavaScript in `src/`: `main.js` holds the scenes, the traffic simulation,
the camera moves, the captions and their timing, and `lib.js` the buildings, cars, roads, lights, sky and the glow and blur added at the end.
A script opens the page in Chrome without a window, asks for frame 0, 1, 2 and so on, and passes each picture to ffmpeg.
The voice is the open Kokoro text-to-speech model. The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64, with node 22 installed:

    ./setup.sh             # pinned tools and downloads, each checked by SHA-256
    ./build.sh             # makes nash-equilibrium.mp4 and nash-equilibrium.srt
    ./test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 ./build.sh` also records the narration again and rebuilds the sound. Without it, the recorded mix in `audio/` is used.
`STEP=sound`, `STEP=render` or `STEP=encode` runs one step only. If the drawing is stopped, running it again continues with the missing pieces.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Voice (REMAKE=1) | `narr.py`, `fix.py`, `narr2.py` | `voice.wav`, `timing.json` (start and end of every line) | the whole sound step takes 2 min |
| Music and mix (REMAKE=1) | `audio.py`, then ffmpeg loudnorm | `mix.wav`, `a/final.wav` | |
| Captions | `srt.py` | `nash.srt` | under 1 s |
| Pictures | `render.mjs vid`, 20 pieces, four at a time | `seg/*.mp4` | 40 min estimated from the test pieces (about 3 frames per second in all) |
| Join and encode | the last ffmpeg command | `../nash-equilibrium.mp4` | 5 min |

The narration takes three passes because the film was corrected twice: `narr.py` is the first recording, `fix.py` mends one mispronounced
word, and `narr2.py` replaces ten lines after a fact check. The film's own words are therefore those in `timing.json`.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `rng(n)` in `lib.js` is called with fixed numbers (buildings, trees, crowd,
stadium, shots). The traffic has no random numbers. It is stepped 60 times a second from a fixed start, so a piece that begins in the middle
first runs the cars forward without drawing. In the sound, `audio.py` uses numpy's generator with seed 1. The voice gave the same result each time.

## What should match

With the same Chrome, ffmpeg and packages, the pieces, voice, sound mix and captions should come out identical, as tested below on the same type of
processor. On another processor the 3D drawing, the voice model or the encoder may differ in the last digit, which nobody would see.
The finished mp4 will not have the same checksum: the last encode has a bit-rate cap and six threads, which gives a slightly different file each run.

## Tested

In a new, empty folder with another path, after `setup.sh` (with `NO_APT=1`), with the public Chrome that `setup.sh` fetches, on a machine of the type
that made the film.

Closer checks against the original working files:

- Six pieces were drawn again in full, 1,134 frames: 0 to 871 and 6976 to 7237. Each file is byte for byte the original.
- The first 8 frames of twelve other pieces, and the first 20 of the remaining two (starting at 2616 and 5232), are identical to the originals after decoding.
- `REMAKE=1`: the whole narration, `timing.json`, the mix, the final sound and the captions are all byte for byte the original.
- `STEP=encode`, given the original pieces: the joined opening is byte for byte the original and the sound stream is identical to the published film
  (same MD5). The picture stream differs, for the reason given above.

Six frames against the published mp4. It is compressed and carries film grain, which compression softens, so 1.0 is not expected:

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 60 | 2.000 s | 0.973 | 42.0 dB |
| 1500 | 50.000 s | 0.969 | 41.4 dB |
| 2670 | 89.000 s | 0.964 | 39.6 dB |
| 3700 | 123.333 s | 0.960 | 38.7 dB |
| 5530 | 184.333 s | 0.974 | 44.3 dB |
| 6900 | 230.000 s | 0.963 | 39.9 dB |

The original pieces score about the same against the published mp4 (0.979, 0.973 and 0.965 at frames 60, 2670 and 3700), so the difference
comes from the last compression, not from the drawing.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The whole film has not been drawn from this package in one go. Six of its 20 pieces were drawn in full,
  the other 14 only for their first frames, as listed under "Tested".
- The film was first drawn with a repackaged copy of Chrome 159.0.8154.112, which is not public. The public build gave identical files in the tests above.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- `setup.sh` was tested with `NO_APT=1`. Its two apt steps were not run.

## Checking the numbers

`python3 checks/check-numbers.py` tests every possible split of the 4,000 drivers and prints each travel time shown in the film (about 30 s).
`cd checks && ../venv/bin/python check-narration.py ../src/a/final.wav` writes down what a speech recogniser hears where it differs from the script.
It needs the Whisper model in `INPUTS.md`, unpacked in `models/`.
