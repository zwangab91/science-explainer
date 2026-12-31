#!/bin/bash
# Makes the film: bash setup.sh, then bash build.sh. Result: false-positives.mp4 and .srt in this folder.
#   REMAKE=1            records the narration again and rebuilds the sound mix
#   REMAKE_PICTURES=1   renders the six Blender pictures again (needs: venv/bin/pip install bpy==5.3.1; Python 3.13)
#   REMAKE_PEOPLE=/path/to/Microsoft-Rocketbox   poses the people again from a checkout of that repository
#   STEP=sound|render|encode   one step only     WORKERS=4     CHROME=/path/to/browser
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}; PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }
cd src; mkdir -p out fr m
if [ -n "${REMAKE_PEOPLE:-}" ]; then "$PY" conv.py "$REMAKE_PEOPLE"; node web/bake.mjs; fi
if [ -n "${REMAKE_PICTURES:-}" ]; then mkdir -p bl/o bl/log; "$PY" bl/test.py q=.75 s=40 t=4; for w in wide fire macro led; do "$PY" bl/kitchen.py q=.9 s=48 t=4 w=$w; done; fi
if want sound; then
  if [ -n "${REMAKE:-}" ]; then "$PY" script.py; "$PY" tts.py; (cd web && node render.mjs out=../out/x shots=1 list=14); "$PY" audio.py
  else ffmpeg -y -loglevel error -i ../audio/final-mix.flac -c:a pcm_s24le out/mix.wav; fi
  "$PY" srt.py; cp out/film.srt ../false-positives.srt
fi
if want render; then bash rend.sh 0 230.2 "${WORKERS:-4}"; fi
if want encode; then bash enc.sh "$ROOT/false-positives.mp4"; fi
