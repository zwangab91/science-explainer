#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh       also solves the waves again, records the narration again and rebuilds the sound
#   STEP=render bash build.sh    runs one step only: simulate, sound, render or encode
#   CHROME=/path/to/chrome-headless-shell    uses another browser
# Result: quantum-tunnelling.mp4 and quantum-tunnelling.srt in this folder. The drawn frames need about 2 GB in src/r.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export PATH="$ROOT/node/bin:$PATH" CHROME="${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}" FONTCONFIG_FILE="$ROOT/fonts/fonts.conf"
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p a r
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want simulate && [ -n "$REMAKE" ]; then
  (cd phys && "$PY" sim.py)     # the solved waves: web/wall.bin, stat.bin, alpha.bin, proton.bin, sim.json
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" tts.py                # narration from script.json: a/vo.wav, and the time of every line: web/timeline.json
    "$PY" audio.py              # music, effects and voice: a/mix0.wav
    ffmpeg -y -loglevel error -i a/mix0.wav -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 a/mix.wav
  else
    ffmpeg -y -loglevel error -i ../audio/final-mix.flac a/mix.wav
  fi
  python3 srt.py; cp sub.srt ../quantum-tunnelling.srt     # captions, from web/timeline.json
fi

if want render; then
  # 6894 frames, four workers taking every fourth frame. Frames that exist are skipped, so a stopped run can go on
  # (after 9.3 s, delete src/r and start again instead: the later Sun shot keeps the turn the Sun had at the end of the first one).
  p=(); for k in 0 1 2 3; do node web/render.mjs out=r fps=30 start=0 end=229.8 n=4 k=$k & p+=($!); done; for q in "${p[@]}"; do wait $q; done
  node web/render.mjs out=r frames=4836,4837        # drawn by a freshly started browser in the published film (see BUILD.md)
fi

if want encode; then
  ffmpeg -y -loglevel error -framerate 30 -i r/%06d.jpg -i a/mix.wav -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709" -c:a aac -b:a 256k -shortest -movflags +faststart a/film.mp4
  # The published film's own compressed sound replaces the new one, because another build of ffmpeg can compress it a hair differently.
  if [ -n "$REMAKE" ] || [ ! -f ../audio/film-sound.m4a ]; then cp a/film.mp4 ../quantum-tunnelling.mp4
  else ffmpeg -y -loglevel error -i a/film.mp4 -i ../audio/film-sound.m4a -map 0:v -map 1:a -c copy -movflags +faststart ../quantum-tunnelling.mp4; fi
fi
