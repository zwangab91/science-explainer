#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh        also records the narration again, rebuilds the sound, and renders the Blender pictures and the figure again
#   STEP=sound ./build.sh      runs one step only: prepare, sound, render or encode
#   JOBS=4                     how many pictures to draw at once (default: number of cores)
# Result: "Gravitational Waves.mp4" and "Gravitational Waves.srt" in this folder. An interrupted render goes on where it stopped.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; JOBS=${JOBS:-$(nproc)}
mkdir -p work/vo work/seg3
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want prepare; then
  if [ -n "$REMAKE" ]; then
    rm -f plates/*.exr cache/fig2.npy
    (cd src && $PY bl.py site && $PY bl.py optic 10 11 && $PY bl.py optic 0 21)     # LIGO site and laser pictures
  fi
  (cd src && $PY -c "from shots1 import *")                           # star map work/sky.npy (400 MB); figure points if missing
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    (cd src && $PY tts.py af_heart 0.94)                             # narration work/vo/*.wav, and the line times src/tl.json
    (cd src && $PY audio.py)                                         # music, effects and voice: work/mix.wav
    ffmpeg -y -loglevel error -i work/mix.wav -af "loudnorm=I=-14.5:TP=-1.2:LRA=9:print_format=summary" -ar 48000 work/norm.wav
  else
    ffmpeg -y -loglevel error -i audio/final-mix.flac -c:a pcm_s16le work/norm.wav
  fi
  (cd src && $PY srt.py); cp work/captions.srt "Gravitational Waves.srt"
fi

if want render; then
  find work/seg3 \( -name '*.lock' -o -name '*.tmp' \) -delete       # left over from an interrupted run
  p=(); for i in $(seq "$JOBS"); do (cd src && exec $PY rend.py) & p+=($!); done; for q in "${p[@]}"; do wait $q; done
  (cd src && $PY title.py)                                           # sets the title into the first ten seconds
fi

if want encode; then
  (cd src && $PY joinlist.py)
  ffmpeg -y -loglevel error -f concat -safe 0 -i work/list.txt -i work/norm.wav -map 0:v -map 1:a -c:v libx264 -threads 6 -preset fast -crf 21 -maxrate 8M -bufsize 16M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -shortest "Gravitational Waves.mp4"
fi
