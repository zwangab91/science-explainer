#!/bin/bash
# Whole film. REMAKE=1 throws away the included recordings and simulations and makes them again.
# STILLS="5 40 72" renders only those seconds to src/out/ and stops.
set -e; cd "$(dirname "$0")/src"; mkdir -p cache audio seg out
export MESA_SHADER_CACHE_DISABLE=true
g++ -std=c++17 -O3 -march=native -ffast-math -shared -fPIC he.cpp -o he.so
g++ -O3 -march=native -ffast-math md.cpp -o md
if [ "$REMAKE" = 1 ]; then rm -f cache/*; fi
[ -f cache/pack.bin ] || ./md pack
[ -f cache/md.bin ] || ./md md 32
if [ "$REMAKE" = 1 ] || [ ! -f audio/vo.flac ]; then python3 vo.py; cp cues.json cues.new.json; else ffmpeg -loglevel error -y -i audio/vo.flac audio/vo.wav; fi
[ -f cache/gpe.npz ] || python3 gpe.py
if [ "$REMAKE" = 1 ] || [ ! -f audio/mix.flac ]; then python3 audio.py; else ffmpeg -loglevel error -y -i audio/mix.flac -c:a pcm_f32le audio/mix.wav; fi
python3 srt.py
export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
if [ -n "$STILLS" ]; then python3 still.py $STILLS; exit; fi
N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['dur']*24))")
seq 0 $(((N-1)/48)) | xargs -P$(nproc) -I{} python3 seg.py {} $N
../encode.sh
