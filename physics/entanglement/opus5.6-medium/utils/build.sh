#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh      also records the narration again and rebuilds the sound mix
#   STEP=sound bash build.sh    runs one step only: sound, render or encode
#   JOBS=8                      parts drawn at the same time (default 4)
#   CHROME=/path/to/chrome-headless-shell    uses another browser
# Result: entanglement-bells-theorem.mp4 and entanglement-bells-theorem.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p seg
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" narr.py       # narration: voice.wav, and the time of every line: timing.json
    "$PY" audio.py      # music, effects and voice: mix.wav
  else
    ffmpeg -y -loglevel error -i ../audio/narration.flac voice.wav
    ffmpeg -y -loglevel error -i ../audio/mix.flac mix.wav
  fi
  "$PY" srt.py; cp film.srt ../entanglement-bells-theorem.srt     # captions, from timing.json
fi

if want render; then
  # 40 parts of 200 frames (the last has 185). A part that is already there is kept, so a stopped run can be continued.
  N=$("$PY" -c "import json;print(round(json.load(open('timing.json'))['dur']*30))"); export N     # 7985
  seq 0 200 $((N-1)) | xargs -P"${JOBS:-4}" -I{} bash -c 'e=$(({}+200)); [ $e -le $N ] || e=$N; f=seg/$(printf %05d {}); [ -f $f.mp4 ] || { node render.mjs vid {} $e $f.tmp.mp4 && mv $f.tmp.mp4 $f.mp4; }'
fi

if want encode; then
  for f in seg/?????.mp4; do echo "file '${f#seg/}'"; done > seg/l.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i seg/l.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset fast -crf 21 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -af "volume=2.6dB,alimiter=limit=0.76:level=false" -ar 48000 -c:a aac -b:a 256k -movflags +faststart -metadata title="Entanglement and Bell's Theorem" ../entanglement-bells-theorem.mp4
fi
