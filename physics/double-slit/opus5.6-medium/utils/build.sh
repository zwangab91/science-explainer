#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run bash setup.sh first)
#   REMAKE=1 bash build.sh        also records the narration again
#   STEP=prepare bash build.sh    runs one step only: prepare, voice, sound, render or encode
#   MIX=recorded                  uses the stored sound mix (audio/final-mix.flac) instead of calculating it
#   SEGS="0 45 127"               draws only these 2-second pieces, and joins only them into trial.mp4
#   WORKERS=4                     how many pieces are drawn at once (default: number of cores)
# Result: the-double-slit.mp4 and the-double-slit.srt in this folder. Finished pieces in seg/ are kept, so a stopped build can go on.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
PY=${PY:-$PWD/venv/bin/python}; STEP=${STEP:-all}; mkdir -p cache vo seg
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want prepare; then
  # The electron wave through two slits (b) and through one slit (u), then the water wave.
  p=(); for m in b u; do OMP_NUM_THREADS=2 "$PY" src/tdse.py "$m" .004 1 & p+=($!); done
  for q in "${p[@]}"; do wait "$q"; done
  "$PY" src/water.py
fi

if want voice; then
  if [ -n "${REMAKE:-}" ]; then "$PY" src/tts.py                 # vo/all.wav and vo/cues.json
  else ffmpeg -y -loglevel error -i audio/narration.flac vo/all.wav; cp src/cues.json vo/cues.json; fi
fi

if want sound; then
  if [ "${MIX:-}" = recorded ]; then ffmpeg -y -loglevel error -i audio/final-mix.flac -c:a pcm_f32le cache/mix.wav
  else "$PY" src/audio.py; fi                                    # cache/mix.wav
  "$PY" src/srt.py                                               # the-double-slit.srt
fi

if want render; then "$PY" src/render.py ${SEGS:-}; fi           # seg/000.mp4 to seg/127.mp4

if want encode; then PIECES="${SEGS:-}" "$PY" src/finish.py; fi  # the-double-slit.mp4
