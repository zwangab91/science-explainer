#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh       also records the narration again and repeats every simulation
#   STEP=render bash build.sh    runs one step only: prepare, voice, simulate, sound, render or encode
#   JOBS=8                       pieces drawn at the same time (4 if left out)
#   PIECES="8 34" STEP=render    draws only these 2-second pieces (0 to 144). Finished pieces in src/seg are never drawn twice.
# Result: bose-einstein-condensate.mp4 and bose-einstein-condensate.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p cache audio seg out
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want prepare; then
  [ -f pt.so ] || g++ -std=c++17 -O3 -march=native -ffast-math -shared -fPIC pt.cpp -o pt.so
  if [ -n "$REMAKE" ]; then rm -f cache/*; else cp ../data/{evap.npz,tof.npy,coinH.npy,coinT.npy} cache/; fi   # coin faces are redrawn by ptlib.py when missing
fi

if want voice; then
  if [ -n "$REMAKE" ]; then "$PY" vo.py                                                     # audio/vo.wav and the line times, cues.json
  else ffmpeg -y -loglevel error -i ../audio/narration.flac -c:a pcm_s16le audio/vo.wav; fi
fi

if want simulate; then
  [ -f cache/tof.npy ]      || "$PY" phys.py        # cooling cloud, released from its trap
  [ -f cache/evap.npz ]     || "$PY" evap.py        # evaporative cooling, 5,000 atoms with collisions
  p=(); for k in both one; do [ -f cache/gp_$k.npz ] || { "$PY" gp.py $k & p+=($!); }; done   # the two condensates that meet (144 MB each, so not included)
  for q in "${p[@]}"; do wait $q; done
fi

if want sound; then
  "$PY" audio.py                                     # music, effects and voice: audio/mix.wav
  "$PY" srt.py; cp out/film.srt ../bose-einstein-condensate.srt
fi

if want render; then
  export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MESA_SHADER_CACHE_DISABLE=true PY
  N=$("$PY" -c "import json;print(int(json.load(open('cues.json'))['dur']*24))")   # 6933 frames, 24 a second
  printf '%s\n' ${PIECES:-$(seq 0 $(((N-1)/48)))} | shuf --random-source=script.py | xargs -P"${JOBS:-4}" -I{} sh -c '"$PY" seg.py {} '$N' || { echo "piece {} failed" >&2; exit 1; }'
fi

if want encode; then
  for i in $(seq 0 144); do printf "file 'seg/%03d.mp4'\n" $i; done > list.txt
  # +4.82 dB brings the mix from -19.32 to about -14.5 LUFS
  ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i audio/mix.wav -af "volume=4.82dB,alimiter=limit=0.84:level=false" -ar 48000 -c:v libx264 -preset faster -b:v 9500k -maxrate 16M -bufsize 24M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart ../bose-einstein-condensate.mp4
fi
