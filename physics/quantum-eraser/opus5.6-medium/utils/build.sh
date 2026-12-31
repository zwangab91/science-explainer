#!/bin/bash
# Makes "The Quantum Eraser.mp4" from start to finish: bash build.sh    (run bash setup.sh first)
#   REMAKE=1 bash build.sh        also recalculates the dots, records the narration again and rebuilds the sound
#   REMAKE_DEM=1                  also downloads the elevation tiles again and remakes the islands
#   STEP=render bash build.sh     one step only: prepare, sound, render or encode
#   CHROME=/path/to/browser       uses another browser
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; [ ! -d node/bin ] || export PATH="$ROOT/node/bin:$PATH"
export CHROME="${CHROME:-$ROOT/browser/chrome-headless-shell-linux64/chrome-headless-shell}"
PY="$ROOT/venv/bin/python"; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; NAME="The Quantum Eraser"
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }
cd src; mkdir -p vo cache out seg

if want prepare; then
  if [ -n "${REMAKE_DEM:-}" ]; then "$PY" dem.py; fi                  # web/dem.bin, web/dem.json: the Canary Islands
  if [ -n "$REMAKE" ]; then "$PY" phys.py; fi                         # web/dots.json, and prints the physics checks
fi
if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" tts.py                                                      # vo/*.wav, web/cues.json: narration and its timings
    "$PY" audio.py                                                    # cache/mix.wav: music, effects and voice
    "$PY" fin.py                                                      # cache/final.wav, cache/twoloop.m4a: loudness and compression
  else cp ../audio/film-sound.m4a cache/twoloop.m4a; fi
  python3 srt.py; cp out/f.srt "$ROOT/$NAME.srt"                      # captions, from web/cues.json
fi
if want render; then                                                  # pieces of 150 frames, four browsers at once
  cd web; N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['total']*30))"); export N
  seq 0 150 $((N-1)) | xargs -P4 -I{} bash -c 'e=$(({}+150)); [ $e -gt $N ] && e=$N; f=../seg/$(printf %05d {}).mp4; [ -f $f ] || { node render.mjs vid {} $e $f.tmp.mp4 30 && mv $f.tmp.mp4 $f; }'
  cd ..
fi
if want encode; then
  for f in seg/?????.mp4; do echo "file '$f'"; done > l.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i cache/twoloop.m4a -map 0:v -map 1:a -c copy -movflags +faststart -metadata title="$NAME" out/final.mp4
  ffmpeg -y -loglevel error -i out/final.mp4 -map 0 -c:v libx264 -preset fast -crf 20 -maxrate 13M -bufsize 26M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart -metadata title="$NAME" "$ROOT/$NAME.mp4"
  ls -l "$ROOT/$NAME.mp4"
fi
