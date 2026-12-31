# How to rebuild "Lasers"

No video generation model was used. Every picture is drawn by code: JavaScript in `src/web/` draws the atoms, light, crowd, Earth, Moon and
lettering, and Python scripts in `src/bl/` build and light the photoreal sets (ruby laser, desk, observatory, mirror tray, fibres, soup can,
steel) in Blender, as stills with the lamps on separate layers. The JavaScript then moves over those stills and turns the lamps up and down.
A script opens the page in Chrome without a window, asks for frame 0, 1, 2 and so on, and saves each as a picture. ffmpeg joins them.
The voice is the open Kokoro text-to-speech model reading the text in `src/script.py`. Music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh                # pinned tools and downloads, each checked by SHA-256
    bash build.sh                # makes Lasers.mp4 and Lasers.srt
    bash test.sh film.mp4        # optional: draws eight frames and compares them with a finished film

`NO_VOICE=1 NO_BLENDER=1 bash setup.sh` is enough for the plain build, because the recorded sound, the simulation and the Blender stills are
in this package. `REMAKE=1 bash build.sh` runs the simulation, records the narration and mixes the sound again. `STILLS=1` renders the Blender
stills again. `STEP=stills`, `sound`, `people`, `render` or `encode` runs one step only. Finished frames in `src/fr` are kept, so a stopped render carries on;
delete that folder to draw them again.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Stills (STILLS=1) | `bl/maiman.py`, `lrrr.py`, `dome.py`, `desk.py`, `small.py` | 13 pictures and `plates.json` (their brightness scales) in `web/a/` | 20 min |
| Simulation (REMAKE=1) | `sim.py` | `web/a/simA.json`, `web/a/simB.json` | the four together 2 min |
| Voice (REMAKE=1) | `script.py`, `tts.py` | `script.json`, `out/vo.wav`, `web/timeline.json` (start of every sentence) | |
| Music and mix (REMAKE=1) | `audio.py`, then ffmpeg to compress | `out/mix.wav`, `out/final.m4a` | |
| Captions | `srt.py` | `out/film.srt`, `../Lasers.srt` | under 1 s |
| People | `web/bake.mjs` | `web/a/p0..p7.bin`, `web/a/people.json`: 8 people in 32 walking poses and 1 standing pose | under 1 min |
| Pictures | `web/render.mjs`, four at a time | `fr/000000.jpg` to `fr/005826.jpg` (24 a second, 1920 x 1080) | 11 min |
| Join | the last ffmpeg command | `../Lasers.mp4` | 5 min |

`prep/rocketbox.py` shows how the character files were taken from the Rocketbox collection. `checks/asr.py` (after `WITH_ASR=1 bash setup.sh`) writes down what the voice says
and lists differences from the script; `checks/glitch.py` looks for single frames that jump. Run both from `src/`, for example
`../venv/bin/python ../checks/asr.py out/vo.wav`. `checks/number-checks.txt` holds the sums behind numbers shown in the film.

## Why there are two timing files

After a fact-check, three sentences were corrected. The pause after the first one was lengthened so that everything up to 2:17 kept its place, and only the
changed parts were drawn again. The start times of the kept sentences then differ from the new timing file by up to a thousandth of a second. That is
invisible, but it changes bytes. So the kept frames use `web/timeline-a.json`, which is shipped as data, and the others `web/timeline.json`:

| Frames | Timing file |
|---|---|
| 0 to 299, 560 to 3294 | `timeline-a.json` |
| 300 to 559, 3295 to 5826 | `timeline.json` |

`build.sh` gives the final cut directly.

## Random numbers

All of them are seeded except one. In the pictures, `rng(n)` is called with fixed numbers (stars, dust, crowd, atoms). `sim.py` tries seeds 0 to 259 and keeps the one whose
first doublings are most evenly spaced (217); its other run uses seed 3. `audio.py` uses seed 4, and the Blender sets use 3, 5 and 8. The exception: when a Blender
still is saved, a random value of less than one brightness step (out of 255) is added to hide banding, without a seed. Stills rendered again
therefore differ from the shipped ones by about that much.

## Tested

In a new, empty folder with a space in its path, on the type of machine that made the film, after `setup.sh` with `NO_APT=1`:

- The whole film was built. All 5,827 frames are byte for byte the originals, and both the picture stream and the sound stream of the finished
  mp4 are identical to the published film (picture MD5 `52de0c31fcfb7c5a2f9db41300e1457e`, sound MD5 `391a44f3326896d1e9038aa7f6988ed6`).
- `REMAKE=1`: both simulation files, the sentence times, the whole narration, the mix, the compressed sound and the captions are byte for byte the originals.
- The baked people are byte for byte the originals.
- `prep/rocketbox.py` gives byte for byte the 20 shipped character files.
- `STILLS=1`: all 13 Blender stills were rendered again. No pixel differs from the shipped ones by more than 1 step out of 255, and the brightness scales are identical.

Eight frames from `test.sh` against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 150 | 6.250 s | 0.991 | 49.0 dB |
| 720 | 30.000 s | 0.981 | 43.7 dB |
| 1150 | 47.917 s | 0.991 | 50.1 dB |
| 2350 | 97.917 s | 0.991 | 48.5 dB |
| 3400 | 141.667 s | 0.989 | 47.0 dB |
| 4550 | 189.583 s | 0.985 | 43.6 dB |
| 5030 | 209.583 s | 0.991 | 48.8 dB |
| 5700 | 237.500 s | 0.982 | 44.0 dB |

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing needed for the film is missing. One origin is not recorded: `moon.jpg` has exactly the pixels of the Moon picture in the three.js repository, but the
file is saved with different bytes, and where that copy came from was not written down. It is shipped here.

## What can differ

- On another type of processor, the 3D drawing, the voice model, the numpy sound or Blender may differ in the last digit, which nobody would see.
- x264 with a bit-rate cap and several threads can give a slightly different file from run to run. In our test it came out identical, but do not count on it.
- Another build of ffmpeg may compress the sound to slightly different bytes with `REMAKE=1`. The plain build copies the published sound.
- The film was drawn with a locally patched copy of Chrome headless shell 159.0.8154.112. The stock download gives the same bytes when started with the switches in `env.sh`.
- Remade stills carry the unseeded grain described above.

## Not yet tested

- The apt lines in `setup.sh`, and the download of Node 22 when it is missing.
- A rebuild on another machine or another type of processor.
- The film drawn from remade stills. The rebuild above used the shipped ones.
