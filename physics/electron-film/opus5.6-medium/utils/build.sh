#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also records the narration again and recalculates the two-atom energies
#   STEP="prepare" ./build.sh  runs one step only: prepare, sound, render or encode
#   PY=/path/to/python         uses another Python
# If a render is interrupted, start it again with STEP=render: finished segments are kept.
# Result: electron.mp4 and electron.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p cache/seg out vo
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want prepare; then
  # energy of two hydrogen atoms with matching spins, at 12 distances
  if [ -n "$REMAKE" ]; then "$PY" fci.py; else cp ../data/trip.npy cache/trip.npy; fi
  # the electron wave through both slits (b), only the upper (u), only the lower (l); time step .04; 1 = keep the wave itself
  "$PY" tdse.py b .04 1 & p1=$!; "$PY" tdse.py u .04 0 & p2=$!; "$PY" tdse.py l .04 0 & p3=$!; wait $p1; wait $p2; wait $p3
fi

if want sound; then
  if [ -n "$REMAKE" ]; then "$PY" mkvo.py af_heart 0.95   # narration: vo/af_heart.wav, and the line times vo/cues.json
  else ffmpeg -y -loglevel error -i ../audio/narration.flac -c:a pcm_s16le vo/af_heart.wav; fi
  "$PY" audio.py                                          # music, effects and voice: cache/mix.wav
  "$PY" srt.py                                            # captions
fi

if want render; then
  [ -f cache/title.mp4 ] || "$PY" title.py                # title card, 72 frames
  "$PY" render.py                                         # 57 segments of 4 s, four at once: cache/seg/000.mp4 to 056.mp4
fi

if want encode; then
  "$PY" assemble.py                                       # title sound, loudness, joining: out/final.mp4 and out/final.srt
  ffmpeg -y -loglevel error -i out/final.mp4 -c:v libx264 -preset medium -crf 20 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -c:a copy -movflags +faststart ../electron.mp4
  cp out/final.srt ../electron.srt
fi
