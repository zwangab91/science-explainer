# Rebuilding "Voting Paradoxes"

Ubuntu 24.04, x86-64, about 15 GB of memory. Run `bash setup.sh`, then `bash build.sh`. The film appears as `work/Voting Paradoxes.mp4`.

| Step | Command (all inside build.sh) | Time on 4 cores | Writes |
|---|---|---|---|
| Compile the ray tracer and the denoiser link | g++ | 20 s | work/*.so |
| Count every vote shown | src/check_votes.py | 1 s | work/results.txt |
| Sculpt all models | src/meshes.py | a few seconds | work/mesh |
| Voice, only with REMAKE=1 | src/narr.py | 1 min | audio/lines |
| Music, sounds and mix, only with REMAKE=1 | src/audio.py | 30 s | audio/mix.wav |
| Draw all frames, in pieces of 100; finished pieces are kept | src/chunks.sh | about 2 h | work/seg |
| Join, calm the flicker, add grain and sound | src/finish.sh | about 7 min | the film |

- `src/script.py` is the narration, `src/film.py` every scene and caption by time, `src/engine.py` and `src/rt.cpp` the renderer, `src/render.py` the finishing of each frame. `python3 src/render.py still 47 120` draws single moments into work/st.
- Without REMAKE the recorded voice (audio/lines-flac) and the published sound (audio/final-mix.m4a) are used. audio/mix.flac is the uncompressed mix.
- Settings: pictures are drawn at 1440 x 810 with 4 rays per pixel, cleaned, enlarged to 1920 x 1080; lettering is drawn at full size. 24 frames a second.

## Random numbers
All seeds are fixed: each frame's rays use the frame number, crowds and models use fixed seeds in film.py and meshes.py, sound uses seed 5.

## What can differ
- The C++ is compiled with -march=native -ffast-math, so another processor rounds differently and single pixels change slightly. The film was made on an Intel Xeon (Sapphire Rapids, 2.1 GHz).
- The published film passed through one more compression than frames drawn by test.sh, plus a flicker filter and grain, so they match closely but not exactly.
- x264 output can depend on its version and thread count.


## Tested
This archive was unpacked into a new folder whose path contains a space, and run there.
- Vote counts (work/results.txt): identical.
- All narration lines unpacked from FLAC: identical samples. Lines b5 and g2 recorded again: identical.
- Music, sounds and mix made again with src/audio.py: identical samples.
- Six frames drawn there and compared with the published film:

| Frame | Time | PSNR |
|---|---|---|
| 480 | 20.00 s | 37.6 dB |
| 1100 | 45.83 s | 38.7 dB |
| 1640 | 68.33 s | 37.3 dB |
| 2900 | 120.83 s | 36.9 dB |
| 4120 | 171.67 s | 37.6 dB |
| 4900 | 204.17 s | 34.5 dB |

- The join and encode step (src/finish.sh) made the published film from the original pieces.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None known.

## Not yet tested
- setup.sh on an empty machine. Its addresses and checksums were checked against the files used here.
- A full render of all 5,800 frames from the unpacked archive.
