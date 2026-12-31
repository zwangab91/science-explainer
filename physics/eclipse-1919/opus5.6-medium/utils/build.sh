#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh     also recalculates the sky and shadow data, records the narration again and rebuilds the sound mix
#   STEP="sound" ./build.sh   runs one step only: data, sound, render or encode
#   CHROME=/path/to/chrome-headless-shell   uses another browser
# Result: eclipse-1919.mp4 and eclipse-1919.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME="${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}" FONTCONFIG_FILE="$ROOT/fonts/fonts.conf"
PY="${PY:-$ROOT/venv/bin/python}"; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p out frames
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want data && [ -n "$REMAKE" ]; then
  "$PY" stars1919.py     # stars near the Sun: web/stars1919.json
  "$PY" phys.py          # bending of light, seven stars, shadow track: web/sobral.json, web/seven.json, web/path.json
  "$PY" stars.py         # the whole star field: web/field.json
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" tts.py         # narration: out/vo.wav, and the line timings web/timeline.json
    "$PY" mix.py         # music, effects and voice: out/mix.wav
    ffmpeg -y -loglevel error -i out/mix.wav -af "loudnorm=I=-14.5:TP=-1.8:LRA=7" -ar 48000 out/final.wav
  else
    ffmpeg -y -loglevel error -i ../audio/final-mix.flac out/final.wav
  fi
  python3 srt.py; sed -i 's/Principe/Príncipe/' out/ecl.srt   # the voice script has no accent, the captions do
  cp out/ecl.srt ../eclipse-1919.srt   # captions, from web/timeline.json
fi

if want render; then
  # Each stretch is drawn with the state of the code that made it (A, B or C, see BUILD.md), by four browsers at once.
  while read -r ver from to; do
    p=(); for k in 0 1 2 3; do node web/render.mjs out=frames ver=$ver fps=24 from=$from to=$to n=4 k=$k & p+=($!); done; for q in "${p[@]}"; do wait $q; done
  done < segments.txt
fi

if want encode; then
  ffmpeg -y -loglevel error -framerate 24 -i frames/%06d.jpg -i out/final.wav -c:v libx264 -preset faster -crf 18 -pix_fmt yuv420p -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -aac_coder fast -movflags +faststart -shortest ../eclipse-1919.mp4
fi
