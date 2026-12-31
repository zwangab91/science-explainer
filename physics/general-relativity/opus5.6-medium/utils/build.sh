#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also records the narration again and rebuilds the sound mix
#   STEP=render ./build.sh    runs one step only: sound, render or encode
#   CHROME=/path/to/chrome-headless-shell    uses another browser
# Result: general-relativity.mp4 and general-relativity.srt in this folder. The drawn frames need 3.5 GB in src/r.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p a r/f r/label r/all
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" tts.py            # narration from script.json: a/vo.wav, and the time of every line: timeline.json
    "$PY" tts2.py           # two lines that were reworded later, set into the same places
    "$PY" audio.py          # music, effects and voice: a/mix.wav
  else
    ffmpeg -y -loglevel error -i ../audio/final-mix.flac a/mix.wav
  fi
  python3 srt.py; cp sub.srt ../general-relativity.srt      # captions, from timeline.json
  # loudness (-15 LUFS) and AAC
  ffmpeg -y -loglevel error -i a/mix.wav -af "loudnorm=I=-15:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 256k -t 238.5 a/final.m4a
fi

if want render; then
  # 5724 frames, four workers taking every fourth frame. Frames that exist are skipped, so a stopped run can go on.
  p=(); for k in 0 1 2 3; do node render.mjs out=r/f start=0 end=5724 n=4 k=$k & p+=($!); done; for q in "${p[@]}"; do wait $q; done
  "$PY" label.py r/f r/label                                  # one caption on a dark pill, frames 1600 to 2032
  find r/f -name '*.jpg' -exec ln -f -t r/all {} +; find r/label -name '*.jpg' -exec ln -f -t r/all {} +
fi

if want encode; then
  ffmpeg -y -loglevel error -framerate 24 -start_number 0 -i r/all/%06d.jpg -i a/final.m4a -map 0:v -map 1:a -c:a copy -c:v libx264 -preset faster -crf 20 -maxrate 10M -bufsize 20M -vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -t 238.5 ../general-relativity.mp4
fi
