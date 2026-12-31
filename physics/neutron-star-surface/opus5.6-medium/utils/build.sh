#!/bin/bash
# Makes the film from start to finish: bash build.sh      (run setup.sh first)
#   REMAKE=1 bash build.sh        also records the narration again and rebuilds the music and mix
#   STEP=render bash build.sh     runs one step only: prepare, sound, render or encode
#   SEGS="0 57" STEP=render ...   draws only these 2-second pieces (0 to 116)
# Pieces already in work/seg are kept, so an interrupted run carries on. Delete a piece to draw it again.
# Result: standing-on-a-neutron-star.mp4 and .srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
mkdir -p work/assets work/vo work/seg
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }
NAMES=$(sed -n 's/^("\([a-z][0-9]\)".*/\1/p' src/script.py)

if want prepare; then
  g++ -O3 -march=native -ffast-math -fno-finite-math-only -std=c++17 -shared -fPIC -o src/libns.so src/ns.cpp
  gcc -O3 -march=native -ffast-math -shared -fPIC -o src/libpost.so src/post.c -lm
  "$PY" src/prep.py      # sky photo without planets and stars, star list, colours of hot bodies
  "$PY" src/prep2.py     # the smoother sky used in the "squeeze the star" and black hole shots
  # The narration sets the timing of the pictures, so the recorded lines are unpacked before anything is drawn.
  for n in $NAMES; do ffmpeg -y -loglevel error -i "audio/narration/$n.flac" -c:a pcm_s16le "work/vo/$n.wav"; done
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" src/tts.py       # narration: work/vo/*.wav
    "$PY" src/audio.py     # music, effects and voice: work/mix.wav
  fi
  "$PY" src/srt.py         # captions
fi

if want render; then
  "$PY" src/seg.py ${SEGS:-}   # 117 pieces of 48 frames, four at a time
fi

if want encode; then
  cd work
  ls seg/*.mp4 | sed "s#^#file '#;s#\$#'#" > list.txt
  if [ -n "$REMAKE" ]; then snd=(-i mix.wav); ac=(-c:a aac -aac_coder fast -b:a 256k); else snd=(-i ../audio/final-mix.m4a); ac=(-c:a copy); fi
  ffmpeg -v error -y -f concat -safe 0 -i list.txt "${snd[@]}" -map 0:v -map 1:a -c:v libx264 -preset fast -crf 19.5 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 "${ac[@]}" -shortest -movflags +faststart ../standing-on-a-neutron-star.mp4
fi
