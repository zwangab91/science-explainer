#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh        also recalculates the gluon field and the particle breakups, and remakes the narration and the sound mix
#   STEP=data bash build.sh       runs one step only: data, sound, render or encode
#   WORKERS=4                     pieces drawn at the same time
# Result: glueball.mp4 and glueball.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
export GALLIUM_OVERRIDE_CPU_CAPS=${GALLIUM_OVERRIDE_CPU_CAPS-avx}
cd src; mkdir -p cache seg
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want data && [ -n "$REMAKE" ]; then
  g++ -O3 -march=x86-64-v3 -ffast-math -fopenmp lattice.cpp -o lattice
  ./lattice 6.0 24 24 240 1.0 ../data/field.bin 2.9          # the gluon field
  "$PY" decays.py                                            # the particle breakups
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" vo.py                              # narration, and the time of every sentence: cues.json
    "$PY" audio.py                           # music, effects and voice
    ffmpeg -y -loglevel error -i ../audio/mix.wav -af "volume=4.4dB,aresample=192000,alimiter=limit=0.80:attack=3:release=60:level=false,aresample=48000" -c:a pcm_s24le ../audio/final.wav
  else ffmpeg -y -loglevel error -i ../audio/final-mix.flac -c:a pcm_s24le ../audio/final.wav; fi
  "$PY" srt.py ../glueball.srt               # captions
fi

if want render; then
  # pieces of 192 frames. A finished piece is kept, so a stopped run can go on. Delete src/seg/ to draw again.
  N=$("$PY" -c "import json;print(int(json.load(open('cues.json'))['dur']*24))")
  seq 0 $(((N-1)/192)) | LP_NUM_THREADS=1 xargs -P"${WORKERS:-4}" -I{} "$PY" seg.py {} "$N"
fi

if want encode; then
  for f in seg/[0-9]*.mp4; do echo "file '$f'"; done > pieces.txt
  if [ -z "$REMAKE" ]; then cp ../audio/published.m4a ../audio/final.m4a      # the compressed sound of the published film
  else ffmpeg -y -loglevel error -i ../audio/final.wav -c:a aac -b:a 256k -aac_tns 0 ../audio/final.m4a; fi
  ffmpeg -y -loglevel error -f concat -safe 0 -i pieces.txt -i ../audio/final.m4a -map 0:v -map 1:a -c:v libx264 -preset medium -crf 17 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -metadata title="The Glueball" -movflags +faststart ../glueball.mp4
fi
