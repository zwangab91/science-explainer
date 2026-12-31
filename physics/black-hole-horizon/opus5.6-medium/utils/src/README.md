Falling Into a Black Hole: source. Paths assume /root/bh.
Build: gcc -O3 -march=native -ffast-math -fno-finite-math-only -shared -fPIC -o src/libbh.so src/bh.c -lm  (same for post.c -> libpost.so)
python: numpy scipy skia-python kokoro-onnx; apt libegl1 libgl1 ffmpeg.
Order: prep.py, tts.py, audio.py, mix.py, srt.py, seg.py (2 s segments, resumable, args = segment numbers), then ffmpeg concat with out/mix.wav.
bh.c/eng.py: exact Schwarzschild ray tracer for a falling or hovering camera with gas disc, stars and redshift. verify.py: independent Kerr-Schild check.
