#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh      also recalculates the satellites, records the narration, rebuilds the sound and the map of New York
#   STEP=render bash build.sh   runs one step only: prepare, sound, render or encode
#   WORKERS=8                   browsers drawing at once (default 4)
#   CHROME=/path/to/shell       uses another browser
# Result: "GPS and Einstein.mp4" and "GPS and Einstein.srt" in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ -x node/bin/node ] && export PATH=$ROOT/node/bin:$PATH
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; WORKERS=${WORKERS:-4}
cd src; mkdir -p out web/tex fr
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want prepare; then
  G=web/node_modules/three-globe/example
  cp $G/clouds/clouds.png $G/img/earth-blue-marble.jpg $G/img/earth-night.jpg $G/img/earth-water.png $G/img/night-sky.png web/tex/
  cp ../textures/ny.jpg web/tex/
  if [ -n "$REMAKE" ]; then
    "$PY" phys/almanac.py                       # real orbits: phys/alm.csv and web/alm.json
    (cd phys && "$PY" sim.py | tee results.txt) # position errors: phys/wander.json and every number used in the script
    "$PY" dem.py                                # relief map of New York (needs the network): web/tex/ny.jpg
  fi
  cp phys/wander.json web/
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" tts.py                                # narration: out/vo.wav, and the time of every line: web/timeline.json
    "$PY" audio.py                              # music, effects and voice: out/mix.wav
    ffmpeg -y -nostats -loglevel error -i out/mix.wav -af "volume=5.6dB,alimiter=limit=0.78:attack=3:release=80:level=0" -ar 48000 out/master.wav
  fi
  python3 srt.py; cp out/gps.srt "../GPS and Einstein.srt"
fi

if want render; then
  # Frames already in src/fr are kept, so a stopped run carries on. Delete src/fr to draw everything again.
  # Two pieces, as the film was made: the street scene leaves a trace on the closing city scene (a few colour steps) if one browser draws both.
  for piece in "0 225.83" "225.83 245.57"; do set -- $piece
    p=(); for ((k=0;k<WORKERS;k++)); do node web/render.mjs out=fr w=1920 fps=30 start=$1 end=$2 n=$WORKERS k=$k & p+=($!); done; for q in "${p[@]}"; do wait $q; done
  done
fi

if want encode; then
  # The recorded sound is joined as it is. Only a remade sound is compressed again, with the command used for the film.
  if [ -n "$REMAKE" ]; then A=(-i out/master.wav); C=(-c:a aac -aac_coder fast -b:a 256k -shortest); else A=(-i ../audio/final-mix.m4a); C=(-c:a copy); fi
  ffmpeg -y -nostats -loglevel error -framerate 30 -i fr/%06d.jpg "${A[@]}" -c:v libx264 -threads 6 -preset medium -crf 17 -pix_fmt yuv420p "${C[@]}" -movflags +faststart "../GPS and Einstein.mp4"
fi
