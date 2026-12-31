#!/bin/bash
# ./build.sh            makes the whole film (about 2 hours on 4 cores), using the saved voice, sound mix and field solutions
# REMAKE=1 ./build.sh   also makes the voice, the field solutions and the sound mix again
# ./build.sh prepare    stops before rendering
# ./build.sh frames 12 100.5   writes single frames (times in seconds) to src/out/hq_<time>.png
set -e; cd "$(dirname "$0")"; [ -d venv ] && export PATH="$PWD/venv/bin:$PATH"; cd src
mkdir -p cache audio seg out
export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MESA_SHADER_CACHE_DISABLE=true
[ -f pt.so ] || g++ -std=c++17 -O3 -march=native -ffast-math -shared -fPIC pt.cpp -o pt.so
[ "$1" = frames ] && { shift; exec python3 frames.py "$@"; }
if [ "$REMAKE" = 1 ]; then
  python3 vo.py                 # voice: audio/vo.wav, cues.json
  python3 phys.py ball bowl     # fields: cache/ball.npz, cache/bowl.npz
  python3 audio.py              # music and effects over the voice: audio/mix.wav
  rm -f audio/mix.flac
fi
python3 srt.py                  # captions: out/film.srt
[ "$1" = prepare ] && exit
./all.sh; ! grep FAIL all.log   # 144 pieces of 2 seconds: seg/*.mp4 (finished pieces are kept if you restart)
./finish.sh                     # out/Superconductivity.mp4
