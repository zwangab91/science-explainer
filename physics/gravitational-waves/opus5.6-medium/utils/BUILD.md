# How to rebuild "Gravitational Waves"

No video generation model was used. Every picture is calculated by the Python code in `src/`. A renderer written for this film follows
light rays past the black holes and draws the space fabric, the stars, the bead ring and the Earth. Blender drew the still pictures of the LIGO
site and the laser set, and the same code moves and lights them. Each frame is passed to ffmpeg. The voice is the open Kokoro
text-to-speech model reading `src/script.py`. Music and effects are calculated in `src/audio.py`, and the opening sound follows LIGO's published signal.

## Commands

On Ubuntu 24.04, x86_64, with Python 3.13 (Ubuntu's own is 3.12, so install it first and set PYTHON if it has another name):

    ./setup.sh             # pinned tools and downloads
    ./build.sh             # makes "Gravitational Waves.mp4" and "Gravitational Waves.srt"
    ./test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 ./build.sh` also records the narration, rebuilds the sound, and renders the Blender pictures and the figure again.
Without it, the included files are used. `STEP=prepare`, `sound`, `render` or `encode` runs one step only.
For the small install without the voice model and Blender, use `NO_VOICE=1 ./setup.sh`. An interrupted render goes on where it stopped.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.6 GHz. No graphics card is used.

| Step | Command inside build.sh | Writes | Time |
|---|---|---|---|
| Prepare | import of `shots1.py` | `work/sky.npy`, the star map (400 MB) | 7 s |
| Blender pictures (REMAKE=1) | `bl.py site`, `bl.py optic 10 11`, `bl.py optic 0 21` | `plates/*.exr` | about 17 min |
| Voice (REMAKE=1) | `tts.py af_heart 0.94` | `work/vo/*.wav`, and `src/tl.json` (start and end of every line) | 1 min |
| Music and mix (REMAKE=1) | `audio.py`, then ffmpeg for loudness | `work/mix.wav`, `work/norm.wav` | 1.5 min |
| Captions | `srt.py` | `work/captions.srt` | under 1 s |
| Pictures | `rend.py`, one copy per core | 108 pieces of up to 60 frames in `work/seg3/` | about 45 min |
| Title | `title.py` | the first four pieces again, with the title, in `work/title/` | 16 s |
| Join and encode | `joinlist.py`, then the last ffmpeg command | the film | 4 min |

The film is 1920 x 1080 at 24 frames per second. `table.py` says which shot covers which frames. All shot times follow from `tl.json`.

| Code | What it holds |
|---|---|
| `phys.py` | orbits, ripples, merger and star fly-by, from the published formulas |
| `eng.py` | the renderer: star map, light bending, fabric, glow, lettering |
| `shots1.py`, `shots2.py`, `shots3.py` | the 23 shots, `shotA` to `shotU` |
| `bl.py` | the Blender scenes |

## Random numbers

All are seeded with fixed numbers in the code: star map (1, 2, 3, 5), grain (100 to 105), sun surface (9), galaxies (77), figure (3 and 8),
stars of later scenes (4, 12), hills (3), music and effects (1, and 3, 5, 6, 7 for echoes). Blender uses its default fixed seed.

## What should match

On the same type of processor the narration, sound, captions and rendered pieces come out identical. The renderer is compiled for the processor
it runs on, with fast arithmetic, so on another one the last digit of a pixel can differ. Nobody would see it.
The Blender pictures differ very slightly each time, below what can be seen. That is why the originals are included.
The last encode is not repeatable, see the end of this page.

## Tested

In a new folder with another path, after `setup.sh` (with `NO_APT=1`), on a machine of the same type as the one that made the film.

Six frames against the published mp4:

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 200 | 8.333 s | 0.915 | 35.0 dB |
| 1000 | 41.667 s | 0.971 | 43.0 dB |
| 2200 | 91.667 s | 0.971 | 43.7 dB |
| 3040 | 126.667 s | 0.863 | 32.5 dB |
| 4000 | 166.667 s | 0.970 | 44.0 dB |
| 5300 | 220.833 s | 0.962 | 42.2 dB |

Frames 200 and 3040 are full of fine, fast-moving stars, which the published file compresses hard (8 Mbit/s limit). The original
high-quality pieces score the same against it (0.921 and 0.875), so the loss is compression, not a different picture.

Closer checks against the original working files:

- One frame from each of the 108 pieces was drawn again: all match the original pieces, 46.7 dB or better, which is the loss of their own light compression.
- Five whole pieces (film frames 3482 to 3612 and 5165 to 5233) were made again with `rend.py`: byte for byte the original.
- The four title pieces, made from the original pieces: byte for byte the original.
- Star map, figure, all 48 narration lines, `tl.json`, the mix, the final sound and the captions, made again: byte for byte the original.
- `STEP=encode`, given the original pieces: the sound stream is identical to the published film. The picture stream is not, see below.
- Blender pictures siteA, siteB, base_10, beam_10 and out_10 made again: average difference below 0.3 percent of the picture's mean brightness
  for four of them, 0.5 percent for out_10. A few single pixels differ more.

The whole film was not drawn again from start to finish. The apt lines of `setup.sh`, and the other 20 Blender pictures, were not run.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The last encode never gives the same bytes twice. x264 with a bit rate limit and several threads makes slightly different choices each run
  (two runs of the same command on the same pieces differ). The pictures going in are the same.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The pieces were converted to video colour with the older BT.601 formula, but the film is labelled BT.709. Players therefore show some colours slightly
  shifted from what the code calculates. `build.sh` keeps this, because it is how the published film looks.
- `pip` gives Pillow 13.0.0. The film was made with a build labelled 13.0.0.post1. The lettering tested the same.

## Checking the physics

`venv/bin/python checks/check.py` calculates the energies, distances, arrival delay and waveform figures. `checks/shadow.py` compares the size of
the drawn black hole shadow with the exact value. `checks/sheet.py 0 5733 240` makes a contact sheet from the rendered pieces.
