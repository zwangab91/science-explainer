#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also records the narration again and rebuilds the sound mix
#   STEP=render ./build.sh    runs one step only: sound, render or encode
#   CHROME=/path/to/chrome-headless-shell    uses another browser
# Result: photoelectric-effect.mp4 and photoelectric-effect.srt in this folder. The drawn frames need about 5 GB in src/r.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ -x "$ROOT/node/bin/node" ] && export PATH="$ROOT/node/bin:$PATH"
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
FRAMES=7287   # 242.9 s at 30 frames a second
cd src; mkdir -p a r
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" tts.py            # narration from script.json: a/vo.wav, and the time of every line: timeline.json
    "$PY" audio.py          # music, effects and voice: a/mix.wav
  else
    ffmpeg -y -loglevel error -i ../audio/final-mix.flac a/mix.wav
  fi
  python3 srt.py; cp sub.srt ../photoelectric-effect.srt    # captions, from timeline.json
fi

if want render; then
  # Four workers, each taking every fourth frame. Frames that exist are skipped, so a stopped run can go on.
  p=(); for k in 0 1 2 3; do node render.mjs out=r start=0 end=$FRAMES n=4 k=$k & p+=($!); done; for q in "${p[@]}"; do wait $q; done
fi

if want encode; then
  # The published film's own compressed sound is reused, because another build of ffmpeg can compress it a hair differently.
  snd=(-i ../audio/film-sound.m4a -c:a copy)
  if [ -n "$REMAKE" ] || [ ! -f ../audio/film-sound.m4a ]; then snd=(-i a/mix.wav -af loudnorm=I=-14.5:TP=-1.2:LRA=11 -ar 48000 -c:a aac -b:a 256k); fi
  ffmpeg -y -loglevel error -filter_threads 5 -framerate 30 -i r/%06d.jpg "${snd[@]}" -c:v libx264 -preset medium -crf 21 -x264-params threads=6 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf "scale=out_color_matrix=bt709:out_range=tv" -shortest -movflags +faststart -metadata title="The Photoelectric Effect" ../photoelectric-effect.mp4
fi
