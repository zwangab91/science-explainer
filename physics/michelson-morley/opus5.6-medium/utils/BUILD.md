# How to rebuild "The Michelson–Morley Experiment"

No video generation model was used. Every picture is drawn by the JavaScript in `src/`: `main.js` holds the scenes, their timing and
the lettering, `earth.js` the Earth, `river.js` the river and boats, `lab.js` the stone, mercury and mirrors, and `lib.js` shared parts
(light ribbons, sky, streaks). `render.mjs` opens the page in Chrome without a window, asks for one frame after another, and passes each
picture to ffmpeg. The voice is the open Kokoro text-to-speech model reading the lines in `sound/narration.py`. The music and effects are
calculated in `sound/mix.py`. Scene times follow the spoken lines, through `sound/timeline.json`.

## Commands

On Ubuntu 24.04, x86_64 (`setup.sh` fetches node 22 if it is not there):

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes michelson-morley.mp4 and captions.srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also records the narration again and rebuilds the sound. Without it, the recorded mix in `audio/` is used.
`STEP=sound`, `STEP=render` or `STEP=encode` runs one step only. Pieces already in `work/` are kept, so an interrupted run can go on.
Delete `work/` to draw everything again.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes | Time |
|---|---|---|---|
| Voice (REMAKE=1) | `narration.py` | `sound/voice.wav`, `sound/timeline.json` | the whole sound step takes about 2 min |
| Music and mix (REMAKE=1) | `mix.py`, then ffmpeg for gain and limiter | `sound/mix.wav`, `work/final.wav` | |
| Captions | `captions.py` | `captions.srt` | under 1 s |
| Pictures | `render.mjs video`, four pieces at a time | `work/*.mp4` | about 90 min (measured in the full rebuild below) |
| Join and encode | the ffmpeg commands of the encode step | `michelson-morley.mp4` | about 4 min |

The film has 6,154 frames at 24 per second (4:16), 1920 x 1080.

## Why the opening is made twice

The topic title was added to the opening shot after the film had been encoded. Only the first 129 frames were encoded again, and they were
joined to the rest of the finished file without a second encode. `build.sh` does the same: it draws the first 240 frames
both ways (`FIRST_OPENING=1` gives the older opening without the title), encodes the whole film with the older one, and then puts the new
opening in front. The viewer only ever sees the new one. A single encode with the new opening would look the same but would not give the same file.
The join depends on ffmpeg placing a key frame at 5.375 s, which the pinned version does. `build.sh` stops with a message if the frame count is wrong.

## Two timing files

A few lines near the end were rewritten after the first cut. The lines before them keep the start times of that first cut, which are read from
`sound/timeline_first_cut.json`. That file is data and is not remade by the build. The later lines are placed by the pauses in `narration.py`.
The voice model says "Michelson" wrongly, so `narration.py` replaces its phonemes with the right ones.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `rng(n)` in `lib.js` is called with fixed numbers (air particles, trees, stone,
bricks, streaks, city glow). In the sound, `mix.py` uses numpy's generator with seed 7. The voice gave the same result each time.

## Tested

In a new, empty folder with another path that contains a space, after `NO_APT=1 bash setup.sh`, on the same type of machine that made the film.

Six frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 60 | 2.500 s | 0.984 | 46.2 dB |
| 700 | 29.167 s | 0.988 | 47.1 dB |
| 1900 | 79.167 s | 0.979 | 42.9 dB |
| 2900 | 120.833 s | 0.994 | 50.2 dB |
| 4200 | 175.000 s | 0.995 | 51.1 dB |
| 5500 | 229.167 s | 0.973 | 41.1 dB |

Closer checks against the original working files:

- Seven pieces were drawn again in full: both versions of frames 0 to 239, and frames 720 to 959 and 2880 to 3119. All are byte for byte the originals.
- `REMAKE=1`: all 45 spoken lines, `timeline.json`, the mix, the final sound and the captions are byte for byte the originals.
- The encode step, given those seven pieces and the original files of the other 23: picture and sound streams identical to the published film (same MD5 of both).
  Picture `68b487032dfe7382001d220a40576fa3`, sound `bd2453ebb2cbfb3e86c3c9a18969e04f`. To repeat this check:
  `ffmpeg -v error -i michelson-morley.mp4 -map 0 -c copy -f streamhash -hash md5 -`

## What can differ

- On another processor the 3D drawing, the voice model or the encoder may differ in the last digit, which nobody would see.
- The published file carries extra provenance information added on upload, so compare pictures and sound, not file checksums.
- `voice.wav` stores the time it was written in its header, so its checksum changes. The sound in it does not.
- The compressed (AAC) sound depends on the build of ffmpeg, even at the same version, so the published AAC is included as `audio/final-mix.m4a` and used by default.
  `REMAKE=1` encodes the new sound instead.
- The packages are pinned, but Python itself is whatever `python3` is on your machine (3.13 when the film was made).

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing.

## Full rebuild on another system

On 31 December 2026 the whole film was made from this package on an empty Ubuntu 24.04 system: `setup.sh` with its apt steps, then `REMAKE=1 bash build.sh`.
The remade sound mix and all 6,154 frames of the compressed picture are identical to the published film (picture MD5 as above). The AAC sound differed slightly,
because Ubuntu's build of ffmpeg is not the one the film was made with. With the published AAC file, now included, a repeated encode step
gave both streams identical. The processor was of a similar type (Intel Xeon).

## Not yet tested

- Another type of processor.
