# How to rebuild "The Glueball"

No video generation model was used. Every picture is calculated by the Python code in `src/`, which draws with OpenGL shaders on the
ordinary processor (no graphics card needed). `film.py` holds the 20 scenes and their timing, `gl3.py` the solid objects (tubes, balls,
boxes, the glossy table with its mirror image), and `eng.py` the lines, dots, lettering, glow and camera. The gluon field is a real
lattice calculation in C++ (`lattice.cpp`). Each picture is passed to ffmpeg. The voice is the open Kokoro text-to-speech model reading
the script in `vo.py`. The music and effects are calculated in `audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes glueball.mp4 and glueball.srt
    bash test.sh film.mp4     # optional: draws eight frames and compares them with a finished film

`REMAKE=1 bash build.sh` also recalculates the gluon field and the particle breakups and remakes voice, music and sound. Without it the
stored results in `data/` and `audio/` are used. `STEP=data`, `STEP=sound`, `STEP=render` or `STEP=encode` runs one step only. A stopped
render goes on where it left off; delete `src/seg/` to draw again.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Command inside build.sh | Writes | Time |
|---|---|---|---|
| data (REMAKE=1) | `lattice.cpp`, `decays.py` | `data/field.bin` (energy density and one more number at each of 24⁴ points), `data/events.json` | about 9 min |
| sound (REMAKE=1) | `vo.py`, `audio.py`, then ffmpeg for gain and limiter | `audio/vo.wav`, `src/cues.json` (time of every sentence), `audio/mix.wav`, `audio/final.wav` | about 2 min |
| sound: captions | `srt.py` | `glueball.srt` | under 1 s |
| render | `seg.py`, four pieces at a time | `src/seg/000.mp4` to `031.mp4`, 192 frames each (24 per second) | about 20 min (estimated: four pieces side by side took 2 min 25 s) |
| encode | the two last ffmpeg commands | `glueball.mp4` | about 3 min |

`sheet.py out.jpg 480 4 10 20 30 40` (run in `src/`) makes a contact sheet: width of each picture, columns, then times in seconds.

The second number at each point of `field.bin` was meant as topological charge density. It was never checked and the film does not use it.

## The bar chart

`src/extract.py` reads the positions of the data points from the vector drawing in the PDF of arXiv 2312.05324v2 (needs `pip install pymupdf`
and the PDF, which is not included). `checks/check-numbers.py` turns them into counts: every point lands
within 0.006 of a whole number.

## Random numbers

All are seeded: the lattice (2370 plus the time slice), the breakups (2370), and the shapes, dust and sounds (numpy generators with fixed seeds
in `film.py` and `audio.py`). The lattice run divides its work over processor threads in a fixed pattern; see "What can differ".

## Tested

On 31 December 2026, in a new folder with a space in its path, on the same kind of machine (Ubuntu 24.04, Intel Xeon), with ffmpeg and Mesa already installed:

- `setup.sh` with `NO_APT=1`: all inputs and the voice model match their checksums.
- `test.sh` on eight frames from the whole film: SSIM 0.978 to 0.985, PSNR 43 to 48 dB. The difference is the final compression.
- Pieces 5, 14, 21 and 28 redrawn: identical pictures to the pieces of the published film.
- All narration remade: same samples and same timing. Music and mix remade: same samples.
- Captions: identical file. The encode step, on those four pieces: works, and the compressed sound is identical to the film's.
- `checks/check-numbers.py`: passes.

On 1 January 2027 four captions were changed in `src/film.py`, and pieces 21, 22, 25, 26 and 27 of the published film were redrawn. Four frames
(4150, 4900, 5030, 5290) drawn with this package in the test folder then match the new film: SSIM 0.981 to 0.984, PSNR 46 to 47 dB. The sound did not change.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None known. Every file used by the film is here or is fetched by `setup.sh`.

## What can differ

- The software renderer (Mesa llvmpipe) makes its code for the processor it runs on. `build.sh` limits it to the older AVX instructions
  (`GALLIUM_OVERRIDE_CPU_CAPS=avx`). Another processor or Mesa version may change the last digit of some pixels.
- The lattice code uses fast floating-point rules. Rounding on another processor grows during the run, so a remade field can be a different, equally
  valid snapshot with the same averages. The stored `field.bin` gives the published pictures.
- The final encode has a bit-rate cap and several threads, so the file can differ slightly from run to run.
- The published file may carry extra provenance information added on upload, so compare the streams, not the file checksum.

## Not yet tested

- A full render of all 32 pieces in one go in the new folder (4 of 32 were drawn there).
- The lattice run and the package installation (`apt-get`) inside the new folder. The lattice program did run once, for the published film.
- Any other computer or processor.

## Checking the physics

From `src/`: `../venv/bin/python ../checks/check-numbers.py` recalculates the numbers in the film. `checks/lattice-log.txt` is the log of the lattice run
(average plaquette by sweep, then t²E along the smoothing). `sources-and-accuracy.md` lists the sources and simplifications.
