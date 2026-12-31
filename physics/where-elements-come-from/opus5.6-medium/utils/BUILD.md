# Rebuild "Where Elements Come From" (4:02, 1920x1080, 24 fps)
No video-generation model was used. Python code computes every frame; the pictures are drawn by shader programs (OpenGL, run on the CPU) and one small C++ ray tracer for the gold ring.

Machine used: Ubuntu 24.04, 4 CPU cores, 15 GB memory, no graphics card. Exact versions: versions.txt. Keep the same Mesa version and OMP_NUM_THREADS=1 for the closest match (all random seeds are fixed in the code). A different CPU or driver may change single pixels by tiny amounts, so the file checksum can differ.

Tested: the archive was unpacked in a new folder on the same machine and six frames were drawn and compared with the finished (compressed) film:
   - frame 348 (14.50 s): PSNR 37.6 dB
   - frame 1370 (57.08 s): PSNR 41.6 dB
   - frame 2160 (90.00 s): PSNR 40.8 dB
   - frame 2892 (120.50 s): PSNR 41.7 dB
   - frame 5016 (209.00 s): PSNR 36.2 dB
   - frame 5560 (231.67 s): PSNR 35.4 dB

The whole narration was also recorded again there and matched the original sample for sample. Known gaps: setup.sh's downloads were not run on a clean machine, and a full rebuild on another processor is untested (ring.cpp uses -march=native, so ring frames may differ by tiny rounding there).

Quick way: `bash setup.sh`, then `bash build.sh`. To check a few frames against the finished film: `bash test.sh film.mp4`. The steps below are what those scripts do, one by one.

This is the corrected cut of 31 December 2026. Its 18 changed pieces were rendered again and joined with the unchanged ones; build.sh renders all 121 from the same code and gives this cut directly.

Random seeds: every random draw in the Python code has a fixed seed; there is no other randomness.

Run everything from this folder.

1. System packages (2 min)
   `apt-get update && apt-get install -y ffmpeg g++ libegl1 libgl1-mesa-dri libgles2 libglib2.0-0 libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 libsm6`
2. Python 3.13 packages (2 min)
   `pip install numpy scipy pillow moderngl soundfile bpy` (versions in versions.txt). For the narration only: `pip install kokoro-onnx sherpa-onnx`
3. Ring ray tracer
   `g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC ring.cpp -o ring.so`
4. Folders and sound files
   `mkdir -p cache seg out && ffmpeg -i audio/vo.flac audio/vo.wav && ffmpeg -i audio/mix.flac -c:a pcm_f32le audio/mix.wav`
5. Optional: remake the inputs. Not needed, results are included.
   - `python3 prep.py` (1 min): ball packing, noise volume, posed figure
   - `python3 vo.py` (1 min): narration and cues.json, needs models/ (INPUTS.md). Then `python3 asr.py audio/vo.wav` to check the speech
   - `python3 audio.py` (25 s): music, effects and mix, all synthesised
6. Render (about 50 min on 4 cores): `bash all.sh` writes seg/000.mp4 to seg/120.mp4, 48 frames each. all.log must end in "done" with no FAIL
7. Subtitles: `python3 srt.py` writes out/film.srt
8. Join and encode (5 min): `bash final.sh` writes out/where-elements-come-from.mp4

Single frames: `python3 still.py x 14.5 90` or a contact sheet: `python3 sheet.py out/sheet.png 3 14.5 40 90`.

Files: script.py narration; vo.py voice; el.py element data; lib.py table, stars, clouds, nuclei; film.py all shots and timing; core.py lit balls; eng.py drawing engine; ring.cpp gold ring; audio.py sound; prep.py inputs; clk.json click times (from film.py's CLK).
