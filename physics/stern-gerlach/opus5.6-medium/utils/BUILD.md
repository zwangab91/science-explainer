# How "Quantum Spin" is made, and how to rebuild it

The film (3:58, 1920x1080, 30 frames a second) is a computer drawing, not the output of a video-generation model. JavaScript code (three.js) describes each scene, a browser without a window draws all 7,149 frames one by one, and ffmpeg joins them with the sound. The voice is an open text-to-speech model (Kokoro). The music and effects are calculated in Python.

## Quick start

You need Ubuntu 24.04 on an x86-64 processor, Python 3.13 (with venv), Node 22, ffmpeg 6.1, curl and unzip.

    bash setup.sh        # pinned packages, voice model, browser (about 600 MB, checksums tested)
    bash build.sh        # writes build/Quantum Spin.mp4 and build/Quantum Spin.srt

`REMAKE=1 bash build.sh` also remakes the plate pictures, the voice and the sound instead of using the stored copies.
`PICK=600,2400 bash build.sh render` draws only those frames. `JOBS=8` uses eight browsers. Rendering resumes where it stopped.
If the browser does not start, install the usual system libraries that Chromium needs.

## Steps

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Code | Writes | Time |
|---|---|---|---|
| physics | `src/phys.py` | `src/app/d/` (field map, field lines, plate pictures), `src/results.json` | with voice and sound, 2 min in all |
| voice | `src/tts.py`, text in `src/script.py` | `src/out/vo.wav`, `src/app/timeline.json` (when each sentence starts and ends) | see above |
| sound | `src/audio.py`, then a loudness step with ffmpeg | `src/out/mix.wav`, `src/out/m2.wav` | see above |
| captions | `src/srt.py` | `build/Quantum Spin.srt` | under 1 s |
| render | `src/app/render.mjs` opens `index.html` and asks it for each frame | `build/frames/*.jpg` | about 30 min |
| encode | ffmpeg command in `build.sh` | `build/Quantum Spin.mp4` | 6 min |

The physics, voice and sound steps only copy the stored results unless `REMAKE=1` is set.

## Where things are in `src/app`

- `film.js`: opening, title, 1921 laboratory, magnet, force on an atom, expected smear, end.
- `film2.js`: cigar and plate, two spots, turned magnet, chain of magnets, silver atom, spinning ball, iron wire, fridge and scanner, last shot.
- `mk.js`: the magnet, atoms with arrows and glass plate. `kit.js`: small helpers. `main.js`: camera blur, glow, colour, text and frame output.
- `ends.json`: shot start and end times, used only for test stills of single scenes.

Checks used while making it, not needed for the build: `glitch.py` (looks for one-frame jumps), `asr.py` (has a speech recogniser listen to the voice; run setup.sh with `WITH_CHECK=1`), `sheet.sh` (contact sheet of stills).

## Two timelines

After a fact-check, the plate scene was rewritten and became 259 frames (8.63 s) longer. The part after it (frame 2920 onward) was kept from the first cut and moved. Beads, wobbling atoms and film grain are placed by absolute time, so this part must be drawn with the first cut's clock. `build.sh` does that: frames 0 to 2919 use `timeline.json`, and frames 2920 to 7148 use `timeline-first.json` with the frame number reduced by 259. It gives the final cut directly. `src/first-cut/` holds the script that made the first timeline.

## Random numbers

All are fixed. `phys.py` and `audio.py` use NumPy generators with seed 1. The scenes use a hash of each object's number, not a random generator. Nothing depends on the date or the number of browsers.

## What to expect

- **Same processor type and versions:** plate pictures, sentence times, voice, sound mix and captions came out identical, bit for bit.
- **Frames:** close, not always identical. Text edges and glow can differ by a few brightness levels out of 255.
- **Other processors:** the voice model and the software drawing may round differently, so expect tiny differences. If the voice changes length by a hair, keep the stored `timeline.json`.

## Tested

Done in a new empty folder with a different path (one with a space in it), with everything downloaded fresh by `setup.sh`.

Ten frames against the same frames of the published mp4. The mp4 is compressed, so 1 is not possible.

| Frame | Time (s) | SSIM against the mp4 | Against the original uncompressed-stage JPEG |
|---|---|---|---|
| 60 | 2.00 | 0.987 | identical file |
| 450 | 15.00 | 0.983 | identical file |
| 600 | 20.00 | 0.977 | PSNR 62 dB |
| 1950 | 65.00 | 0.981 | identical file |
| 2400 | 80.00 | 0.980 | PSNR 55 dB |
| 2800 | 93.33 | 0.993 | PSNR 64 dB |
| 3300 | 110.00 | 0.983 | PSNR 63 dB |
| 4300 | 143.33 | 0.983 | PSNR 62 dB |
| 5850 | 195.00 | 0.977 | PSNR 39 dB (glow slightly different, mean 2 levels of 255) |
| 7000 | 233.33 | 0.982 | PSNR 64 dB |

- **Voice:** all 29 lines remade, identical to the recording, sample for sample.
- **Sound mix:** remade, identical, sample for sample.
- **Physics and first timeline:** remade, identical.
- **Encode:** run on the original frames, it gave the same video and audio streams as the published film.

## Known gaps

What is really missing:

- The film was drawn with a locally patched build of the same browser version (159.0.8154.112), which may not be shared. The package uses the public build. With the patched build, five of six test frames were identical files and the sixth differed by at most 3 levels of 255. With the public build the small differences in the table remain. The flag `--font-render-hinting=none` in `render.mjs` is there so that text falls in the same place.

## What can differ, and notes

- A few shots were redrawn during the making (glare in frames 1878 to 2183 and in the chain of magnets, a caption near 3:23). The code here is the final state and draws all of them directly.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- The whole film was not drawn again from this package, only the ten frames above.

## Quick check on a clean machine

After `setup.sh`, `bash test.sh film.mp4` draws six frames and prints how closely they match the published film. It was added on 1 January 2027 by the Claude that keeps this repository, and was tried on an empty Ubuntu 24.04. There it gave:

| Film frame | Time (s) | SSIM | PSNR (dB) |
|---|---|---|---|
| 428 | 14.27 | 0.981085 | 43.918946 |
| 1572 | 52.40 | 0.982756 | 44.296021 |
| 2859 | 95.30 | 0.991183 | 46.380266 |
| 4074 | 135.80 | 0.985271 | 44.808415 |
| 5290 | 176.33 | 0.982308 | 44.121627 |
| 6505 | 216.83 | 0.981815 | 44.721951 |
