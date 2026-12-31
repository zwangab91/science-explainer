#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also recalculates the electron speeds, records the narration again and rebuilds the sound mix
#   STEP=sound ./build.sh     runs one step only: sound, render or encode
#   JOBS=4                    pieces drawn at the same time
#   CH=/path/to/chrome        uses another Chrome
# Result: parity-violation.mp4 and parity-violation.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CH=${CH:-$ROOT/chrome-linux64/chrome} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p audio seg
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" physics.py      # beta-decay spectrum and emission law: beta.json (256 electron speeds), and the numbers quoted in the film
    "$PY" vo.py           # narration: audio/vo.wav, and the start and end of every sentence: cues.json
    "$PY" score.py        # music, effects and voice: audio/mix.wav
    ffmpeg -y -loglevel error -i audio/mix.wav -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 audio/final.wav
  else
    ffmpeg -y -loglevel error -i ../audio/final-mix.flac audio/final.wav
  fi
  python3 captions.py; cp captions.srt ../parity-violation.srt
fi

if want render; then
  # 7,406 frames in pieces of 270, the same piece boundaries as the original. A finished piece is skipped if you start again.
  N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['dur']*30))"); export N
  seq 0 $(((N-1)/270)) | xargs -P"${JOBS:-4}" -I{} bash -c 'o=$(printf seg/s%02d.mp4 {}); a=$(({}*270)); b=$((a+270)); [ $b -gt $N ] && b=$N; [ -f $o.ok ] && exit 0
    node render.mjs seq $o $a $b 30; [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $o)" = $((b-a)) ] && touch $o.ok'
fi

if want encode; then
  for f in seg/s??.mp4; do echo "file '$f'"; done > list.txt
  ffmpeg -y -loglevel error -f concat -i list.txt -i audio/final.wav -c:v libx264 -preset faster -crf 21 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart ../parity-violation.mp4
fi
