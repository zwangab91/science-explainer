#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh          also renders the Blender stills, records the narration and composes the sound again
#   STEP=prepare ./build.sh      runs one step only: prepare, blender, sound, render or encode
#   JOBS=8 ./build.sh            draws that many pieces at once (default 4)
# Result: light-speed.mp4 and light-speed.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; JOBS=${JOBS:-4}; export PY ROOT
mkdir -p out/ch
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want prepare; then
  g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC src/fx.cpp -o src/fx.so
  cp data/cues.json out/                      # start and end of every sentence; everything on screen is timed from it
  $PY src/prep.py                             # star table, blackbody colors, Milky Way and dust map: out/*.npy
fi

if want blender; then
  if [ -n "$REMAKE" ]; then
    $PY src/cockpit.py 2112 140               # cockpit under three lights: out/cp_in.exr, cp_soft.exr, cp_hard.exr
    $PY src/sprites.py ship                   # out/ship.png
    $PY src/sprites.py astro 0 37             # running astronaut, 37 poses: out/astro_*.png
  else cp data/blender/* out/; fi
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    $PY src/tts.py                            # narration: out/vo.wav and out/cues.json
    $PY src/music.py                          # music, effects and voice: out/mix.wav
  fi
  $PY src/card.py                             # title card, 108 frames, and its sound: out/card.mp4, out/card.wav
  if [ -n "$REMAKE" ]; then
    $PY -c "import soundfile as sf,numpy as np;a,_=sf.read('out/card.wav');b,r=sf.read('out/mix.wav');sf.write('out/full.wav',np.concatenate([a,b]),r)"
  else ffmpeg -y -loglevel error -i audio/final-mix.flac out/full.wav; fi
  $PY src/srt.py                              # captions, then moved 3.6 s later to make room for the title card
  $PY - <<'P'
import re
def sh(m):
    h,mi,se,ms=map(int,m.groups());t=h*3600+mi*60+se+ms/1000+3.6;return '%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,int(round(t%1*1000))%1000)
open('light-speed.srt','w').write(re.sub(r'(\d\d):(\d\d):(\d\d),(\d{3})',sh,open('out/film.srt').read()))
P
fi

if want render; then
  # 93 pieces of 90 frames (3 s) each. A piece that already exists is skipped, so an interrupted run can go on.
  export OMP_NUM_THREADS=1
  N=$($PY -c "import json;print(int(json.load(open('out/cues.json'))['total']*30))")
  for a in $(seq 0 90 $((N-1))); do b=$((a+90)); [ $b -gt $N ] && b=$N; f=$(printf out/ch/%05d.mp4 $a); [ -e $f ] || echo $a $b $f; done > out/todo.txt
  [ ! -s out/todo.txt ] || xargs -P$JOBS -L1 $PY src/render.py seq < out/todo.txt
fi

if want encode; then
  [ "$(ls out/ch/?????.mp4 | wc -l)" = 93 ] || { echo "pieces are missing in out/ch"; exit 1; }
  cd out; { echo "file 'card.mp4'"; for f in ch/?????.mp4; do echo "file '$f'"; done; } > list.txt
  # The final picture was encoded in four parts (24, 24, 23 and 23 pieces), one thread each, then joined without encoding again.
  rm -f seg_0?; split -n l/4 -d list.txt seg_
  p=(); for i in 0 1 2 3; do ffmpeg -y -loglevel error -f concat -safe 0 -i seg_0$i -an -c:v libx264 -threads 1 -preset medium -crf 18 -maxrate 14M -bufsize 28M -pix_fmt yuv420p segv_$i.mp4 & p+=($!); done; for q in "${p[@]}"; do wait $q; done
  printf "file 'segv_%d.mp4'\n" 0 1 2 3 > segs.txt
  # Loudness and AAC. The tiny picture only sets the length, as the film did; it leaves the last sound packet exactly as published.
  ffmpeg -y -loglevel error -f concat -safe 0 -i segs.txt -i full.wav -c:v libx264 -preset ultrafast -crf 40 -vf scale=64:36 -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k -shortest sound.mp4
  ffmpeg -y -loglevel error -f concat -safe 0 -i segs.txt -i sound.mp4 -map 0:v -map 1:a -c copy -movflags +faststart ../light-speed.mp4
fi
