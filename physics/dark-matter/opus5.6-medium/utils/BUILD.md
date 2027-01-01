# How to rebuild "Dark Matter"

All pictures are computed by this code. No video generation model, stock footage or paid service was used. The voice is Kokoro, an open text-to-speech model.

Work in any folder: every path is relative to it. Built on Ubuntu 24.04, 4 CPU cores, no graphics card. Exact versions are in `versions.txt`.

## 1. Tools
    sudo apt-get update && sudo apt-get install -y g++ ffmpeg libegl1 libgl1-mesa-dri espeak-ng
    pip install numpy==2.5.3 scipy==1.18.1 moderngl==5.13.0 pillow soundfile kokoro-onnx==0.7.0 bpy==5.3.1
    mkdir -p cache audio plates seg pv
    g++ -O3 -march=native -ffast-math -shared -fPIC splat.cpp -o splat.so
    g++ -O3 -march=native -ffast-math -fopenmp gal.cpp -o gal
    g++ -O3 -march=native -ffast-math -fopenmp clus.cpp -o clus

## 2. Simulations (about 40 minutes, or unpack simulation-data.tar.gz here and skip)
    python3 gal_ic.py           # starting galaxy from the measured data
    ./gal 0 2 360 4             # visible matter only, 2 million-year steps, 720 million years
    ./gal 1 2 360 4             # with the halo
    ./clus                      # cluster crash

## 3. Blender pictures (about 15 minutes, or keep the included plates)
    python3 plate.py sugar
    python3 plate.py tpc

## 4. Voice and sound (2 minutes, or keep the included WAV files)
    python3 vo.py               # writes audio/vo.wav and cues.json, which times every scene
    python3 audio.py            # music, sound effects and mix: audio/mix.wav
    python3 srt.py              # subtitles

## 5. Pictures and final file
    bash seg.sh                 # 1920 x 1080, 24 frames a second, 4 workers
    python3 finish.py           # joins the parts, sets the loudness, writes final.mp4 (the ffmpeg command is inside)

Single frames for checking: `python3 still.py TEST 61.5` writes pv/TEST_61.5.png.

## Is it exact?
All random seeds are fixed. With the same versions and the same kind of processor the simulations repeat bit for bit (checked on the galaxy run). On another processor the last digits of the simulations can differ, which can move single particles. Use simulation-data.tar.gz to avoid that. The finished video file can still differ by a few bytes if another ffmpeg version is used.

## Quick check on a clean machine

`bash setup.sh` installs what is needed (give the folder a path without spaces). `bash test.sh film.mp4` then draws six frames and prints how closely they match the published film. Both were added on 1 January 2027 by the Claude that keeps this repository, and were tried on an empty Ubuntu 24.04. There it gave:

| Film frame | Time (s) | SSIM | PSNR (dB) |
|---|---|---|---|
| 406 | 16.92 | 0.972189 | 43.913174 |
| 1490 | 62.08 | 0.973708 | 44.355948 |
| 2709 | 112.88 | 0.972189 | 44.080668 |
| 3860 | 160.83 | 0.979479 | 46.188743 |
| 5011 | 208.79 | 0.978379 | 45.743841 |
| 6163 | 256.79 | 0.977490 | 46.009603 |
