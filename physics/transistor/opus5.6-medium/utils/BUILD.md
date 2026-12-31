# How to rebuild "The Transistor"

No video generation model was used. Every picture is drawn by code. `src/app/` holds the JavaScript that draws the film in a browser with
three.js: `film.js` has the shots and their timing, `set.js` the energy landscape, gates and electrons, `kit.js` small helpers and `main.js`
the camera effects. `render.mjs` opens the page in Chrome without a window, asks for picture 0, 1, 2 and so on, and saves each one.
The realistic sand, phone and chip are six still pictures made with Blender by `src/bl/plates.py`. The browser moves its camera slightly
through each one with the help of a depth map. The hills are the calculated electron energies of a silicon transistor (`src/device.py`), and
the electrons move on them by the laws of heat motion (`src/sim.py`). The voice is the open Kokoro text-to-speech model reading `src/script.py`.
The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes "The Transistor.mp4" and "The Transistor.srt"
    bash test.sh film.mp4     # optional: draws eight frames and compares them with a finished film

- `REMAKE=1 bash build.sh` also solves the transistor, moves the electrons, records the narration and mixes the sound again. Otherwise the stored results are used.
- `PLATES=1 bash build.sh` also renders the Blender stills again. Run `BLENDER=1 bash setup.sh` first; that needs Python 3.13.
- `STEP=plates`, `voice`, `physics`, `sound`, `captions`, `render` or `encode` runs one step only.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Stills (PLATES=1) | `bl/die.py`, `bl/plates.py`, `disp.py` | `pl/` | about 50 min in all; sand alone 22 min |
| Voice (REMAKE=1) | `tts.py` | `out/vo.wav`, `app/timeline.json` | 45 s |
| Physics (REMAKE=1) | `device.py`, `tab.py`, `and.py`, then `sim.py` for each shot and `sim.py merge` | `out/*.npz`, `app/d/` | 25 s |
| Sound (REMAKE=1) | `audio.py` | `out/mix.wav` | 40 s |
| Captions | `srt.py` | `out/tr.srt` | under 1 s |
| Pictures | `render.mjs`, four at a time | `r/000000.jpg` to `r/005585.jpg` (2.6 GB) | about 20 min (estimated from a sample) |
| Encode | the last ffmpeg command, with loudness set to -14.5 LUFS | `../The Transistor.mp4` | about 4 min |

## Timing files

`app/timeline.json` holds the start and end of every sentence and is written by `tts.py`. Two sentences were corrected after the first cut
("Smelt the silicon", "In this chip"). Every sentence keeps the start time of the first cut, stored in `out/tl_old.json`. In the new recording a few
other sentences ended a thousandth of a second earlier or later. The pictures of the unchanged shots were made with the old end times, so
`app/timeline-pictures.json` holds the old times plus the two corrected sentences, and the pictures and `sim.py` use that. It is data and is not remade.

## Random numbers

All are seeded, so nothing changes from run to run. Electrons: numpy generators with seeds 1 to 7, one per shot (`sim.py`). Sound: seed 4. Stills:
Python's generator with seeds 1 to 5 (grains and their placement) and 12 (chip pattern); depth maps are dithered with seed 1. In the browser a fixed
hash function gives sizes, grain and scatter.

## Tested

In a new folder whose path contains a space, after `NO_APT=1 bash setup.sh`, on the same type of machine that made the film.

Eight frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 60 | 2.50 s | 0.984 | 46.6 dB |
| 288 | 12.00 s | 0.988 | 42.7 dB |
| 420 | 17.50 s | 0.983 | 43.9 dB |
| 1000 | 41.67 s | 0.965 | 38.9 dB |
| 2300 | 95.83 s | 0.978 | 43.2 dB |
| 3288 | 137.00 s | 0.981 | 43.6 dB |
| 4600 | 191.67 s | 0.983 | 42.8 dB |
| 5480 | 228.33 s | 0.977 | 41.4 dB |

- 466 frames spread evenly over the film (one in twelve) were compared with the original pictures from before compression. All 466 files are byte for byte the same.
- `REMAKE=1`: the narration (all lines), line times, solved transistor, electron paths, sound mix, compressed sound and captions are all byte for byte the original.
- Stills: the chip close up, the whole chip and the glowing title were rendered again. Every pixel is the same (the files differ only in the date Blender writes into them). The chip pattern and all depth maps made from these stills are identical too.
- `STEP=encode`, given the original pictures: the sound stream is identical. The picture stream is not the same byte for byte (see below); over the 8 seconds from 2:05 the two films differ by 47 dB, which nobody can see.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. Every file used by the final cut is here or fetched by `setup.sh`.

## What can differ

- x264 with a bit-rate cap and several threads gives a slightly different file each run. The command is the one used for the film, with the thread count (6, its automatic value on 4 cores) written out.
- On another processor the 3D drawing, voice model, solver or Blender may round the last digit differently. The electrons' paths could then drift apart in detail, but only with `REMAKE=1`.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The film was drawn with a lightly modified copy of the same browser version. The stock browser fetched here gave identical pictures with the three extra switches in `render.mjs`.

## Not yet tested

- The three slow stills (sand, phone in sand, closing phone) were not rendered again. The originals are included.
- All 5,586 pictures in one go, and the apt-get part of `setup.sh` on an empty system.
