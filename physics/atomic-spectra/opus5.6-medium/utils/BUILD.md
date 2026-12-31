# How to rebuild "Atomic Spectra"

No video generation model was used. Every picture is calculated by the Python code in `src/`. A few still scenes (glass prism, gas
burner, gas tubes, marbles) are drawn once in Blender with separate light layers. `film.py` and `scenes.py` then draw each of the 8,474 frames with OpenGL
on the processor (no graphics card needed): they light the stills, add beams, flames, spectra, stars and lettering, and pass each frame to ffmpeg.
The Sun's and Vega's spectra are calculated line by line in `synth.py`. The voice is the open Kokoro text-to-speech model reading the
text in `vo.py`. The music and effects are calculated in `audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each input checked by SHA-256
    bash build.sh             # makes atomic-spectra.mp4 and atomic-spectra.srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film

By default the included narration, spectra and stills are used. `REMAKE=1 bash build.sh` makes them all again; `REMAKE="voice"` (or `stars`,
`spectra`, `stills`) only some. `STEP=prepare`, `sound`, `render` or `encode` runs one step. More switches are listed at the top of `build.sh` and `setup.sh`.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Stars (REMAKE) | `stars.py` | `stars.json`: 28,109 real stars | 1 s |
| Spectra (REMAKE) | `synth.py`, `spectra.py` | `cache/sun.npz`, `cache/vega.npz`, `cache/iron.npz` | 30 s with stars |
| Stills (REMAKE) | `plates.py` scene, light, width, samples | `plates/*.exr` | 20 min |
| Voice (REMAKE) | `vo.py`, `comte.py`, `patch_vo.py` | `audio/vo.wav`, `cues.json` (start and end of every sentence) | 2 min with the music |
| Music and mix | `audio.py` | `audio/mix.wav` | about 1 min |
| Captions | `srt.py` | `../atomic-spectra.srt` | under 1 s |
| Pictures | `seg.py`, 36 pieces of 8 seconds, four at a time | `seg/000.mp4` to `seg/035.mp4` | 16 min |
| Join and encode | ffmpeg: measure loudness, then join, set the level and encode | `../atomic-spectra.mp4` | 4 min |

`comte.py` exists because the voice first mispronounced the name Comte. It records those two sentences again and `patch_vo.py` lays them over
the first recording. `cues.json` gives every scene its timing, so a changed sentence moves the pictures with it.

`checks/jumps.py` looks for sudden single-frame changes and `checks/contact-sheet.py` makes an overview picture. Run both from `src/`.

## Random numbers

All seeds are fixed. `film.py`: dust in the beam (3), salt grains (4). `scenes.py`: light particles in the gas (12). `plates.py`: salt heap (1), which marble is which (5).
`audio.py`: 8. The film grain and star twinkle depend only on the frame number and time. Blender uses its default seed.

## Tested

In a new, empty folder whose path contains a space, after `NO_APT=1 bash setup.sh`, on the type of machine that made the film.

Six frames from `test.sh` against the published film (which is compressed, so 1.0 is not expected):

| Frame | Time | SSIM | PSNR |
|---|---|---|---|
| 90 | 3.000 s | 0.981 | 46.5 dB |
| 1080 | 36.000 s | 0.979 | 46.5 dB |
| 1950 | 65.000 s | 0.979 | 46.7 dB |
| 2470 | 82.333 s | 0.980 | 46.3 dB |
| 5400 | 180.000 s | 0.980 | 46.1 dB |
| 7290 | 243.000 s | 0.979 | 44.9 dB |

The whole film was then built there:

- Stars and the Vega and iron spectra: identical. The Sun's spectrum differed by at most 0.00002 (of 1), which changed no pixel in the pieces compared.
- The whole narration recorded again: byte for byte the original, as are `cues.json` and the captions. The mix: identical, sample for sample.
- The sound stream of the finished mp4: identical to the published film (same MD5).
- Pictures: 35 of the 36 pieces are byte for byte the originals. Piece 5 (40 to 48 s) differs very slightly, see the end of this page.
- Finished film against the published one: average SSIM 0.996, lowest single frame 0.985.
- All ten Blender stills were made again. They match the originals to within 0.1 to 0.7 percent on average, but not bit for bit: Blender with several threads does not repeat itself exactly. The included stills are the originals.

## What can differ

- x264 with a bit-rate limit and several threads writes a slightly different file each time, so the finished mp4 never has the same checksum. The pieces in `src/seg/` do not have this problem.
- `synth.py` adds lines in parallel with fast arithmetic, so the last digits can change.
- On another processor, or with another Mesa version (25.2.8 was used), the drawing, voice and Blender can round differently. Nobody would see it.
- The published file may carry extra provenance information added on upload. Compare pictures and sound, not file checksums.
- `audio/final-mix.flac` is a 24-bit copy of a 32-bit float mix. The build calculates the mix again unless `MIX=recorded` is set. That switch was tested and works, but its sound stream is not bit for bit the published one.

## Known gaps

What is really missing:

- Piece 5 (40 to 48 s) of the published film was drawn before the prism stills were made again in a higher resolution, and was not redrawn. Its first
  0.7 seconds fade out of the older, slightly softer prism picture, which was not kept. The build uses the newer stills there. Compared frame by frame, the
  lowest SSIM is 0.989, and nobody would notice. The older stills were most likely `plates.py prism amb 960 24` and `plates.py prism lit 960 24`:
  of the settings tried, these fit the published frames best.
Nothing else is missing.

## Not yet tested

- The apt step of `setup.sh` (only a dry run: all package names exist), and the whole build on a second machine.
