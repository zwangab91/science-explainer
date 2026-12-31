# Photographing a Black Hole: how to rebuild

1. Needs Python with numpy, scipy, opencv, moderngl (EGL), soundfile, Pillow, kokoro-onnx (model files not included), ffmpeg, gcc.
2. `git clone https://github.com/eventhorizontelescope/2019-D01-01` for the telescope data. `img.py` is the imager, `runs.py <data set> <start>` makes one reconstruction (results in `runs/`). `prep.py` turns them into `cache/eht.npz`.
3. `gcc -Ofast -march=native -mprefer-vector-width=512 -fopenmp-simd -shared -fPIC -o libgas.so gas.c -lmvec -lm` (curved-light gas renderer). `g++ -Ofast -march=native -o sdf sdf.cpp` then `plates.sh` (doughnut on the Moon, radio dishes; about 45 s a frame per core).
4. `vo.py` (narration), `audio.py` (music and mix), `srt.py` (captions).
5. `go.sh 4 $(seq 0 59)` renders 4-second pieces, `assemble.sh` joins them.
6. Checks: `verify.py` (light bending against the exact integral, sizes), `qa.py` (jumps between frames), `asr.py` (speech recognition on the sound), `still.py` (stills).

Paths in the scripts point at the original working folders and need adjusting. Textures (NASA Blue Marble) are not included.
