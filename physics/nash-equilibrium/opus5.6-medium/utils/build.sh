#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also records the narration again and rebuilds the sound mix
#   STEP=sound ./build.sh     runs one step only: sound, render or encode
#   JOBS=4                    how many pieces are drawn at once
#   CHROME=/path FFMPEG=/path use another Chrome or ffmpeg
# Result: nash-equilibrium.mp4 and nash-equilibrium.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf FFMPEG=${FFMPEG:-ffmpeg}
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; JOBS=${JOBS:-4}
cd src; mkdir -p a seg
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then
  if [ -n "$REMAKE" ]; then
    # The narration was made in three passes, repeated here in the same order. Each pass reads the files of the one before.
    $PY narr.py                                   # first recording: voice.wav, timing.json
    $PY fix.py                                    # one mispronounced word ("close")
    $PY narr2.py                                  # ten lines reworded: voice2.wav, timing2.json
    mv voice2.wav voice.wav; mv timing2.json timing.json
    $PY audio.py                                  # music, effects and voice: mix.wav
    $FFMPEG -y -loglevel error -i mix.wav -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 a/final.wav
  else
    $FFMPEG -y -loglevel error -i ../audio/final-mix.flac a/final.wav
  fi
  python3 srt.py; cp nash.srt ../nash-equilibrium.srt   # captions, from timing.json
fi

# The pieces are those of the original: the first 436 frames in four parts, then steps of 436. 7238 frames in all.
pieces(){ for i in 0 109 218 327; do echo $i $((i+109)); done; for i in $(seq 436 436 7237); do e=$((i+436)); [ $e -gt 7238 ] && e=7238; echo $i $e; done; }

if want render; then
  pieces | xargs -P"$JOBS" -L1 sh -c 'f=seg/$(printf %05d $0).mp4; [ -f $f ] || { node render.mjs vid $0 $1 $f.part.mp4 && mv $f.part.mp4 $f; }'   # finished pieces are kept, so a stopped run can go on
fi

if want encode; then
  head4(){ for i in 00000 00109 00218 00327; do echo "file '$i.mp4'"; done; }
  mkdir -p seg/join; head4 > seg/head.txt; $FFMPEG -y -loglevel error -f concat -safe 0 -i seg/head.txt -c copy seg/join/00000.mp4
  { echo "file 'join/00000.mp4'"; for i in $(seq 436 436 7237); do printf "file '%05d.mp4'\n" $i; done; } > seg/list.txt
  $FFMPEG -y -loglevel error -f concat -safe 0 -i seg/list.txt -i a/final.wav -c:v libx264 -preset fast -crf 21 -maxrate 10M -bufsize 20M -threads 6 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart ../nash-equilibrium.mp4
fi
