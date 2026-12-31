# How to rebuild "Symmetry and Generalized Symmetries"

No video generation model was used. Every picture is drawn by the JavaScript in `src/`: `scenes.js` holds the 13 scenes and the
timeline, `lib.js` the glowing lines, beads, dials, soap films and metal, `phys.js` the solved physics, and `main.js` the glow, lettering and
final picture. `render.mjs` opens the page in Chrome without a window, asks for frame 0, 1, 2 and so on, and passes each picture to ffmpeg.
The voice is the open Kokoro text-to-speech model reading `src/script.py`. The music and effects are calculated in `src/music.py`.
`SOURCES.md` lists the papers, the derivations and what is simplified.

## Commands

On Ubuntu 24.04, x86_64, with node 22 installed:

    ./setup.sh             # pinned tools and downloads, each checked
    ./build.sh             # makes symmetry.mp4 and symmetry.srt
    ./test.sh film.mp4     # optional: draws seven frames and compares them with a finished film

`REMAKE=1 ./build.sh` also records the narration again, reruns the simulations and rebuilds the sound. Without it, the files in `audio/` and
`assets/` are used. `STEP=sound`, `STEP=simulate`, `STEP=render` or `STEP=encode` runs one step only.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes | Time |
|---|---|---|---|
| Voice (REMAKE=1) | `voice.py`, then `patch_vo.py`, then `patch2.py`, in that order | `audio/vo.wav`, `src/cues.json` (start and end of every line) | whole sound step: 3 min |
| Music and mix (REMAKE=1) | `music.py` | `audio/mix.wav` | |
| Captions | `srt.py` | `symmetry.srt` | under 1 s |
| Simulations (REMAKE=1) | `flake.py`, `mag.py`, `phys.py` | `assets/` | 1 min |
| Pictures | `render.mjs`, 40 parts of 189 frames, four at a time | `work/parts/*.mp4` | about 25 min |
| Join and encode | the last ffmpeg command | `symmetry.mp4` | about 2 min |

The two patch scripts re-record four lines (years, the name Noether, and the corrected superconductor line) and place them exactly where the first
recording had them, so the picture timing did not change. `src/script.py` still has the first wording of the superconductor line; the final
wording is in `patch2.py` and `src/cues.json`.

## Random numbers

All are seeded. Pictures: `rng(n)` in `lib.js` with fixed numbers. Sound: numpy generator with seed 4. Compass needles: `phys.py` tries seeds
0, 3, 6 ... 42 and keeps the only one that lines up fully, seed 6. The voice gave the same result each time.

## What should match

With the same Chrome, ffmpeg and packages everything should come out identical, as tested below. On another type of processor the
drawing, the voice model or the encoder may differ in the last digit, which nobody would see. There is no compiled code of ours in this film.

## Tested

In new folders with other paths, after `setup.sh` (with `NO_APT=1`), on the same type of machine that made the film.

Seven frames against the published mp4. The mp4 is compressed and the film has fine grain, so 1.0 is not expected:

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 90 | 3.000 s | 0.975 | 41.8 dB |
| 1400 | 46.667 s | 0.976 | 44.6 dB |
| 3300 | 110.000 s | 0.976 | 43.5 dB |
| 4000 | 133.333 s | 0.979 | 42.9 dB |
| 5280 | 176.000 s | 0.970 | 40.0 dB |
| 5955 | 198.500 s | 0.977 | 44.8 dB |
| 6840 | 228.000 s | 0.977 | 42.6 dB |

Closer checks against the original working files:

- `REMAKE=1`: the whole narration, `cues.json`, the sound mix, the captions and all five simulation files are byte for byte the original.
- The whole film was redrawn, all 7,542 frames. All 40 parts are byte for byte the original parts.
- After the last encode, the picture and sound streams are identical to the published mp4 (MD5 of both streams together:
  `c3ad13d50220de7eb299e019bb91b0c9`), and so are the captions. To repeat this check on any copy:
  `ffmpeg -i film.mp4 -map 0:v -map 0:a -c copy -f md5 -`

The apt steps of `setup.sh` were not run.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The published file carries slightly different container data, added on upload, so compare pictures and sound, not file checksums.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Checking the physics

`node src/test_phys.mjs` checks energy and momentum in the collisions and the pendulum, and that the light wave and field lines obey Maxwell's equations.
