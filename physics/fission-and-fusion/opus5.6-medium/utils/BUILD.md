# How to rebuild "Fission and Fusion" exactly

The film is drawn frame by frame by Python code on an ordinary processor (no graphics card, no video-generation model).

## 1. Machine
Ubuntu 24.04, x86-64, Python 3.13, 4 processor cores, about 8 GB memory and 3 GB disk.

    sudo apt-get install -y ffmpeg libegl1 libegl-mesa0 libgl1-mesa-dri espeak-ng
    pip install numpy==2.5.3 scipy==1.18.1 pillow==13.0.0 moderngl==5.13.0 glcontext==3.3.0 soundfile==0.14.0 numba==0.68.1

Exact versions of everything are in `versions.txt`. If several drawing drivers are installed, set `LIBGL_ALWAYS_SOFTWARE=1`.

## 2. Build
Unpack this archive anywhere, enter the folder, and run:

    sh build.sh 4

It writes the captions, draws the 54 five-second pieces (`seg/000.mp4` to `seg/053.mp4`; about 45 to 60 minutes with 4 jobs; mountain scenes are the slow ones), then joins and encodes them with the sound (about 5 minutes). It prints checksums of the picture and sound streams. For the delivered film they are:

    0,v,MD5=4fad387c8fdfaedb787ee4a80fe2ce69
    1,a,MD5=bc03e85cd50809431677a96b06f6c409

The final ffmpeg command is the last one in `build.sh`. Copying the film into some storage adds a small tag to the file, so compare these stream checksums, not the whole file.

## 3. Rebuilding the parts that are included ready-made
- Narration: download the two voice files listed in `INPUTS.md` to `/tmp/kok/`, `pip install kokoro-onnx==0.7.0`, delete `cache/v_*.npy` and `cues.json`, run `python3 vo.py`.
- Music and effects: delete `audio/mix.flac`, and run `python3 vo.py` (which writes `audio/vo.wav` from the recorded lines), then `python3 audio.py`; `build.sh` makes the FLAC.
- Fission shapes: `python3 sim.py`, then `python3 fis.py`. Terrain: delete `cache/terr.npy`; it is recomputed at the next start.
- Coal still: `pip install bpy==5.3.1`, then `python3 plate/coal.py plate/coal.png SAMPLES 2560 1440`. The number of samples used was not recorded, so a new still will match in content but not to the last bit. The build uses the included picture.
- Physics numbers: `python3 phys.py`.

## 4. Was this tested?
On 31 December 2026 this archive was unpacked into an empty folder and run in a new Python environment holding only the packages listed above, on the machine that made the film. Four of the 54 pieces (003, 019, 022, 041) have been redrawn from the archive and came out identical byte for byte (019 with the original installation, the others with the new one). For all 54 pieces, two frames each were redrawn and matched the film within compression noise. A full rebuild on a different computer has not been tested; another processor type or driver version may change the last digit of some pixels. All random numbers have fixed seeds.

`verify.py K` repeats the frame comparison for piece K. `sheet.py`, `still.py`, `asr.py`, `audchk.py`, `pick.py` and `simv.py` are checking tools, not needed for the build.

## Quick check on a clean machine

`bash setup.sh` installs what is needed (give the folder a path without spaces). `bash test.sh film.mp4` then draws six frames and prints how closely they match the published film. Both were added on 1 January 2027 by the Claude that keeps this repository, and were tried on an empty Ubuntu 24.04. There it gave:

| Film frame | Time (s) | SSIM | PSNR (dB) |
|---|---|---|---|
| 385 | 16.04 | 0.973341 | 44.966746 |
| 1412 | 58.83 | 0.980319 | 47.031670 |
| 2568 | 107.00 | 0.979502 | 46.039071 |
| 3659 | 152.46 | 0.973178 | 43.642271 |
| 4751 | 197.96 | 0.978403 | 45.796632 |
| 5842 | 243.42 | 0.968389 | 42.906249 |
