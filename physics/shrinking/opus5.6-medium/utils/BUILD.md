# How to rebuild "What If I Kept Shrinking?"

No video generation model was used. Every picture is drawn by the Python code in `src/`. `film.py` holds the zoom itself: `KW` is a list of
times and picture widths in metres, from 34 centimetres down to 4 × 10⁻¹⁹ metres, and everything on screen is placed from that width. `scenes.py` holds
the title, the ladder, the labels and the scenes below the quark. `gl3.py` and `eng.py` draw spheres, surfaces, glow and lettering with OpenGL, on the
processor (no graphics card is needed). The hand and skin were drawn in Blender as 14 still pictures, each 1.7 times closer than the last, and the film zooms through them.
The voice is the open Kokoro text-to-speech model reading the text in `src/vo.py`. The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64. Unpack `source.tar.gz`, and then `plates-close-up.tar` in the same place (six more skin pictures, 72 MB; without them Blender is installed and
makes them again, about 7 minutes).

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes shrinking.mp4 and shrinking.srt
    bash test.sh film.mp4     # optional: draws eight frames and compares them with a finished film

To remake the narration, the sound and all skin pictures as well: `BLENDER=1 bash setup.sh`, then `REMAKE=1 bash build.sh` in a freshly unpacked folder.
`STEP=sound`, `STEP=prepare`, `STEP=render` or `STEP=encode` runs one step only.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Voice (REMAKE=1) | `vo.py` | `audio/vo.wav`, `cues.json` (start and end of every sentence) | 50 s |
| Music and mix (REMAKE=1) | `audio.py` | `audio/mix.wav` | 20 s |
| Captions | `srt.py` | `film.srt` | under 1 s |
| DNA, cells, dead skin flakes | `geo.py` | `cache/dna.npz`, `cache/cell.npz` | 8 s |
| Unpack the skin pictures | `pack_plates.py unpack` | `cache/plate00.npy` to `plate13.npy` | 10 s |
| Hand and fingerprint (REMAKE=1) | `hand_mesh.py`, `skin_tex.py` | `cache/hand.npz`, `cache/ridge.npz` | 80 s |
| Skin pictures (REMAKE=1) | `plates.py s 16 0 ... 7`, `plates.py r 12 8 ... 13` | `plates/p00A.exr` and so on: A is the warm light, B the cool light | about 20 min |
| Film | `seg.py`, four at a time, and `seg13.py` | `seg/000.mp4` to `063.mp4`, 4 seconds each | roughly 20 min |
| Join and encode | the last ffmpeg command | `../shrinking.mp4` | 3 to 5 min |

`cache/defl.npy` (how far a black hole bends each ray of light) is calculated when first needed. `python physics.py` prints every number the narration states.

## Two oddities, kept so that the result is the published film

- Pieces 8, 9 and 14 (seconds 32 to 40 and 56 to 60) follow an earlier version of one zoom key: 5.6e-4 at 45.0 s instead of 9.2e-4. The key was changed after they were drawn, and only the pieces between them were
  redrawn. `curve()` in `film.py` picks the right version. The earlier value was not written down. It was recovered by fitting the original pieces, and with it pieces 9 and 14 come out byte for byte the same.
- Piece 13 (seconds 52 to 56) was drawn as four 1-second pieces.

## Random numbers

All are seeded, so nothing changes from run to run: `geo.py` 11 (and 2, 3, 4 for grouping atoms and turning the DNA spools), `skin_tex.py` 3, `plates.py` 5, `film.py` 0 to 59, 7 and 1,
`audio.py` 8. Film grain and dither are calculated from the frame number. Blender uses its default seed, 0. The voice gave the same result each time.

## Tested

In a new, empty folder with another path (with a space in it), after `setup.sh` (with `NO_APT=1`), on the same kind of processor that made the film.

Eight frames against the published mp4 (which is compressed, and has film grain, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 250 | 10.417 s | 0.974 | 44.5 dB |
| 900 | 37.500 s | 0.976 | 45.1 dB |
| 1370 | 57.083 s | 0.973 | 44.0 dB |
| 2350 | 97.917 s | 0.976 | 42.5 dB |
| 3024 | 126.000 s | 0.981 | 46.8 dB |
| 3800 | 158.333 s | 0.980 | 46.8 dB |
| 5260 | 219.167 s | 0.978 | 44.6 dB |
| 6000 | 250.000 s | 0.979 | 46.5 dB |

- One frame from each of the 64 pieces, against the original piece files (also compressed): no visible difference in any. PSNR is 31 to 55 dB, lowest in the finely detailed DNA scenes.
- Pieces 9, 14, 40 and the third part of piece 13, drawn in full: byte for byte the original files.
- `vo.py`: the whole narration and `cues.json` are byte for byte the original. `audio.py`: every sample of the mix is the original. The captions are the published file.
- `geo.py`, `hand_mesh.py` and `skin_tex.py`: all numbers identical.
- Blender: skin pictures 1 and 10 were made again. They are not bit-identical: the average difference is 0.05% of the average brightness, the largest 0.02 on a scale where white is about 1.
- `STEP=encode`, given the original pieces: the sound stream is identical to the published film. The picture stream differs in its bytes, as explained below, at 50.4 dB on average over 20 seconds.
- Compressing the original mix again with the REMAKE command gives the published sound stream exactly, on this machine.

## What can differ

- x264 with a bit-rate cap and several threads writes a slightly different file each run, so the finished file's checksum will not match. The command is the one used.
- Another processor or another version of Mesa may round the last digit differently in drawing, voice or Blender. Nobody would see it. Mesa comes from Ubuntu and is not pinned; `versions.txt` names the version used.
- Remade skin pictures differ very slightly (see above). The stored ones are the originals, without loss.
- `final-mix.flac` holds the mix at 24 bits, and the original was 32-bit. Compressing it instead of `mix.wav` gives a slightly different sound file. The published sound itself is in `film-sound.m4a`.
- The film was made with Python 3.13.18. `setup.sh` fetches 3.13.14, which was used for all tests above.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None: every input and every step of the final cut is here.

## Not yet tested

- `setup.sh` with its system packages on an empty Ubuntu machine.
- A full rebuild from start to finish in one go. Each step was run, but only some of the 64 pieces were drawn in full.
- Remaking the other 12 skin pictures.
