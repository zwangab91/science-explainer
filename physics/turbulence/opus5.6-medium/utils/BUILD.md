# How to rebuild "Turbulence"

No video-generation model was used. Every flow is computed by `lbm.cpp`, the pictures are drawn by `vr.cpp` and `film.py`, the music by `audio.py`, and the voice is the open Kokoro text-to-speech model.

    bash setup.sh     # Ubuntu 24.04, as root: pinned packages, voice model with checksums (NO_APT=1, NO_VOICE=1 to skip parts)
    bash build.sh     # whole film -> out/film.mp4 and out/film.srt

- `REMAKE=1 bash build.sh` also remakes the narration and the sound mix instead of using the included copies.
- `STILLS="6 50 80" bash build.sh` draws only those seconds, as `out/st_*.png` (the flows are needed first).
- Interrupted? Run it again: finished flows and finished two-second pieces are kept.

## Steps
| Step | Files | Writes | Time on 4 cores |
|---|---|---|---|
| Compile | gen.py, lbm.cpp (flow solver), vr.cpp (picture maker) | kern.inc, lbm, vr.so | 1 min |
| Narration | script.py, vo.py | audio/vo.wav (included as FLAC), cues.json (included) | 2 min |
| Music and mix | audio.py | audio/mix.wav (included as FLAC) | 1 min |
| Captions | srt.py | out/film.srt | instant |
| Flows | sims.sh | sim/ (about 7 GB plus a 0.5 GB restart file, not included, always remade) | about 4 hours |
| Pictures | film.py (all 11 scenes), eng.py; seg.py makes two-second pieces, render.sh runs one process per core | seg/000.mp4 to 130.mp4 | about 3 hours |
| Join and encode | encode.sh | out/film.mp4 | 6 min |

`bash test.sh film.mp4` draws seven frames and compares them with a film file. `check.py film.mp4` looks for frozen stretches. `asr.py audio/vo.wav` proofreads the narration (needs `WITH_ASR=1 bash setup.sh`). `lbm tgv 64 1600` style runs repeat the solver check in sources-and-accuracy.md. `mont.py` puts stills side by side.

About 8 GB of memory and 9 GB of free disk are needed.

## Random numbers
All seeds are fixed in the code: rings 5, pipes 3, turbulence box 11, music 14, film grain and light sampling by frame number.

## What can differ
- The flows are chaotic. Another processor, or another number of threads per flow (fixed in sims.sh), rounds the last digit differently, and in the pours, the fast pipe, the rings and the stirring that grows into clouds of the same kind but with different swirls. This is the very point the film makes with its second pour. `bash check-flows.sh` says which flows came out identical to the ones in the film (flow-checksums.txt).
- `-march=native -ffast-math` can also change film grain and light sampling by one level in 255.
- x264 with a bit-rate cap and several threads gives a slightly different file each run.
- The sound in the published film is copied from audio/final-mix.m4a, so it is identical unless you remake it.

## Corrected cut, 1 January 2027
After an independent fact-check: the voice and captions about the prize (3:40), the label "Biggest turbulence simulation so far (2026)" (2:14), and "years" instead of "weeks" (4:06). Also a lit first frame and a "Slowed down 12 times" label (0:11). vo.py starts the sentences after each corrected line at fixed times (HOLD), so all other pictures are unchanged. A second check the same day changed only the prize caption (3:40), which now says that none of the proofs has passed peer review instead of counting them. This package makes the final cut directly.

## Tested
The package was unpacked into a new folder with a space in its path, on the same machine:
- The solver and the picture maker compiled to exactly the same files.
- The slow pipe and the fast, turbulent pipe were computed again: identical to the bit (flow-checksums.txt).
- One narration line (Osborne Reynolds) was made again: it matches the recording to within 0.00003, the rounding of the sound file.
- Frames at 6, 78, 98, 136, 156 and 249 s, drawn from the unpacked copy using the original flow files for the glass, the rings and the turbulence box, against the published mp4 (compressed), SSIM: 0.966, 0.968, 0.947, 0.973, 0.971, 0.965. The lowest is the scene full of fine threads and grain, where compression costs most.
- Joining and encoding was run with encode.sh as shipped.

- On an empty Ubuntu 24.04 system, 1 January 2027: setup.sh ran to the end with all its downloads, the programs compiled, the slow pipe flow came out identical to the bit, and the frames at 36, 38 and 40 s drawn from it gave SSIM 0.975, 0.976 and 0.976 against the published film.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing. The fonts were converted from npm web fonts in an earlier project, so the exact npm version is not recorded. The converted files are included.

## Not yet tested
- Computing the other five flows (rings, both pours, stirring, turbulence box) a second time. They took too long to repeat.
- The whole build from start to finish in one go.
