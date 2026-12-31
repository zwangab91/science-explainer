# How to rebuild "Neutrino Oscillation"

No video generation model was used. Every picture is drawn by the JavaScript in `src/app/`, using the 3D library three.js. A script opens
the page in Chrome without a window, asks for the picture at each moment, and saves it. ffmpeg joins the 6,567 pictures with the sound.
The voice is the open Kokoro text-to-speech model reading `src/script.py`. The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes neutrino-oscillation.mp4 and neutrino-oscillation.srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also recalculates the physics, fetches the terrain and the figure again, records the voice again and remakes the
sound. Without it, the results included here are used. `STEP=prepare`, `voice`, `sound`, `render` or `encode` runs one step only.
Keep about 6 GB of disk free.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Physics (REMAKE=1) | `prep_osc.py` | `app/osc.json`: shares of each kind along the beam and inside the Sun | the whole prepare step takes 15 s |
| Terrain (REMAKE=1) | `prep_japan.py`, `prep_terrain.py` | `app/tex/japan.bin`, `app/tex/jp*` | |
| Figure (REMAKE=1) | `prep_person.py`, `prep_jacket.py` | `app/a/` | |
| Voice (REMAKE=1) | `tts.py` | `out/vo.wav`, `app/timeline.json` (start and end of every sentence) | 40 s |
| Sound (REMAKE=1) | `audio.py` | `out/mix.wav` | 45 s |
| Captions | `srt.py` | `out/film.srt` | under 1 s |
| Pictures | `app/render.mjs`, four at a time | `fr/000000.jpg` to `fr/006566.jpg` | about 20 min |
| Join and encode | the last ffmpeg command | `../neutrino-oscillation.mp4` | 3 min |

## Where things are

- `script.py`: the narration, line by line, with the scene each line belongs to and the pause after it.
- `app/s1.js`: the mine, the tank, the Sun, the chlorine atoms, the count, the ringing Sun, the ending.
- `app/s2.js`: the three kinds, the pendulums, the three waves, the beam across Japan.
- `app/s3.js`: the Canadian detector, the bead jars, the change inside the Sun, the masses.
- `app/main.js`: the drawing engine (depth of field, glow, color, lettering). `kit.js`, `a.js`, `com.js` and `people.js` hold shared parts.
- `check-film.py film.mp4`: loudness, black or frozen stretches. `asr.py sound.wav`: writes down the narration with a speech recognizer
  and compares it with the script. It needs sherpa-onnx and its English base Whisper model, which `setup.sh` does not install.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `rng(n)` and `hash(n)` in `kit.js` get fixed numbers (stars, rock,
streaks, beads). In the sound, `audio.py` uses numpy's generator with seed 1. The voice gave the same result each time.

## Tested

In a new, empty folder whose path contains a space, after `setup.sh` (with `NO_APT=1`), on the same type of machine that made the film.

Six frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR | Against the original uncompressed frame |
|---|---|---|---|---|
| 400 | 13.333 s | 0.980 | 44.9 dB | identical file |
| 1300 | 43.333 s | 0.986 | 47.6 dB | identical file |
| 2800 | 93.333 s | 0.986 | 46.1 dB | identical file |
| 4200 | 140.000 s | 0.976 | 43.9 dB | identical file |
| 4900 | 163.333 s | 0.982 | 44.6 dB | identical file |
| 6300 | 210.000 s | 0.979 | 44.7 dB | identical file |

Closer checks against the original working files:

- 164 more frames, one every 40 from the start to the end of the film, were drawn again. All 164 files are byte for byte the originals.
- `REMAKE=1 STEP=prepare`: the physics, the terrain, the figure and its jacket are all byte for byte the originals.
- `REMAKE=1 STEP=voice`: the whole narration (every line) and its timings are identical.
- `REMAKE=1 STEP=sound`: the mix and the captions are identical. Its last level setting and AAC coding gave the published sound stream (same MD5).
- `STEP=render` was stopped and continued: it draws only the pictures that are missing.
- `STEP=encode`, given the original pictures: sound and captions are identical to the published film (same MD5). The picture stream is not, see below.

## What can differ

- The encoder command has a bit-rate cap and uses several threads, so x264 gives a slightly different file each run. Two runs from the same
  pictures looked the same (SSIM 0.997 between them over the first 40 seconds).
- On another processor the 3D drawing or the voice model may differ in the last digit, which nobody would see.
- ffmpeg from plain Ubuntu may give slightly different AAC bytes. That is why the film's own compressed sound is included and used unless `REMAKE=1`.
- Terrain tiles are fetched from a live address. If they are ever updated, `REMAKE=1` would change the land a little. The maps used are included.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- `src/inputs/leo_body_color.orig.jpg` is the figure's clothing texture with a small chest logo painted over. The command that did this was not
  kept, so the finished file is included instead. The figure is only seen from behind.

## Not yet tested

- A full rebuild of every frame in one go, and the `apt-get` lines of `setup.sh`, on another machine.
- The download of Node inside `setup.sh`, because this machine already had version 22.
