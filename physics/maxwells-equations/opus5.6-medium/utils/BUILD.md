# How to rebuild "Maxwell's Equations"

A film of 4 min 13 s, 1920 x 1080, 24 frames a second. Everything runs on an ordinary processor; no graphics card, no paid service.
Times are for 4 cores (Intel Xeon at 2.3 GHz, 16 GB).

    ./setup.sh        # once, on a clean Ubuntu 24.04 with Python 3.13
    ./build.sh        # everything, writes "Maxwell's Equations.mp4" in this folder

The steps, each of which can be run alone with `./build.sh <step>`:

| Step | What it does | Writes | Time |
|---|---|---|---|
| `plates` | Blender (Cycles) pictures of the laboratory, the swinging magnet (33 positions), Hertz's room, the printed page and the person under the stars. Each light is saved separately so that sparks and candle can flicker later. Skipped when the pictures in `src/a` are present; `REMAKE=1` remakes them | `src/a/*.npy`, `*.json` | about 30 min |
| `voice` | Reads `script.py` aloud with the Kokoro voice, line by line, and notes when each sentence starts. All shot timing follows from this file. Uses the recorded clips in `src/cache`; `REMAKE=1` speaks them again | `src/audio/vo.wav`, `src/cues.json`, `src/out/film.srt` | 1 to 2 min |
| `check` | Tests the field of the shaken charge against Maxwell's equations, and the speed of light from the two constants | printed figures | under 1 min |
| `sound` | Synthesizes the music and effects in time with the pictures and mixes in the voice | `src/audio/mix.wav` | 1 min |
| `render` | Draws all 6,068 frames in pieces of 2 seconds. Finished pieces are skipped, so it can be stopped and restarted. Delete `src/seg/*.mp4` after any change | `src/seg/000.mp4` to `126.mp4` | about 35 min |
| `encode` | Joins the pieces, brings the sound to about -14.5 LUFS, encodes | the film | about 6 min |

`recorded/narration.flac` and `recorded/final-mix.flac` are the exact narration and sound used in the published film.

## Code map (`src/`)

- `script.py` words of the film and pauses; `vo.py` narration; `srt.py` captions; `asr.py` optional proofreading by speech recognition
- `phys.py` physics (exact field of a moving charge, magnet and charge field lines) with tests
- `eng.py`, `kit.py` drawing: tone mapping, glow, text, lit 3D arrows, tubes, balls, mirror floor, photo plates
- `film.py` the 23 shots; `frame(t)` returns the picture at time t. `python3 still.py x 135` saves the frame at 135 s
- `film_t.py`, `audio.py` sound; `seg.py`, `rs.sh`, `final.sh` render and encode
- `bl/` Blender sets: `lab.py`, `hertz.py`, `letter.py`, `night.py`, shared `lib.py`, and `q.sh` with the exact settings used

## Random numbers

Every generator has a fixed seed written in the code (`default_rng(...)` in `film.py`, `kit.py`, `audio.py`, `phys.py` and `bl/`). Blender uses its fixed default seed.
Film grain depends only on the frame number.

## What may differ on another machine

- The narration can change by inaudible rounding on another processor. If it is spoken again, sentence times could move by a few milliseconds, so the recorded clips are used by default.
- Pictures drawn with another OpenGL driver differ by rounding at edges. Blender pictures differ slightly in noise with another version or processor type.
- The mp4 itself will not be byte-for-byte equal unless the ffmpeg and x264 builds are the same.

## Tested

The package was unpacked into an empty folder with another path, on the machine type listed in `versions.txt`.

- Voice step with the recorded clips: narration, sentence times and captions identical to the originals. One line spoken again from scratch: identical, sample for sample.
- Sound step: the mix is identical, sample for sample.
- One Blender picture (`let_a`) made again: identical, value for value.
- Nine frames drawn again and compared with the published mp4 (SSIM; the mp4 is compressed, so 1.0 is not expected):

| Time (s) | 8.00 | 28.00 | 73.00 | 110.00 | 142.00 | 195.00 | 217.00 | 222.50 | 236.00 |
|---|---|---|---|---|---|---|---|---|---|
| SSIM | 0.977 | 0.980 | 0.978 | 0.978 | 0.981 | 0.980 | 0.980 | 0.979 | 0.978 |

This package makes the corrected film (X-ray counter and Fizeau label changed after the fact-check).

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- `setup.sh` was written from the installed packages but was not run on a freshly installed machine.
- The person under the stars comes as a finished mesh and texture. The two scripts that baked it are included for reference and were not run again.
- The other Blender pictures were not all made again; the scripts and settings are the ones used.

## Quick check on a clean machine

After `setup.sh`, `bash test.sh film.mp4` draws six frames and prints how closely they match the published film. It was added on 1 January 2027 by the Claude that keeps this repository, and was tried on an empty Ubuntu 24.04. There it gave:

| Film frame | Time (s) | SSIM | PSNR (dB) |
|---|---|---|---|
| 364 | 15.17 | 0.977947 | 45.370641 |
| 1335 | 55.62 | 0.978253 | 38.817251 |
| 2427 | 101.12 | 0.977160 | 41.025609 |
| 3459 | 144.12 | 0.975878 | 39.696894 |
| 4490 | 187.08 | 0.978120 | 46.402101 |
| 5522 | 230.08 | 0.979798 | 45.319949 |
