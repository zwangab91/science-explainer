#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh         also models the cat, records the narration and builds the sound again
#   STEP="sound" ./build.sh     runs one step only: cat (needs REMAKE=1), sound, render or encode
#   CHROME=/path/to/browser     uses another headless Chrome
# Result: schrodingers-cat.mp4 and schrodingers-cat.srt in this folder. Stop and restart at will: finished pictures are kept.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ -d node/bin ] && export PATH="$ROOT/node/bin:$PATH"
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p out web/a
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }
all(){ for q in "$@"; do wait "$q"; done; }

if want cat && [ -n "$REMAKE" ]; then          # the cat's body and fur: web/a/*.bin
  p=(); for i in head sit lie; do (cd cat && "$PY" cat.py $i) & p+=($!); done; all "${p[@]}"
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" tts.py                               # narration: out/vo.wav, and the line timings web/timeline.json
    "$PY" audio.py                             # music, effects and voice: out/mix.wav
    ffmpeg -y -loglevel error -i out/mix.wav -af "volume=5.6dB,alimiter=limit=0.84:attack=4:release=60:level=0" out/final.wav
  else
    ffmpeg -y -loglevel error -i ../audio/final-mix.flac out/final.wav
  fi
  "$PY" srt.py; cp out/cat.srt ../schrodingers-cat.srt   # captions, from web/timeline.json
fi

if want render; then                           # 4,620 pictures by four browsers, each drawing every fourth one
  p=(); for k in 0 1 2 3; do (cd web && node render.mjs out=../frames w=1920 fps=24 start=0 end=192.5 n=4 k=$k) & p+=($!); done; all "${p[@]}"
fi

if want encode; then
  # The published film's own compressed sound is reused, because another build of ffmpeg can compress it a hair differently.
  snd=../audio/film-sound.m4a
  if [ -n "$REMAKE" ] || [ ! -f $snd ]; then snd=out/film-sound.m4a; ffmpeg -y -loglevel error -i out/final.wav -c:a aac -aac_coder fast -b:a 256k $snd; fi
  ffmpeg -y -loglevel error -framerate 24 -i frames/%06d.jpg -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709:out_range=tv out/picture.mp4
  ffmpeg -y -loglevel error -i out/picture.mp4 -i $snd -map 0:v -map 1:a -c copy -movflags +faststart -metadata title="Schrödinger's Cat" ../schrodingers-cat.mp4
fi
