#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also redoes the landscape, the calculated particle data, the narration and the sound mix
#   STEP="sound" ./build.sh   runs one step only: data (needs REMAKE=1), sound, render or encode
#   CHROME=/path/to/chrome-headless-shell   uses another browser
# Result: neutrino.mp4 and neutrino.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ -d node ] && export PATH="$ROOT/node/bin:$PATH"
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p out fr
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want data && [ -n "$REMAKE" ]; then
  [ -f data/dem2k.bin ] || "$PY" dem.py      # real elevation data for Mount Washington (downloads 121 map tiles)
  "$PY" bake.py                              # paints and lights the landscape: app/tex/terrain.jpg, app/tex/h513.bin
  (cd phys && "$PY" mc.py)                   # electron tracks (el.json) and the neutrino picture of the Sun (sun.bin)
  (cd phys && "$PY" physics.py > results.txt)   # every number in the film
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" voice.py                           # narration: out/vo.wav, and the line timings app/timeline.json
    "$PY" audio.py                           # music, effects and voice: out/mix.wav
  fi
  "$PY" srt.py; cp out/film.srt ../neutrino.srt   # captions, from app/timeline.json
fi

if want render; then
  # 7,104 frames, drawn by four browsers at once, each taking every fourth frame. Stops and restarts pick up where they left off.
  p=(); for k in 0 1 2 3; do node app/render.mjs out=fr w=1920 fps=30 start=0 end=236.8 n=4 k=$k & p+=($!); done; for q in "${p[@]}"; do wait "$q"; done
  [ "$(ls fr | grep -c '^[0-9]*\.jpg$')" = 7104 ] || { echo "frames are missing in src/fr"; exit 1; }
fi

if want encode; then
  if [ -n "$REMAKE" ]; then
    SOUND=(-i out/mix.wav); AUDIO=(-af "acompressor=threshold=-20dB:ratio=2:attack=15:release=250:makeup=1,volume=7.4dB,alimiter=limit=0.80:attack=3:release=80:level=disabled" -c:a aac -aac_coder fast -b:a 256k -ar 48000)
  else
    SOUND=(-i ../audio/final-mix.m4a); AUDIO=(-c:a copy)   # the published sound, already compressed
  fi
  ffmpeg -y -v error -framerate 30 -i fr/%06d.jpg "${SOUND[@]}" -i out/film.srt -map 0:v -map 1:a -map 2:s -c:v libx264 -preset veryfast -crf 18 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 "${AUDIO[@]}" -c:s mov_text -metadata:s:s:0 language=eng -metadata title="What If You Were a Neutrino?" -movflags +faststart ../neutrino.mp4
fi
