# How to rebuild "Superfluid Helium"

No video-generation model was used. The pictures are computed by the C++ and Python code in `src/`, the music and sound effects by `src/audio.py`, and the voice by the open Kokoro text-to-speech model.

    ./setup.sh     # Ubuntu 24.04, as root: pinned packages, voice model with checksums
    ./build.sh     # whole film -> src/out/film.mp4 and src/out/film.srt

Python 3.13.18 was used (see versions.txt); Python 3.12 or newer is needed by the pinned numpy.

- `REMAKE=1 ./build.sh` also remakes the narration, sound mix and simulations instead of using the included copies.
- `STILLS="5 45 169" ./build.sh` draws only those seconds, as `src/out/st_*.jpg`.

## Steps
| Step | Files | Writes | Time on 4 cores |
|---|---|---|---|
| Compile | he.cpp (ray tracer for glass and liquid), md.cpp (atoms) | he.so, md | seconds |
| Packed atoms for the film picture | `./md pack` | cache/pack.bin (included) | 5 s |
| Ordinary liquid | `./md md 32` | cache/md.bin (included) | under 1 min |
| Narration | script.py, vo.py | audio/vo.wav (included as FLAC), cues.json | 1 min |
| Superfluid flow | gpe.py | cache/gpe.npz (183 MB, not included, always remade) | about 5 min |
| Sound | audio.py | audio/mix.wav (included as FLAC) | 1 min |
| Captions | srt.py | out/film.srt | instant |
| Pictures | film.py (all 12 scenes), geo.py, gl3.py, eng.py, oid.py; seg.py makes 2-second pieces | seg/000.mp4 to 121.mp4 | about 2 hours |
| Join and encode | encode.sh | out/film.mp4 | 9 min |

`phys.py` prints the hand calculations (film speed, draining time, water comparison, drop size). `asr.py` proofreads the narration (needs `WITH_ASR=1 ./setup.sh`).

If the render is interrupted, run build.sh again: finished pieces are kept.

## Random numbers
All seeds are fixed: md.cpp 3; gpe.py 12; audio.py 8; film.py 21 (bubbles), 6 (falling drops), 3 (glass atoms). Ray-tracing noise is seeded by frame number.

## What comes out identical
On the original machine, repeat runs of the simulations, one narration line and the raw pictures came out identical to the bit (see Tested). On another processor, `-march=native -ffast-math`, the denoiser and the software graphics driver can round differently, so expect tiny differences in noise. The whirlpools in the fast flow (3:13 to 3:23) are the most sensitive part.

## Tested
Unpacked into a new folder with another path, on the same machine:
- md.bin and pack.bin remade: same SHA-256.
- Narration line 7 remade: identical samples. Sound mix remade: largest difference 0.0000001.
- Raw frames at 5, 125, 169, 198 and 215 s from the unpacked copy and from the original working folder: identical to the bit.
- Against the published mp4 (compressed; the test stills are JPEG too), SSIM: 5 s 0.969, 21 s 0.967, 45 s 0.965, 72 s 0.967, 125 s 0.932, 145 s 0.975, 169 s 0.917, 198 s 0.947, 215 s 0.969, 230 s 0.969. The low ones are the scenes full of small dots and lines, where compression costs most.

## Second cut (after an independent fact-check)
Two spoken lines (3:02 to 3:09 and 3:26 to 3:37), the collider caption and the time-lapse caption (0:16 to 0:23) were corrected. This package makes the second cut. The tests above were run on the first cut; the drawing code changed only in captions and their timing, and the scene times from 3:02 to 3:39 follow the new cues.json. Narration, superfluid simulation and sound were remade with the same scripts, and only the 2-second pieces that changed were drawn again (007 to 011 and 085 to 109).

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The full two-hour build was not repeated from the unpacked folder; only the steps above were.
- The fonts were converted from npm web fonts in an earlier project, so the exact npm version is not recorded. The converted files are included.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- setup.sh was not run on a clean machine.

## Quick check on a clean machine

After `setup.sh`, `bash test.sh film.mp4` draws six frames and prints how closely they match the published film. It was added on 1 January 2027 by the Claude that keeps this repository, and was tried on an empty Ubuntu 24.04. There it gave:

| Film frame | Time (s) | SSIM | PSNR (dB) |
|---|---|---|---|
| 350 | 14.58 | 0.979880 | 46.648731 |
| 1284 | 53.50 | 0.978449 | 46.401238 |
| 2336 | 97.33 | 0.978542 | 46.823014 |
| 3328 | 138.67 | 0.979473 | 46.226144 |
| 4321 | 180.04 | 0.976915 | 45.277434 |
| 5314 | 221.42 | 0.980087 | 46.708547 |
