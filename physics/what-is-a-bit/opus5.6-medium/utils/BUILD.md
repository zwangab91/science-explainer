# Rebuilding "What Is a Bit?" (3 min 36 s, 1080p, 24 frames a second)

The film is computer code, not the output of a video generation model. C++ programs draw the world map, the forking roads and the wall of lamps as light added up on a plain picture. JavaScript (three.js) draws the square and the letters in a browser without a window. Python writes the words on screen, the music and the subtitles. The voice is Kokoro, an open-source text-to-speech model.

## Quick start

On Ubuntu 24.04, x86-64, no graphics card needed, about 25 GB of free disk and 16 GB of memory:

    bash setup.sh
    bash test.sh "What Is a Bit.mp4"    # draws a few frames and compares them with the published film
    bash build.sh                       # the whole film
    REMAKE=1 bash build.sh              # also remakes the narration, music, mix and subtitles

The result is `build/out/What Is a Bit.mp4`. If it stops, run it again: finished pieces are kept. Delete a piece in `build/seg` or `build/fr` to make it again.

## Steps

Times are from a 4-core Intel Xeon at 2.1 GHz, often with two steps running side by side.

| Step | Code | Writes | Time |
|---|---|---|---|
| 0. Install, download | `setup.sh` | `tools/` | a few minutes, 3 GB of downloads |
| 1. Narration, music, mix | `script.py` (the words), `tts.py`, `mkq.py` (when each answer falls), `audio.py`, `srt.py` | `out/*.wav`, `web/timeline.json` | copied from `data/` unless REMAKE=1; then about 2 min |
| 2. Compile | `sim/map.cpp`, `fork.cpp`, `wall.cpp` | programs | 10 s |
| 3. Read the population map, place people in buildings, split the world in half 23 times, draw coastlines | `sim/kontur.py`, `sim/kd.py`, `sim/land.py`, `sim/city.py` | `sim/hex.npy`, `xyz.bin`, `pop.bin`, `dep.bin`, `kd.json`, `l0` to `l6` | about 3 min |
| 4. Map shots | `mapdrv.py` (camera, lines, switching off), `sim/map` | `seg/A.mkv`, `P.mkv`, `Z.mkv` | 10 min |
| 5. Forking roads | `forkdrv.py`, `sim/fork` | `seg/F.mkv` | 6 min |
| 6. Square and letters | `web/` and `weblet/`, `render.mjs` | `fr/crowd`, `fr/let` | 12 min |
| 7. Wall of lamps | `walldrv.py`, `sim/wall` | `seg/W.mkv` | 2 min |
| 8. Words, joins, encoding | `compose.py`, `hud.py`, ffmpeg | the film | about 10 min |

`web/timeline.json` holds the start of every sentence. Pictures and sound are timed from it.

The published film is the version corrected after an independent fact-check. Three reworded sentences keep the time slots of the first recording (`SLOT` in `tts.py`), so the pictures did not have to be drawn again.

## Random numbers

All are seeded: places of people inside buildings (`sim/kd.py`, 7), the 989 people in the square (`web/film.js`, 11), turns of the road (`sim/fork.cpp`, 5), random lamps (`walldrv.py`, 8 and the frame number), random letters (`letters.py`, 3), music (`audio.py`, 21). Film grain depends only on the frame number.

## Other scripts

- `sim/osm.py` made the four map extracts in `data/maps`: `python osm.py 2026-12-16.0 28.90,29.16,40.93,41.12 ""` and `python osm.py 2026-12-16.0 12.30,12.62,41.80,42.01 rome_`, run in the folder above `sim`. Overture removes old releases, so the extracts are included.
- `people/conv.py`, `people/bake.html`, `people/bake.mjs` turned the Rocketbox figures into `web/a/p*.bin` and `p*.png`; `web/lod.mjs` made the simpler distant copies.
- `asr.py` listens to the narration with a speech recogniser and lists words that differ from the script. It needs `sherpa_onnx==2.0.4` and its model `sherpa-onnx-whisper-base.en`, which setup.sh does not install.

## Tested

The archive was unpacked into a new folder whose path contains a space, with the packages from `requirements.txt` and the public browser.

- **Map preparation (step 3), from the Kontur file:** all 12 working files are identical, byte for byte. It took under 3 minutes.
- **Frames drawn from scratch by `test.sh`, against the published mp4:** SSIM 5.0 s 0.982, 30.0 s 0.977, 50.0 s 0.986, 72.0 s 0.969, 97.0 s 0.987, 112.0 s 0.987, 145.0 s 0.982, 170.0 s 0.982. The differences come from video compression. PSNR is 39 to 42 dB.
- **Browser:** the frame at 72.0 s from the public browser is identical to the one used in the film.
- **Narration, timing, subtitles, music and mix:** all remade, all identical byte for byte.
- **Words, joins and encoding (step 8):** run on the original pieces from the unpacked copy. Picture and sound streams are identical to the published film, byte for byte. It took 7 minutes with 6 processes.

## What can differ

- `-march=native -ffast-math` rounds differently on another processor, so single pixels of the map, the forks and the lamp wall may change by a step or two. The voice may differ in its last digits.
- With REMAKE=1 the sound is compressed again, and another build of ffmpeg gives slightly different AAC bytes. Without it, the published film's own compressed sound (`data/final-mix.m4a`) is used.

## Not yet tested

- `setup.sh` on an empty Ubuntu system, including its apt-get line and the 2.4 GB download (the same file was used from disk).
- Drawing every frame again from the unpacked copy in one go. The pieces were checked by the sample frames above.
- Fetching the map extracts again with `sim/osm.py`, and `letters.py` from the unpacked copy.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- `people/conv.py` does not copy the two idle animation files (`f_idle.fbx`, `m_idle.fbx`) that `bake.html` reads, and which Rocketbox idle clips they were was not written down. The baked figures themselves are included, so the film does not depend on this.
