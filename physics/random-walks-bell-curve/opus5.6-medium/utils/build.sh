#!/bin/bash
# Makes the film from start to finish: bash build.sh (run setup.sh first)
#   REMAKE=1  also records the narration again and repeats every simulation
#   STEP=...  one step only: prepare, voice, sound, render or encode
#   JOBS=4    pieces drawn at the same time.   PIECES="8 34" draws only these 2-second pieces (0 to 134)
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; export PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p cache audio seg out; want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }
if want voice; then
  if [ -n "$REMAKE" ]; then "$PY" vo.py; else ffmpeg -y -loglevel error -i ../audio/narration.flac -c:a pcm_s16le audio/vo.wav; fi
fi
if want prepare; then
  if [ -n "$REMAKE" ]; then
    for s in 11 12 13 14; do ./galton $s 3000 cache/g$s.bin 16 96 & done; ./galton 1 1 cache/s1.bin 2 480 single; wait   # about 7 minutes on 4 cores
    "$PY" dice.py A; "$PY" dice.py B; "$PY" women.py
  else "$PY" pack.py unpack; cp ../data/sim/* cache/; fi
fi
if want sound; then "$PY" audio.py; "$PY" srt.py; cp out/film.srt ../random-walks-bell-curve.srt; fi
if want render; then
  export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MESA_SHADER_CACHE_DISABLE=true; N=6458
  printf '%s\n' ${PIECES:-$(seq 0 $(((N-1)/48)))} | xargs -P"${JOBS:-4}" -I{} sh -c '"$PY" seg.py {} '$N' || { echo "piece {} failed" >&2; exit 1; }'
fi
if want encode; then
  for i in $(seq 0 134); do printf "file 'seg/%03d.mp4'\n" $i; done > list.txt
  if [ -n "$REMAKE" ] || [ ! -f ../audio/film-sound.m4a ]; then SND=(-i audio/mix.wav); A=(-ar 48000 -c:a aac -b:a 256k); else SND=(-i ../audio/film-sound.m4a); A=(-c:a copy); fi   # the published sound, or a new mix
  ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt "${SND[@]}" -c:v libx264 -preset faster -b:v 9500k -maxrate 16M -bufsize 24M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 "${A[@]}" -movflags +faststart ../random-walks-bell-curve.mp4
fi
