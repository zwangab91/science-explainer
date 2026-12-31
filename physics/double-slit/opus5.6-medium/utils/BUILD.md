# How to rebuild "The Double Slit"

4 min 16 s, 1920 x 1080, 24 frames per second. No video generation model was used. Every picture is calculated by the Python code in `src/`,
on ordinary processor cores, without a graphics card. The voice is the open Kokoro text-to-speech model reading `src/script.py`.
The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64, with about 8 GB of free disk:

    bash setup.sh             # pinned tools and downloads, each download checked by SHA-256
    bash build.sh             # makes the-double-slit.mp4 and the-double-slit.srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also records the narration again. Without it, the recording in `audio/` is used.
`STEP=prepare` (or `voice`, `sound`, `render`, `encode`) runs one step only.
`SEGS="0 45 127"` draws only those two-second pieces and joins them into `trial.mp4`. A stopped build goes on where it was: finished pieces in `seg/` are kept.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes | Time |
|---|---|---|---|
| prepare | `tdse.py b .004 1` and `tdse.py u .004 1` together: the Schrödinger equation for an electron wave meeting two slits and one slit | `cache/psi_b.npy`, `psi_u.npy` (0.9 GB each), `flux_*.npy` (where electrons land) | 40 s for the whole step |
| | `water.py`: the wave equation for water passing two gaps | `cache/water.npy` (0.5 GB), `water_e2.npy` | |
| voice | unpacks the recording, or with REMAKE=1 `tts.py` | `vo/all.wav`, `vo/cues.json` (start and end of every line) | 1 s, or about 1.5 min |
| sound | `audio.py`: music, effects, voice mix, timed from the lines and from the dots | `cache/mix.wav` | 35 s |
| | `srt.py`: captions | `the-double-slit.srt` | 1 s |
| render | `render.py`: 128 pieces of 48 frames, one per core at a time | `seg/000.mp4` to `127.mp4` (1.7 GB) | about 75 min |
| encode | `finish.py`: joins the pieces, sets loudness to -15 LUFS in two passes, encodes | `the-double-slit.mp4` | 6 to 8 min |

`core.py` is the ray tracer and the lettering, `film.py` holds the 26 shots, `script.py` the words and pauses, `root.py` finds the folder.
`sheet.py out.jpg 480 4 10 50 90` draws a quick contact sheet of chosen seconds.

## One line was recorded again

After a check of the facts, line `b3` (1:25, the distance between electrons) was corrected and recorded again. It was set into the finished
narration at its old start time, and every later line stayed where it was. `tts.py` does the same (`B3_SLOT`), so the build gives the corrected
film directly. The corrected map for that line is in `film.py`.

## Random numbers

All are seeded, so nothing changes from run to run. The dots on the screen are drawn at random from the calculated pattern, with a fixed seed for each
shot (the numbers passed to `draw` and `bach` in `film.py`). Film grain and the ray tracer's fine jitter are seeded with the frame number. Pellets, crowd and fades use seeds 1,
2, 3, 6 and 9. The sound uses seeds 8 and 1. The voice model gave the same result each time.

## Tested

In a new, empty folder whose path contains a space, after `NO_APT=1 bash setup.sh`, on the same type of machine that made the film.

Six frames against the published mp4. The film has fine grain, which the last encode smooths, so even the film's own original pieces do not score
higher than the last two columns show:

| Film frame | Time | SSIM | PSNR | SSIM of the original piece | PSNR of the original piece |
|---|---|---|---|---|---|
| 288 | 12.000 s | 0.946 | 42.6 dB | 0.952 | 43.0 dB |
| 1000 | 41.667 s | 0.939 | 41.0 dB | 0.944 | 41.4 dB |
| 2220 | 92.500 s | 0.963 | 43.2 dB | 0.969 | 44.2 dB |
| 3260 | 135.833 s | 0.941 | 41.0 dB | 0.945 | 41.4 dB |
| 4100 | 170.833 s | 0.932 | 41.0 dB | 0.937 | 41.4 dB |
| 5700 | 237.500 s | 0.954 | 43.1 dB | 0.958 | 43.5 dB |

Closer checks against the original working files:

- Pieces 0-10, 13, 16, 18, 22, 24, 30, 35, 38, 41, 42, 45, 48, 50, 51, 64, 69, 71, 75, 85, 87, 90, 94, 100, 103, 106, 112, 115, 119, 123 and 126 (1,968 of the 6,144 frames, with
  at least one piece from each of the 26 shots, and pieces from every stage at which the original was drawn) were drawn again in full. All 41 files are byte for byte the original.
- Simulations: all six files in `cache/` byte for byte the original.
- `REMAKE=1 STEP=voice`: all 40 lines, the joined narration and the timings are identical to the original, sample for sample.
- Sound mix: identical, sample for sample. Captions: byte for byte the published file.
- Join and encode of the whole film from the original pieces: 6,144 frames, 256.000 s, sound stream identical to the published film (same MD5), picture SSIM 0.985 against the published film over all frames.
- `SEGS="0 45 119" STEP=encode`, `MIX=recorded`, `test.sh` and both scripts in `checks/` ran without errors.

## What can differ

- The last encode uses a rate limit (`-maxrate`) and several threads, and x264 then gives a slightly different file each time. The picture looks the same, but the checksum differs. To compare exactly, compare the pieces in `seg/` or the sound stream.
- On another type of processor the drawing, the simulations or the voice may differ in the last digit, which nobody would see.
- `MIX=recorded` uses the stored 24-bit copy of the mix. It sounds the same but is rounded, so the sound stream is not bit for bit the published one. The default calculates the mix and is exact.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine (`PYTHON=python3.13 bash setup.sh` chooses one).

## Not yet tested

- The full drawing step in one go: 41 of the 128 pieces were drawn again, at least one from every shot.
- A second machine, another type of processor, and the apt lines of `setup.sh`.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None.

## Checking the physics and the voice

`venv/bin/python checks/check-physics.py` (after `STEP=prepare`, 1 min) halves the time step, compares two slits with one, finds the dark bands and works out the distance between electrons.
`venv/bin/python checks/check-voice.py` (after `REMAKE=1 STEP=voice`) writes down what the voice says and lists every line that differs from the script. A few harmless ones appear, such as "1998" for "nineteen ninety-eight".
