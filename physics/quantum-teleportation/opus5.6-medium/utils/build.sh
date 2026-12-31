#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh      also remakes the people's textures, records the narration and rebuilds the sound
#   STEP=render bash build.sh   runs one step only: prepare, sound, render or encode
#   WORKERS=8                   browsers drawing at once (default 4)
#   CHROME=/path/to/shell       uses another browser
# Result: "Quantum Teleportation.mp4" and "Quantum Teleportation.srt" in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ -x node/bin/node ] && export PATH=$ROOT/node/bin:$PATH
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; WORKERS=${WORKERS:-4}
cd src; mkdir -p out fr
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want prepare; then
  G=web/node_modules/three-globe/example
  cp $G/img/earth-blue-marble.jpg $G/img/earth-night.jpg $G/img/earth-water.png $G/img/night-sky.png web/tex/
  "$PY" clouds.py $G/clouds/clouds.png web/tex/clouds.png
  if [ -n "$REMAKE" ]; then "$PY" people.py; fi   # skin, hair and clothes: web/a (needs the network)
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" tts.py      # narration: out/vo.wav, and the time of every line: web/timeline.json
    "$PY" audio.py    # music, effects, voice and limiter: out/mix.wav
  fi
  python3 srt.py; cp out/film.srt "../Quantum Teleportation.srt"
fi

if want render; then
  # Frames already in src/fr are kept, so a stopped run carries on. Delete src/fr to draw everything again.
  run(){ local p=() k q; for ((k=0;k<WORKERS;k++)); do node web/render.mjs out=fr w=1920 fps=24 "$@" n=$WORKERS k=$k & p+=($!); done; for q in "${p[@]}"; do wait $q; done; }
  # Five frames of the film were replaced after the first drawing, at a slightly lower JPEG quality. They come first, so the main run keeps them.
  node web/render.mjs out=fr w=1920 fps=24 frames=3280,3327,3339,5338,5645 q=.9
  run start=0 end=239.7
fi

if want encode; then
  # The recorded sound is joined as it is. Only a remade sound is compressed again, with the command used for the film.
  if [ -n "$REMAKE" ]; then A=(-i out/mix.wav); C=(-c:a aac -b:a 256k -aac_coder twoloop); else A=(-i ../audio/final-mix.m4a); C=(-c:a copy); fi
  # No -threads here on purpose: x264 picked 6 by itself on 4 cores, and writing "-threads 6" gives a different file.
  ffmpeg -y -nostats -loglevel error -framerate 24 -i fr/%06d.jpg "${A[@]}" -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf "scale=out_color_matrix=bt709:out_range=tv" "${C[@]}" -movflags +faststart "../Quantum Teleportation.mp4"
fi
