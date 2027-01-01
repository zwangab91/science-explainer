# Rebuild "Antimatter" (4:36, 1920x1080, 24 frames a second)

The film is made by Python code. No video-generation model, stock footage or recorded music was used. Blender drew nine realistic still pictures, a small OpenGL program (GLSL shaders run by Mesa on the processor, no graphics card needed) moves over them and draws everything else frame by frame, Kokoro speaks the narration, and numpy makes the music.

## Quick start (Ubuntu 24.04, x86_64, Python 3.13)

    ./setup.sh                      # packages and voice model, checked against SHA-256 (NOVOICE=1 skips the voice model)
    ./build.sh                      # whole film: out/Antimatter.mp4 and out/Antimatter.srt
    REMAKE=1 ./build.sh             # also redo the narration, simulation and Blender stills instead of using the saved ones
    ./build.sh frames 240 2736      # only frames 240 and 2736, as PNG in out/frames
    venv/bin/python compare.py Antimatter.mp4   # compare those frames with the published film

`PYTHON=/path/to/python3.13 ./setup.sh` picks another Python. `JOBS=8 ./build.sh` uses more processes. If the build stops, run it again: finished pieces are kept. After changing any code, delete `src/seg`.

## Steps

Times are on 4 cores of an Intel Xeon at 2.60 GHz. All code is in `src/`.

| Step | Code | Time | Writes |
|---|---|---|---|
| 1 Narration, with sentence times | `vo.py` (Kokoro, voice af_heart, speed 1.0) | 1.6 min, saved | `audio/vo.wav`, `cues.json` |
| 2 PET scan simulation | `phys_pet.py` | 2 s, saved | `cache/pet.npz` |
| 3 Hand mesh and skin relief | `hand_mesh.py`, `skin_tex.py` | 2 s and 1.8 min, only for the hand still | `cache/hand.npz`, `cache/ridge.npz` |
| 4 Blender stills | `p_kitchen.py`, `p_bulb.py`, `p_desk.py`, `p_lab.py`, `p_hand.py`, `p_pet.py`, all on `bl.py` | about 25 min one after another (75 to 350 s each), saved | `hi/*.exr` |
| 5 Music, effects and mix | `audio.py` | 45 s | `audio/mix.wav` |
| 6 Picture, 70 pieces of 96 frames | `seg.py`, which calls `film.py` (all scenes), `gfx.py`, `stairs.py`, `eng.py` | roughly 25 min with 4 processes (estimated from four pieces in 87 s) | `seg/000.mp4` to `069.mp4` |
| 7 Join, encode at 10 Mbit/s, set loudness | ffmpeg, in `build.sh` | 5 min | `out/Antimatter.mp4` |
| 8 Captions | `srt.py` | 1 s | `out/Antimatter.srt` |

"Saved" means the result is in the archive and is used unless `REMAKE=1`. Not needed for the film: `physics.py` prints the numbers quoted in it, `shot.py` makes a sheet of small stills, `ex.py` turns an EXR into a JPG, `asr.py` transcribes the narration as a check (it needs sherpa-onnx and a Whisper model, not installed by `setup.sh`).

The film was finished with one correction, the moving "hole" at about 1:54 to 1:58. `film.py` already contains it.

Two narration lines were corrected afterwards (3:44 "CERN has made whole atoms of antihydrogen" and 4:08 "can make in a year"), because CERN's antimatter source has been switched off since 31 August 2026. `vo.py` gives each new line the same slot as the old one (`SLOT`), so the picture and every other line stay where they were. In the published film the compressed picture was kept and only the sound was replaced. The build gives this final cut directly.

## Random numbers

Every seed is fixed in the code: 7 in `phys_pet.py`; 3 in `skin_tex.py`, `p_kitchen.py` and `gfx.py`; 1 in `p_desk.py`; 8 in `audio.py`; 3, 4, 9, 12, 21 and per-track seeds in `film.py`. The film grain depends only on the frame number. Blender uses its default fixed seed.

## Tested

In a new folder, with a new Python environment made by `setup.sh` (system packages were already installed), on the same type of machine:

- **Picture, exact test.** Pieces 5, 28, 45 and 60 (20, 112, 180 and 240 s, 384 frames) were rendered again. The files are byte for byte the same as those the film was joined from.
- **Picture against the published film.** 70 frames, one from the middle of each piece (2.00 s, 6.00 s, and so on every 4 s, and 275.83 s): SSIM 0.945 to 0.978, mean 0.957; PSNR 38 to 44 dB. This is a little under the usual 0.97 because the film has fine grain that compression smooths. The exact test above shows the rendering itself is the same. Six of them:

| Time | Frame | SSIM | PSNR |
|---|---|---|---|
| 10.00 s | 240 | 0.9536 | 41.2 |
| 62.00 s | 1488 | 0.9576 | 41.5 |
| 114.00 s | 2736 | 0.9517 | 39.7 |
| 162.00 s | 3888 | 0.9586 | 41.8 |
| 214.00 s | 5136 | 0.9585 | 41.4 |
| 270.00 s | 6480 | 0.9560 | 41.3 |

- **Narration.** All lines made again, the two corrected ones after the correction: every sample and every time in `cues.json` is identical.
- **Sound mix.** Made again after the correction: every sample is identical. The finished audio track was compared before the correction and was identical too.
- **Simulation, hand mesh, skin relief.** Identical.
- **Blender stills.** All nine made again. Six are identical. `desk_close`, `desk_wide` and `lab` differ in a few pixels by at most 0.03, on average less than 0.00001, which cannot be seen.
- **Joining.** Before the narration correction, `build.sh` was run through to the end using the original 70 pieces. Same length (6,626 frames), same audio track, same captions. The compressed picture is not byte for byte the same: SSIM between the two files is 0.986 or higher in every 20th frame. The likely cause is x264's bit-rate limit working across several threads.

On another processor or Mesa version, expect tiny differences in colour rounding and in the voice's sample values.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The film was made with a Pillow build labelled 13.0.0.post1, which PyPI does not offer. The package uses 13.0.0; the four pieces tested came out identical with it.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- The whole film was not rendered again in one go; the parts above were tested separately.
- `setup.sh` was tested without its `apt-get` step, on Ubuntu 24.04 only.

## Quick check on a clean machine

After `setup.sh`, `bash test.sh film.mp4` draws six frames and prints how closely they match the published film. It was added on 1 January 2027 by the Claude that keeps this repository, and was tried on an empty Ubuntu 24.04. There it gave:

| Film frame | Time (s) | SSIM | PSNR (dB) |
|---|---|---|---|
| 397 | 16.54 | 0.980146 | 45.648194 |
| 1457 | 60.71 | 0.981392 | 47.435912 |
| 2650 | 110.42 | 0.978643 | 45.631781 |
| 3776 | 157.33 | 0.979868 | 46.777475 |
| 4903 | 204.29 | 0.982209 | 47.302726 |
| 6029 | 251.21 | 0.980413 | 46.826698 |
