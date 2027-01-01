#!/bin/bash
# Makes the film. JOBS=4 sets how many drawing processes run. REMAKE=1 also speaks the narration and runs the pizza simulation again.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; PY="$ROOT/venv/bin/python"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd src; mkdir -p cache audio out ../cache
[ -f audio/vo.wav ] || ffmpeg -y -loglevel error -i ../audio/narration.flac -c:a pcm_s16le audio/vo.wav
if [ -n "${REMAKE:-}" ]; then "$PY" vo.py; "$PY" gsim.py A & "$PY" gsim.py B & wait; fi
"$PY" verify.py
"$PY" audio.py; "$PY" srt.py
"$PY" -c "import pizza; pizza.fields()"          # draws the topping texture once
rm -f ../seg/*.lock ../seg/*.part.mp4 2>/dev/null || true
for i in $(seq "${JOBS:-4}"); do "$PY" render.py & done; wait
bash finish.sh
echo "film: $ROOT/out/film.mp4   captions: $ROOT/src/out/film.srt"
