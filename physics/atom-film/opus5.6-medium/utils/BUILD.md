# How to rebuild "What if you were an atom?"

No video generation model was used, and no JavaScript, game engine or 3D package. Every picture is calculated by a small C++ program
written for this film, `src/main.cpp` (with `core.h` and `eye.h`). It places millions of points of light where the equations say the
electron is likely to be, adds up their light, and writes the frame. The voice is the open Kokoro text-to-speech model reading `src/script.py`.
The music and effects are calculated in `src/audio.py`. The words on screen are drawn by ffmpeg.

## Commands

On Ubuntu 24.04, x86_64:

    ./setup.sh              # pinned tools and downloads, each checked by SHA-256
    ./build.sh              # makes what-if-you-were-an-atom.mp4 and .srt
    ./test.sh film.mp4      # optional: draws six frames and compares them with a finished film

`REMAKE=1 ./build.sh` also runs the water simulation, records the narration, and makes the sound and labels again. Without it, the
copies in `data/` and `audio/` are used. `STEP=prepare`, `sound`, `labels`, `render` or `encode` runs one step only, in that order.
The result is the final cut directly. Nothing has to be edited in afterwards.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Command inside build.sh | Writes | Time |
|---|---|---|---|
| Water (REMAKE=1) | `md.cpp`: 512 water molecules, SPC/E model | `out/md.bin` | about 40 s with the machine free |
| Voice (REMAKE=1) | `tts.py af_heart 0.93`, then `patch.py` | `out/narr.wav`, sentence times `out/t0.json`, `out/t1.json` | about 2 min |
| Renderer | `gen.py`, then g++ | `src/times.h`, `render` | 4 s |
| Sound (REMAKE=1) | `audio.py`, ffmpeg loudnorm, `finish.py sound` | `out/mix.wav`, `final.wav`, `final2.wav` | 1.3 min |
| Labels and captions (REMAKE=1) | `render lw`, `render trk`, `ass.py`, `finish.py labels` | `out/o2.ass`, `out/captions2.srt` | 30 s |
| Pictures | `render.sh 1920 1080 12 fin 6049 50`, four at a time | `fin/00000.mkv` to `06000.mkv`, 1.6 GB | about 17 min |
| Encode | the last two ffmpeg commands | the finished film | about 5 min |

## Why there are two sets of sentence times

The film was finished once, then three narration lines were corrected (`script_v1.py` has the first wording, `script.py` the final one).
`patch.py` records only those three and sets them into the first recording. Pictures, music and labels still follow the first
times (`t0`), and the captions follow the corrected ones (`t1`). `build.sh` handles both.

The film also opens with a 3.4 s title on black, added in the encode step. So film frame n shows drawn frame n-83 up to film frame 2783,
n-84 up to 5885, and n-85 after that. The number changes because the 121 pieces each run a fraction of a millisecond long, and ffmpeg
repeats a frame twice to fill the time.

## Random numbers

- Pictures: the points come from fixed seeds in the code and each frame starts afresh, so frames can be drawn in any order or in any pieces.
- Sound: numpy's generator with seed 4.
- Water: starting positions and speeds use seed 5. The run itself is not repeatable. See below.
- Voice: gave the same result each time.

## What should match

On the same type of processor: voice, sound, captions, labels and drawn frames come out identical from run to run.

- **Water simulation: a new run will differ.** Four cores add up the forces in whatever order they finish, and in a liquid such rounding
  differences grow until every molecule is somewhere else. It behaves the same on average, but it is not the same water. That is why
  `data/md.bin` is included and used unless you set `REMAKE=1`. To remake everything else but keep the film's water, copy
  `data/md.bin` to `out/` after `REMAKE=1 STEP=prepare`.
- **Another processor:** the code is compiled for the machine it runs on (`-march=native -ffast-math`). The film was made on an
  Intel Xeon at 2.30 GHz with AVX-512. Another type can round differently, which may move faint specks by a hair.
- **Final encoding:** where the picture hits the 20 Mbit/s limit, ffmpeg's encoder makes slightly different choices from run to run.

## Tested

In a new, empty folder with another path (with a space in it), after `NO_APT=1 ./setup.sh`, on the same type of machine that made the film.

Six frames drawn again and compared with the published mp4. The last two columns compare the original working frames with the
published mp4 in the same way. They show how much of the difference is only the mp4's compression of fine grain.

| Film frame | Time | SSIM | PSNR | Original: SSIM | Original: PSNR |
|---|---|---|---|---|---|
| 300 | 12.500 s | 0.974 | 43.2 dB | 0.979 | 44.7 dB |
| 1000 | 41.667 s | 0.978 | 44.1 dB | 0.981 | 45.2 dB |
| 2300 | 95.833 s | 0.970 | 44.8 dB | 0.971 | 45.1 dB |
| 3400 | 141.667 s | 0.965 | 42.3 dB | 0.966 | 42.5 dB |
| 4600 | 191.667 s | 0.968 | 43.9 dB | 0.968 | 44.1 dB |
| 5700 | 237.500 s | 0.966 | 43.9 dB | 0.966 | 44.0 dB |

Closer checks against the original working files:

- Eight pieces of 50 frames were drawn again in full. Pieces 300, 600, 1250 and 1550 are identical to the originals. Pieces 2200, 3300, 4500
  and 5600 are not, but very close: SSIM 0.991 to 0.997, PSNR 49 to 55 dB (see the end of this page).
- `REMAKE=1`: the whole narration, both sets of sentence times, the mix, the final sound, the labels and the captions are byte for byte the originals.
- `STEP=encode`, given the original pieces: the sound stream is identical to the published one. Every frame compared from the start to 240 s is identical
  too. From 243.7 s to the end the picture differs slightly (about 34 dB at worst), because the encoder reaches its size limit at 244 s.
- `checks/check-physics.py` ran and gave the expected values.

The whole film was not drawn again from start to finish, and the apt step of `setup.sh` was not run. The two voice model files were
copied in and passed the SHA-256 check, rather than being downloaded again.

## Known gaps

What is really missing:

- Most of the film was drawn by an earlier version of `main.cpp`, which was not kept. One scene, the distant atom coming closer (drawn frames
  1250 to 1599), was then changed and drawn again with the version here. That is the likely reason why some later pieces differ in the
  last digits. The scenes, positions and timing are the same, and the difference cannot be seen.

## What can differ, and notes

- The water differs if you simulate it again, as explained above.
- The working pieces are stored with ffmpeg's default colour conversion (BT.601), while the finished file is labelled BT.709. Players therefore
  show colours slightly shifted from what the renderer calculated. The build keeps this so that it matches the published film.
- The picture starts about 0.1 s later than the labels and sound, because of how ffmpeg pads the opening. This is also kept.
- The published file may carry extra provenance information, so compare pictures and sound, not file checksums.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine (`PYTHON=...` picks another).

## Checking the physics

After `STEP=prepare`, run these from this folder:

    venv/bin/python checks/check-physics.py    # hydrogen lines, lifetime, the bond, and the structure of the simulated water
    ./render 320 180 chk                       # average positions in the drawn clouds, next to the exact values
