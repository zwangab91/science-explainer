# Rebuild "Renormalization"

No video generation model is used. Every frame is computed by the Python and C++ code here and drawn with OpenGL (moderngl) on the processor. No graphics card is needed.

Machine used: Ubuntu 24.04, 4 cores, 16 GB memory, 15 GB free disk. Exact versions are in versions.txt.

## From an empty machine to the film

```
sudo apt-get install -y ffmpeg g++ libegl1 libegl-mesa0 libgl1-mesa-dri
python3.13 -m pip install numpy==2.5.3 scipy==1.18.1 pillow==13.0.0 moderngl==5.13.0 glcontext==3.3.0 soundfile==0.14.0
mkdir -p /tmp/w                      # the scripts expect this folder
tar xzf source.tar.gz -C /tmp/w
cp render-data.tar.gz.* /tmp/w/
cd /tmp/w
bash unpack.sh                       # about 15 to 30 minutes: restores recorded data, recomputes the stream flow
bash build.sh                        # about 45 minutes on 4 cores: 32 parts, then joins them with the sound
python3 srt.py                       # subtitles
```

The result is out/Renormalization.mp4. The final ffmpeg command is in fin.sh. Copying the file into some storage services adds a provenance block, so compare the streams (ffmpeg -i FILE -c copy -f streamhash -), not the files.

## What render-data holds, and how it was made

These steps are only needed to change the physics or the sound. They use random numbers. The results are included so that the film can be rebuilt exactly; running the two toy fluids, the water molecules or the magnets again gives the same physics but not the same individual dots.

| Recorded result | Made by |
|---|---|
| audio/vo.flac, cues.json | src/vo.py (Kokoro voice af_heart, speed 0.95) |
| audio/mix.flac | audio.py, seed 8 (all music and sounds are synthesized), then stored as 24-bit FLAC |
| cache/bed.png | src/bed.py (pebbles, Blender Cycles, seed 3) |
| cache/md.npz, md2.npz | src/md.py, then src/md2.py (OpenMM, TIP3P-FB water, 288 K) |
| cache/is_hot, is_crit, is_cold.pack | src/ising2.cpp, arguments: temperature, 6561, sweeps, start, seed, output file. Temperatures 1.01, 1.00 and 0.99; critical sample at least 140 sweeps |
| cache/zA.bin, tileA.npz, dye_A, dye_3a | src/fhp2.cpp (toy fluid 1, D 202, U 0.22), modes run and zoom; zg.py writes the zoom schedule |
| cache/zB.bin, rg.npy, dye_B, dye_3b | src/srd2.cpp: `./srd2 run 70 0.22 16500 6`, then mode zoom |
| cache/dye_3n, dye_W | src/lbm.cpp: `./lbm sim/ns.bin 48 .08 120 75 24` |
| cache/dye_H | src/lbm.cpp with Reynolds number 0.1 (honey), D 24, U .002 |
| cache/fleck.npz | film.py, from the stream flow |
| cache/traces.npz | film.py, from the three flows |
| par.json | time windows and measured numbers (win.py, cs.py, st2.py; stickiness from src/srd3.cpp: `OMP_NUM_THREADS=1 ./srd3 shear L boxes seed 1`, with L 8, 32 and 128, averaged over seeds) |

The stream flow (sim/st.bin, 3.2 GB) has no random steps after its fixed seed. It is recomputed by unpack.sh and matched the original bit for bit in a test of the first 402 of 1700 saved frames on the same kind of processor. A processor without AVX-512 may round differently in the last digit.

## Quick check on a clean machine

`bash setup.sh` installs what is needed (give the folder a path without spaces). `bash test.sh film.mp4` then draws six frames and prints how closely they match the published film. Both were added on 1 January 2027 by the Claude that keeps this repository, and were tried on an empty Ubuntu 24.04. There it gave:

| Film frame | Time (s) | SSIM | PSNR (dB) |
|---|---|---|---|
| 454 | 15.13 | 0.978842 | 45.608652 |
| 1668 | 55.60 | 0.967886 | 40.123699 |
| 3033 | 101.10 | 0.980455 | 45.961742 |
| 4322 | 144.07 | 0.978778 | 45.650528 |
| 5611 | 187.03 | 0.984084 | 45.469973 |
| 6900 | 230.00 | 0.977914 | 44.825165 |
