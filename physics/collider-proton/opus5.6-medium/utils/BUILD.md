# How to rebuild "What If You Were a Proton in a Collider?"

No video generation model was used. Every picture is calculated by the Python code in `src/`, which draws with OpenGL shaders on the
ordinary processor (no graphics card needed). `film.py` holds the scenes and their timing, `sc.py` the shaders (the ball
near light speed, the beam pipe, the glowing proton, the terrain), and `eng.py` the lines, dots, lettering, glow and camera.
Each picture is passed to ffmpeg. The voice is the open Kokoro text-to-speech model reading the script in `vo.py`. The music and effects
are calculated in `audio.py`. The particle collisions are simulated with Pythia 8.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes collider-proton.mp4 and collider-proton.srt
    bash test.sh film.mp4     # optional: draws eight frames and compares them with a finished film

To remake everything from the start, including voice, music, terrain and collisions:

    TILES=1 bash setup.sh
    REMAKE=1 bash build.sh

Without `REMAKE=1` the recorded sound and the stored terrain and collision data are used. `STEP=data`, `STEP=sound`, `STEP=render` or
`STEP=encode` runs one step only. A stopped render goes on where it left off; delete `src/seg/` to draw again.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| data (REMAKE=1) | `terr.py`, `ev.py` | `cache/terr.npz` (heights around Geneva), `cache/ev.npz` (collision tracks) | 10 s |
| sound (REMAKE=1) | `vo.py`, `audio.py`, then ffmpeg for gain and limiter | `audio/vo.wav`, `cues.json` (time of every sentence), `audio/mix.wav`, `audio/final.wav` | 1.3 min |
| sound: captions | `srt.py` | `../collider-proton.srt` | under 1 s |
| render | `seg.py`, four pieces at a time | `seg/000.mp4` to `seg/031.mp4`, 240 frames each | about 11 min |
| encode | the two last ffmpeg commands | `../collider-proton.mp4` | about 2 min |

`sheet.py out.jpg 480 4 10 20 30 40` (run in `src/`) makes a contact sheet: width of each picture, columns, then times in seconds.

## Two files of sentence times

After the film was finished, one sentence was corrected ("up to fifty times hotter") along with two labels. Only pieces 11 and 12 (88 to 104 s)
were redrawn. The new recording moved the later sentences by at most one thousandth of a second. To give the same pictures,
`seg.py` uses `cues.json` for those two pieces and the first cut's times, `cues_first.json`, for all others. `cues_first.json` is data
and is not remade by the build. Voice, music and captions use `cues.json`.

## Random numbers

All are seeded, so nothing changes from run to run. Pictures: numpy generators with seeds 4 (gas-like texture, `sc.py`), 1 (stars) and 12 (bunches),
and one seeded by the frame time for the sparks in a crossing (`film.py`). Sound: seeds 8 and 3 (`audio.py`). Collisions: Pythia seeds 3, 5 and 9 (`ev.py`).
The voice model gave the same result each time.

## Tested

In a new, empty folder with another path (with a space in it), after `setup.sh` with `NO_APT=1 TILES=1`, on the kind of machine that made the film.

- `bash build.sh`, whole film, 13 min: the picture stream and the sound stream are both identical to the published film (same MD5), all 7,493 frames.
  All 32 pieces and the captions are byte for byte the originals.
      picture 78fef10d6bb67c010c7a0b126052a725, sound 3d6b0721926215cc7806b8ca458af75c
      (ffmpeg -i collider-proton.mp4 -map 0 -c copy -f streamhash -hash md5 -)
- `REMAKE=1` for the data and sound steps: the terrain, the collisions, the whole narration, `cues.json`, the mix, the final sound and the
  captions are all identical to the originals.
- `test.sh`: eight frames before compression against the published mp4, which is compressed, so 1.0 is not expected:

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 45 | 1.50 s | 0.984 | 48.0 dB |
| 900 | 30.00 s | 0.974 | 44.9 dB |
| 1700 | 56.67 s | 0.981 | 46.7 dB |
| 2850 | 95.00 s | 0.981 | 46.4 dB |
| 3900 | 130.00 s | 0.982 | 47.0 dB |
| 5000 | 166.67 s | 0.978 | 46.2 dB |
| 6100 | 203.33 s | 0.979 | 46.5 dB |
| 7300 | 243.33 s | 0.969 | 41.3 dB |

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. Every file used by the final cut is here or is fetched by `setup.sh`.

## What can differ

- The software renderer (Mesa llvmpipe) makes its code for the processor it runs on. `build.sh` limits it to the older AVX instructions
  (`GALLIUM_OVERRIDE_CPU_CAPS=avx`), because it once crashed without that. Another processor or Mesa version may change the last digit of some pixels.
- The voice model and Pythia may also differ in the last digit on another processor.
- The final encode has a bit-rate cap and uses several threads (six on 4 cores). In our one full test it came out identical, but another number of
  cores may give a slightly different file.
- The published file may carry extra provenance information added on upload, so compare the streams, not the file checksum.

## Not yet tested

- The `apt-get` line of `setup.sh`: the system packages were already installed here.
- Python 3.12, the default of Ubuntu 24.04. The film was made and rebuilt with Python 3.13.18. Ready-made packages of all pinned versions exist for 3.12.
- A build on another machine or type of processor.

## Checking the physics

With `PY=venv/bin/python`: `$PY checks/check-numbers.py` recalculates the numbers in the film. `$PY checks/check-pictures.py` (after the data step)
compares the drawn ball with a separate point-by-point calculation of light travel, and tests the formulas for the view ahead.
`sources-and-accuracy.md` lists the sources and simplifications.
