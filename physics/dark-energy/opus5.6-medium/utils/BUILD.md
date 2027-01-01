# Rebuilding "Dark Energy" from an empty machine

Every picture is drawn by the Python, GLSL and Blender code in this archive. No video-generation model is used.
Tested on Ubuntu 24.04, 4 CPU cores, 16 GB memory, no graphics card. Exact versions are in `versions.txt`; input files and licences in `INPUTS.md`.

1. **System packages:** `apt-get update && apt-get install -y ffmpeg libegl1 libgl1-mesa-dri libxi6 libxxf86vm1 libxfixes3 libxrender1 libsm6 libxkbcommon0`
2. **Python 3.13 packages:** `pip install numpy==2.5.3 scipy==1.18.1 pillow==13.0.0 moderngl==5.13.0 glcontext==3.3.0 kokoro-onnx==0.7.0 onnxruntime==1.29.0 soundfile==0.14.0 sherpa-onnx==2.0.4 bpy==5.3.1`
3. **Folder:** unpack this archive as `/root/f` and work from there. The scripts expect that path. `mkdir -p seg cache out st audio`
4. **Voice (optional, about 2 min):** put the Kokoro files in `/root/models` (see INPUTS.md), then `python3 vo.py`. It writes `audio/vo.wav` and `cues.json`. Both are already here (`flac -d` or `ffmpeg -i audio/vo.flac audio/vo.wav`), so skip this to keep the timing identical.
5. **Universe calculations (seconds):** `python3 phys.py` prints the numbers in the film. `python3 futures.py` writes `const.npz`, `fade.npz`, `coll.npz` (already here).
6. **Two Blender stills (optional, slow; the finished ones are in `a/*.npy`):** `cd bl && python3 meadow.py q=1 s=48 t=4 && python3 sand.py q=.8 s=56 t=4 && python3 view.py meadow sand && cd ..`
7. **Sound (1 min):** `python3 audio.py` writes `audio/mix.wav` (the finished mix is here as `audio/mix.flac`).
8. **Frames (about 20 to 25 min on 4 cores):** `bash all.sh` writes 136 pieces of 48 frames to `seg/`.
9. **Join, loudness, sound, subtitles (8 min):** `bash final.sh` writes `out/Dark Energy.mp4` and `out/film.srt`.

All random seeds are fixed in the code. With the same package versions the frames come out the same. A different graphics driver or processor can change pixels by tiny, invisible amounts, and the Blender stills and the voice can differ slightly between processors, which is why the finished ones are included.

Checking tools: `python3 sheet.py out.jpg 10 20 30` draws a sheet of stills at those seconds; `python3 asr.py audio/mix.wav` transcribes the voice.

## Quick check on a clean machine

`bash setup.sh` installs what is needed (give the folder a path without spaces). `bash test.sh film.mp4` then draws six frames and prints how closely they match the published film. Both were added on 1 January 2027 by the Claude that keeps this repository, and were tried on an empty Ubuntu 24.04. There it gave:

| Film frame | Time (s) | SSIM | PSNR (dB) |
|---|---|---|---|
| 389 | 16.21 | 0.978674 | 44.617330 |
| 1428 | 59.50 | 0.978992 | 46.284713 |
| 2596 | 108.17 | 0.979387 | 46.597455 |
| 3700 | 154.17 | 0.980973 | 46.964832 |
| 4804 | 200.17 | 0.978324 | 46.661106 |
| 5907 | 246.12 | 0.978584 | 46.308002 |
