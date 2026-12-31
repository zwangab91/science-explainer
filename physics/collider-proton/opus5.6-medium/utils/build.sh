#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh        also remakes the terrain, the simulated collisions, the narration and the sound mix
#                                 (needs setup.sh to have run with TILES=1 and without NO_VOICE=1)
#   STEP=data bash build.sh       runs one step only: data, sound, render or encode
#   WORKERS=4                     pieces drawn at the same time
# Result: collider-proton.mp4 and collider-proton.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
export GALLIUM_OVERRIDE_CPU_CAPS=${GALLIUM_OVERRIDE_CPU_CAPS-avx}   # Mesa's software renderer crashed on one processor without this
cd src; mkdir -p cache audio seg
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want data; then
  if [ -n "$REMAKE" ]; then
    "$PY" terr.py                            # height map around Geneva, from 182 tiles: cache/terr.npz
    "$PY" ev.py                              # simulated proton collisions (Pythia 8): cache/ev.npz
  else cp ../data/terr.npz ../data/ev.npz cache/; fi
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" vo.py                              # narration: audio/vo.wav, and the time of every sentence: cues.json
    "$PY" audio.py                           # music, effects and voice: audio/mix.wav
    ffmpeg -y -loglevel error -i audio/mix.wav -af "volume=4.1dB,aresample=192000,alimiter=limit=0.80:attack=3:release=60:level=false,aresample=48000" -c:a pcm_s24le audio/final.wav
  else ffmpeg -y -loglevel error -i ../audio/final-mix.flac -c:a pcm_s24le audio/final.wav; fi
  "$PY" srt.py ../collider-proton.srt        # captions, from cues.json
fi

if want render; then
  # 7,493 frames in pieces of 240. A finished piece is kept, so a stopped run can go on. Delete src/seg/ to draw again.
  N=$("$PY" -c "import json;print(int(json.load(open('cues.json'))['dur']*30))")
  seq 0 $(((N-1)/240)) | LP_NUM_THREADS=1 xargs -P"${WORKERS:-4}" -I{} "$PY" seg.py {} "$N"
fi

if want encode; then
  for f in seg/[0-9]*.mp4; do echo "file '$f'"; done > pieces.txt
  ffmpeg -y -loglevel error -i audio/final.wav -c:a aac -b:a 256k audio/final.m4a
  ffmpeg -y -loglevel error -f concat -safe 0 -i pieces.txt -i audio/final.m4a -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 18 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -metadata title="What If You Were a Proton in a Collider" -movflags +faststart ../collider-proton.mp4
fi
