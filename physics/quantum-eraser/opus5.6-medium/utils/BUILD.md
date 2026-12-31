# How to rebuild "The Quantum Eraser"

The film is 4 min 34 s long, 1920 x 1080, 30 frames a second, 8,210 frames. It is drawn by a program: JavaScript and three.js describe each scene, a browser without a window draws each frame, and ffmpeg joins the frames into a video. No video-generation model was used.

You need Ubuntu 24.04 on an x86_64 computer, about 5 GB of free disk space and an internet connection for the setup. A graphics card is not needed. The film was made on 4 processor cores.

```
bash setup.sh        # installs the pinned tools into this folder
bash test.sh "/path/to/The Quantum Eraser.mp4"    # draws six frames and compares them with the published film
bash build.sh        # makes "The Quantum Eraser.mp4" and "The Quantum Eraser.srt" in this folder
```

`NO_APT=1 bash setup.sh` skips the system packages if you already have them. `NO_VOICE=1` skips the voice model, which only `REMAKE=1` needs.

## Steps in build.sh

Times are from the 4-core machine. `STEP=name bash build.sh` runs one step.

| Step | What it does | Program | Output | Time |
|---|---|---|---|---|
| prepare | Uses the included islands and dots. `REMAKE=1` recalculates the dots; `REMAKE_DEM=1` also downloads and rebuilds the islands. | `phys.py`, `dem.py` | `src/web/dots.json`, `src/web/dem.bin`, `src/web/dem.json` | 2 s |
| sound | Uses the published sound track. `REMAKE=1` speaks the narration again, plays the music and effects, mixes them and sets the loudness. Also writes the captions. | `tts.py`, `audio.py`, `fin.py`, `srt.py` | `src/vo/`, `src/web/cues.json`, `src/cache/`, the `.srt` | seconds, or 2 min with `REMAKE=1` |
| render | Draws the film in 55 pieces of 150 frames, four at a time. Finished pieces are kept, so an interrupted run carries on. | `web/render.mjs` | `src/seg/*.mp4` | about 25 min |
| encode | Joins the pieces and the sound (970 MB), then compresses them once more to the published size. | ffmpeg | `The Quantum Eraser.mp4`, 124 MB | 3 min |

If you change the film's pictures or words, delete `src/seg` before running `build.sh` again.

Without `REMAKE=1`, `build.sh` doesn't use `audio/narration.flac` or `audio/final-mix.flac`. They are lossless copies for listening, editing and comparing.

## What each program does

- `src/script.py`: the narration, line by line, with the pauses.
- `src/phys.py`: the quantum calculation. It works out where each photon lands and what its twin does, and checks that the whole-screen pattern never changes with the eraser. The random seeds are 11 for the dots and 3 for the order-of-events check.
- `src/web/main.js`: the scenes and their timing. `lab.js` is the optical table, `sea.js` the islands and sea, `eng.js` the camera, glow, grain and text.
- `src/synth.py`, `src/audio.py`, `src/mixdown.py`: the instruments, the score and the mix. The random seed is 8.
- `src/fin.py`: sets the loudness to -15 LUFS.
- `src/asr.py`, `src/asrmix.py`: optional check that transcribes the narration. Run them from `src` with `../venv/bin/python` after `WITH_CHECK=1 bash setup.sh`.
- `src/glitch.py`: optional check for sudden jumps between frames in the video files you name.
- `src/sheet.sh`: draws chosen moments as one contact sheet, for example `bash src/sheet.sh sheet.jpg 3 5 60 120`.

`sources-and-accuracy.md` lists the scientific papers and what was simplified.

## Tested

On the machine that made the film, from this archive's files unpacked in a new folder with a space in its path, after `NO_APT=1 bash setup.sh` (21 s).

Six frames against the published film, which is compressed, so 1.0 is not expected:

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 60 | 2.000 s | 0.982 | 46.8 dB |
| 1500 | 50.000 s | 0.982 | 45.7 dB |
| 3000 | 100.000 s | 0.981 | 45.7 dB |
| 4100 | 136.667 s | 0.981 | 44.9 dB |
| 5900 | 196.667 s | 0.981 | 46.6 dB |
| 7300 | 243.333 s | 0.981 | 46.2 dB |

- The same six frames were byte-for-byte equal to frames drawn with the original browser and its original switches.
- `STEP=render` drew 4 of the 55 pieces again (starting at frames 1500, 4050, 5850 and 7200, 600 frames in all). All four files were identical to the originals.
- `STEP=encode` joined those four with the other 51 original pieces. The picture and sound streams of the resulting film were identical to the published film's.
- `REMAKE=1` and `REMAKE_DEM=1`: the islands, dots, narration timings, every narration recording, the compressed sound track and the captions all came out identical to the film's.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. All the code, data and recordings behind the film are here or at the addresses in `INPUTS.md`.

## What can differ

- On another type of processor the 3D drawing, the voice model or the music may differ in the last digit, which nobody would see or hear.
- The last encode uses a bit-rate cap (`-maxrate 13M -bufsize 26M`) and several threads. It gave an identical result here, but such encodes can give a slightly different file from run to run or with another number of cores.
- Sound files made on the way (`src/cache/mix.wav`) carry the time they were written, so compare the sound and not the file.
- The published file has provenance information added on upload. Compare the picture and sound streams (`ffmpeg -i film.mp4 -c copy -f streamhash -`), not file checksums.
- The browser switches matter. Adding `--use-gl=angle --use-angle=swiftshader` to this browser changes the frames slightly.
- The film was made with Python 3.13. `setup.sh` uses your `python3` unless you set `PYTHON=`. Four supporting packages (attrs, flatbuffers, packaging, protobuf) are slightly newer here than when the film was made; the test above used the newer ones.

One oddity is kept so that the rebuild matches: the last encode labels the colours as BT.709, but the pictures were stored with the BT.601 formula. Players therefore show colours very slightly different from the drawn frames, by 3 levels out of 255 or less on average in the six test frames. To correct it in a new version, convert in the last encode with `-vf scale=in_color_matrix=bt601:out_color_matrix=bt709`.

## Not yet tested

- The other 51 pieces were not drawn again, and no full rebuild was run on a second machine.
- The `apt-get` lines and the Node.js download in `setup.sh` were not run, because the tools were already installed.
- The optional speech check was not run from this folder.
