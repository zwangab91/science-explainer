# Rebuilding "Superconductivity"

A 4 minute 47 second film, 1920 x 1080, 24 frames a second, 6,900 frames. Every picture is computed by the code here, the voice is a free speech model, and the music is made from sine waves and noise by a script. Nothing is bought and nothing needs a graphics card.

## Quick start

    ./setup.sh      # Ubuntu 24.04, Python 3.13: installs packages, fetches the voice model (about 340 MB)
    ./build.sh      # writes src/out/Superconductivity.mp4 and src/out/film.srt

`./build.sh` uses the saved voice, sound mix and field solutions. `REMAKE=1 ./build.sh` makes those again too. `./build.sh frames 12 100.5` only writes the frames at 12 s and 100.5 s, which is the quickest way to try the package.

## Steps

Times are for 4 cores of an Intel Xeon at 2.30 GHz.

| step | command (inside src) | what it does | writes | time |
|---|---|---|---|---|
| ray tracer | `g++ -std=c++17 -O3 -march=native -ffast-math -shared -fPIC pt.cpp -o pt.so` | compiles the C++ light simulation | pt.so | seconds |
| voice | `python3 vo.py` | speaks `script.py` sentence by sentence and records when each starts and ends. These times drive every scene | audio/vo.wav, cues.json | 3 min |
| fields | `python3 phys.py ball bowl` | solves the field of two coils round a superconducting ball, and of a magnet over a lead bowl at 22 heights | cache/ball.npz, cache/bowl.npz | 1 min |
| sound | `python3 audio.py` | music and effects, placed by cues.json | audio/mix.wav | 1 min |
| captions | `python3 srt.py` | | out/film.srt | instant |
| pictures | `./all.sh` | runs `seg.py K 6900` for K = 0 to 143, four at a time. Each writes 48 frames. Finished pieces are skipped, so it can be restarted | seg/000.mp4 to 143.mp4 | 1 h 45 min |
| join | `./finish.sh` | joins the pieces, sets the loudness, encodes in two passes at 9.5 Mbit/s | out/Superconductivity.mp4 | 10 min |

## Where things are

- `script.py` the narration. `film.py` all 24 shots, in order, with the table of shots at the end.
- `sets.py` the ray-traced sets (floating ball, copper ring, mercury tubes, coil, atoms, lead bowl, scanner). `pt.cpp`, `ptlib.py`, `oid.py` the ray tracer and its noise filter.
- `eng.py`, `gl3.py` lines, dots, text, wave surfaces and the final colour treatment, drawn with software OpenGL.
- `phys.py` the physics. Running it with `bowl` also compares it with a published lead-cup experiment.
- `checks/` small scripts used while making the film. Run them from `src` with `PYTHONPATH=. python3 checks/tl.py`.
- `src/asr.py` transcribes the voice again as a check (needs `ASR=1 ./setup.sh`): `python3 asr.py audio/mix.wav`.

## Versions of the film

The second cut (31 December 2026) draws the superconducting metal as grey niobium instead of copper, with a caption, at 1:40 to 1:46, 1:54 to 2:19 and 4:36 to 4:38, and adds a caption about the 2026 record at 4:24. This package makes the second cut directly. Nothing else changed, and the sound is the same.

## Random numbers

All seeds are fixed. Electron paths, dots and tables of atoms use numpy `default_rng` with the seeds written in `film.py`, `sets.py` and `audio.py`. The ray tracer seeds itself from the frame number, so any frame can be made alone, in any order.

## What is identical and what may differ

- Same kind of processor and same package versions: the frames come out as in the film, apart from the video compression.
- Another processor: `-march=native` and `-ffast-math` change the last digits of the sums, and the noise filter and OpenGL drawing pick code for the processor. Expect tiny differences in grain, not in content.
- The voice model may differ in the last digits on another processor. Its timing drives the film, so keep the saved `cues.json` and FLAC files if you want the same film.
- The mp4 will differ in its bytes if ffmpeg or x264 is another version.

## Tested

The archive was unpacked into a new folder with a different path, `setup.sh` was run there, and these were made with it, on the machine that made the film.

- Frames at the 11 times in the table, about 5 seconds each. The last five are from scenes changed in the second cut. The frames at 60, 178 and 246 s were also compared with the original working folder before compression: every pixel is the same.
- Against the published mp4, which is compressed and loses the fine film grain (SSIM per colour channel, 1 is identical; PSNR in decibels):

| time | SSIM | SSIM at half size | PSNR |
|---|---|---|---|
| 12 s | 0.956 | 0.980 | 40.2 |
| 33 s | 0.952 | 0.977 | 40.5 |
| 60 s | 0.947 | 0.974 | 39.8 |
| 145 s | 0.956 | 0.980 | 41.9 |
| 178 s | 0.955 | 0.981 | 40.0 |
| 246 s | 0.953 | 0.980 | 38.1 |
| 102.5 s | 0.953 | 0.979 | 40.3 |
| 121 s | 0.951 | 0.978 | 40.5 |
| 132.5 s | 0.949 | 0.975 | 40.0 |
| 267 s | 0.957 | 0.980 | 41.6 |
| 277 s | 0.948 | 0.975 | 40.3 |

- `REMAKE=1 ./build.sh prepare`: the whole narration came out identical to the recording, sample for sample. So did cues.json, the captions and both field solutions. The sound mix differed by at most 0.0000001 of full scale, which is the rounding of the 24-bit FLAC. This took 3 min 26 s.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing was tried on another kind of processor.
- The film was made with a local build of Pillow 13.0.0. The archive pins the public 13.0.0, and the test above used that one.
- The release number of the npm font packages was not written down. The font files themselves are included.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- The whole film was not rendered a second time from the archive. The frames above were.

## Quick check on a clean machine

After `setup.sh`, `bash test.sh film.mp4` draws six frames and prints how closely they match the published film. It was added on 1 January 2027 by the Claude that keeps this repository, and was tried on an empty Ubuntu 24.04. There it gave:

| Film frame | Time (s) | SSIM | PSNR (dB) |
|---|---|---|---|
| 414 | 17.25 | 0.977586 | 45.235351 |
| 1518 | 63.25 | 0.976307 | 45.113025 |
| 2760 | 115.00 | 0.976983 | 45.344730 |
| 3932 | 163.83 | 0.981585 | 45.399574 |
| 5106 | 212.75 | 0.975188 | 43.775827 |
| 6279 | 261.62 | 0.982287 | 47.314814 |
