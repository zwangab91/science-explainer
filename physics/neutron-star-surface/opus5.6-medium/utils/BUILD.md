# How to rebuild "Standing on a Neutron Star"

No video generation model was used. Every picture is calculated by the code in `src/`. For each point of each frame, `ns.cpp` follows
a ray of light through the curved space around the star (the exact non-spinning solution of Einstein's equations) and looks up the
sky or the ground where it ends. `film.py` holds the scenes and their timing and draws the labels and diagrams, and `post.c` adds glow, tone and
grain. The voice is the open Kokoro text-to-speech model reading `src/script.py`. The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes standing-on-a-neutron-star.mp4 and .srt
    bash test.sh film.mp4     # optional, after the prepare step: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also records the narration again and rebuilds the sound. Without it, the published film's own sound in `audio/` is used.
`STEP=prepare`, `STEP=sound`, `STEP=render` or `STEP=encode` runs one step only. `SEGS="0 57" STEP=render bash build.sh` draws only those 2-second pieces.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes | Time |
|---|---|---|---|
| Prepare | `g++` and `gcc` | `src/libns.so`, `src/libpost.so` | the whole step takes 45 s |
| | `prep.py`: removes stars and two planets from the sky photo, makes the star list and the colours of hot bodies | `work/assets/mw.npy`, `stars.npy`, `bb.npy` | |
| | `prep2.py`: smooths the darkest sky for the "squeeze the star" and black hole shots | `work/assets/mw2.npy` | |
| | unpacks the narration, whose length sets the timing of the pictures | `work/vo/` | |
| Voice, music, mix (REMAKE=1) | `tts.py`, `audio.py` | `work/vo/`, `work/mix.wav` | 1.6 min |
| Captions | `srt.py` | `standing-on-a-neutron-star.srt` | under 1 s |
| Pictures | `seg.py`, four pieces at a time | `work/seg/0000.mp4` to `0116.mp4`, 48 frames each | about 50 min |
| Join and encode | the last ffmpeg command | `standing-on-a-neutron-star.mp4` | 2 to 5 min |

The film was first finished in one cut, and later some scenes were corrected and drawn again. The code here is the final state and gives the final cut directly.

## Random numbers

All are fixed, so nothing changes from run to run. The film grain is seeded with the frame number. The ground, the star's surface and the city use
a fixed hash of the position. The sound uses numpy's generator with seed 5. The voice gave the same result each time.

## Tested

In a new, empty folder with another path (with a space in it), after `NO_APT=1 bash setup.sh`, on the type of machine that made the film.

Six frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 72 | 3.000 s | 0.987 | 46.4 dB |
| 700 | 29.167 s | 0.992 | 50.2 dB |
| 1400 | 58.333 s | 0.987 | 46.9 dB |
| 2950 | 122.917 s | 0.986 | 46.9 dB |
| 4680 | 195.000 s | 0.984 | 44.8 dB |
| 5300 | 220.833 s | 0.986 | 46.3 dB |

Closer checks against the original working files:

- 14 of the 117 pieces, spread over the whole film (0, 14, 20, 28, 31, 44, 50, 57, 68, 72, 78, 95, 104, 116), were drawn again. All 14 files are byte for byte the originals.
- The four prepared files and both compiled libraries are byte for byte the originals.
- `REMAKE=1`: all 33 narration lines, the mix and the captions are byte for byte the originals. Encoding the mix gives the same sound stream as the published film.
- `STEP=encode`, given the original pieces: the sound stream is identical to the published film. The picture is not bit-identical (SSIM 0.99999 over the whole film), for the reason under "What can differ".

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing.

## What can differ

- The final encode uses x264 with a bit-rate cap and several threads, which gives a slightly different file each run.
- The C and C++ code is compiled for the processor it runs on (`-march=native`). Another processor may round differently in the last digit, which nobody would see. The voice model may do the same.
- Plain Ubuntu's ffmpeg may encode the sound to slightly different bytes than the one used here. That is why the published sound is included.
- The film was made with Python 3.13 and a patched Pillow 13.0.0; the packages are pinned (with the ordinary Pillow 13.0.0), but Python itself is whatever `python3` is on your machine.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.

## Not yet tested

- The apt lines of `setup.sh`. (Python 3.12, which plain Ubuntu 24.04 has, was tried on one frame, 4680, with the same figures as in the table.)
- Drawing all 117 pieces in one go from this package.
- `STEP=encode` with `REMAKE=1` as one command. Its sound part was run separately, with the result above.

## Checking the physics

    venv/bin/python src/physics.py         # gravity, fall time, bending and clock rates, by two independent methods
    venv/bin/python checks/verify.py       # 19 checks of the renderer against those calculations (after the prepare step)
    venv/bin/python checks/collapse.py     # the smallest star that can hold itself up, and the view while falling with the ground
    venv/bin/python checks/prev.py         # the whole film as a small preview.mp4, in about 1.5 minutes
