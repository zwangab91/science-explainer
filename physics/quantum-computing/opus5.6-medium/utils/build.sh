#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh        also repeats the calculations, records the narration again and rebuilds the sound
#   STEP=render bash build.sh     runs one step only: prepare, sound, render or encode
#   START=100 END=102 bash build.sh   draws only these seconds (for a trial; the sound still starts at 0)
#   WORKERS=4                     how many browsers draw at once. Keep 4: it is part of the recipe (see BUILD.md)
#   CHROME=/path/to/headless-shell    uses another browser
# Result: quantum-computing.mp4 and quantum-computing.srt in this folder. Drawing can be stopped and started again.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export PATH="$ROOT/node/bin:$PATH" CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; W=${WORKERS:-4}; START=${START:-0}; END=${END:-262.9}
cd src; mkdir -p out "$ROOT/frames"
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want prepare && [ -n "$REMAKE" ]; then
  "$PY" prime.py                 # the long number behind the padlock: web/n2048.txt
  "$PY" phys.py > results.txt    # the quantum simulations: web/phys.json, and the numbers quoted in the film
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" tts.py                 # narration: out/vo.wav, and the time of every line: web/timeline.json
    "$PY" audio.py               # music, effects and voice together: out/mix.wav
    ffmpeg -loglevel error -y -i out/mix.wav -af "volume=7.4dB,alimiter=limit=0.84:level=false:attack=3:release=60" -ar 48000 out/master.wav
  fi
  "$PY" srt.py; cp out/film.srt "$ROOT/quantum-computing.srt"   # captions, from timeline.json
fi

if want render; then
  p=(); for ((k=0;k<W;k++)); do
    (for try in 1 2 3; do node web/render.mjs out="$ROOT/frames" w=1920 fps=24 start=$START end=$END n=$W k=$k && exit 0; done; exit 1) > out/render$k.log 2>&1 & p+=($!)
  done; for q in "${p[@]}"; do wait $q; done
fi

if want encode; then
  # The published film's own compressed sound is reused, because another build of ffmpeg can compress it a hair differently.
  snd=../audio/film-sound.m4a; ac="-c:a copy"
  if [ -n "$REMAKE" ] || [ ! -f $snd ]; then snd=out/master.wav; ac="-c:a aac -aac_coder fast -b:a 256k"; [ -f $snd ] || ffmpeg -loglevel error -y -i ../audio/final-mix.flac $snd; fi
  first=$(awk "BEGIN{printf \"%d\", $START*24+.5}")
  ffmpeg -loglevel error -y -framerate 24 -start_number $first -i "$ROOT/frames/%06d.jpg" -i $snd -c:v libx264 -preset veryfast -crf 16 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf "scale=out_color_matrix=bt709:out_range=tv" $ac -shortest -movflags +faststart "$ROOT/quantum-computing.mp4"
fi
echo "build step(s) finished: $STEP"
