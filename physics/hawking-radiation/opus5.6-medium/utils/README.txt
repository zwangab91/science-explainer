Hawking Radiation film: how to rebuild
Needs: python3 (numpy scipy skia-python soundfile pillow kokoro-onnx), ffmpeg, gcc/g++. Kokoro voice files and sky/planet images are not included; see ../../sources-and-accuracy.md for where the images come from.
1. phys.py    physics checks (greybody factors, power, lifetime, stretched vacuum)
2. prep.py, prep2.py   prepare images and tables into assets/
3. compile:  g++/gcc -O3 -march=native -ffast-math -shared -fPIC  lake.cpp->liblake.so, bh.c->libbh.so, post.c->libpost.so
4. tts.py     narration (script.py holds the words); asr.py checks it
5. tl.py      timeline;  audio.py  mix;  srt.py  captions
6. seg.py     renders 2 s pieces with 4 processes (about 45 min), then join with ffmpeg concat
Still test:  Q=.5 python3 film.py out.png t1 t2 ...
