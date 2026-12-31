#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh       also records the narration again and rebuilds the sound mix
#   STEP=sound bash build.sh     runs one step only: sound, render or encode
#   CHROME=/path/to/chrome       uses another Chrome
# Result: equivalence-principle.mp4 and equivalence-principle.srt in this folder. The render step can be stopped and started again.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ -x "$ROOT/node/bin/node" ] && export PATH=$ROOT/node/bin:$PATH
export CHROME=${CHROME:-$ROOT/chrome-linux64/chrome} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p out
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" tts.py                           # narration: out/vo.wav, and the line timings web/timeline.json
    "$PY" audio.py                         # music, effects and voice: out/mix.wav
    ffmpeg -nostats -loglevel error -y -i out/mix.wav -af "volume=5dB,alimiter=limit=0.75:level=0:attack=3:release=80" -ar 48000 -c:a aac -aac_coder fast -b:a 256k out/sound.m4a
  else
    cp ../audio/final-mix.m4a out/sound.m4a
  fi
  python3 srt.py; cp out/film.srt ../equivalence-principle.srt
fi

if want render; then
  # Four browsers at once; browser k draws frames k, k+4, k+8 ... Keep four: labels follow the camera of the frame that browser drew just before.
  p=(); for k in 0 1 2 3; do (cd web && for try in 1 2 3; do node render.mjs out="$ROOT/src/out/frames" w=1920 fps=24 start=0 end=255.5 n=4 k=$k && exit 0; done; exit 1) & p+=($!); done
  for q in "${p[@]}"; do wait $q; done
  [ "$(ls out/frames/*.jpg | wc -l)" = 6132 ]
fi

if want encode; then
  ffmpeg -nostats -loglevel error -y -framerate 24 -i out/frames/%06d.jpg -i out/sound.m4a -map 0:v -map 1:a -c:v libx264 -preset medium -crf 17 -maxrate 14M -bufsize 28M -vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a copy -movflags +faststart -metadata title="The Equivalence Principle" ../equivalence-principle.mp4
fi
