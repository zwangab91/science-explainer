#!/bin/bash
# Makes the film from start to finish: bash build.sh       (run setup.sh first)
#   REMAKE=1     also repeats the calculations, records the narration again and rebuilds the sound (otherwise the saved results are used)
#   STEP=...     runs one step only: simulate, sound, render or encode
#   WORKERS=4    how many 5-second parts are drawn at once
# Result: quantum-hall-effect.mp4 and quantum-hall-effect.srt in this folder. Finished parts are kept, so a stopped build can go on.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p cache audio seg
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then
  if [ -n "$REMAKE" ]; then
    rm -f cache/v_*.npy
    "$PY" vo.py                          # narration: audio/vo.wav, and the start of every sentence: cues.json
    "$PY" audio.py                       # music, effects and voice: audio/mix.wav
  fi
  "$PY" srt.py; cp film.srt ../quantum-hall-effect.srt    # captions, from cues.json
fi

if want simulate; then
  if [ -n "$REMAKE" ]; then
    "$PY" wave.py 0 22 & a=$!            # electron wave in an ordinary strip with two flaws
    "$PY" wave.py B 56 & b=$!            # electron wave in a strong field, three flaws on the edge
    "$PY" wave2.py C 46 & c=$!           # the same field, no flaws
    "$PY" lanes.py & d=$!                # shapes, places and speeds of the three edge lanes
    wait $a; wait $b; wait $c; wait $d
    "$PY" land.py                        # the hills and hollows of the flawed chip
    "$PY" stair.py                       # the staircase, averaged over 400 flawed chips
    rm -f cache/flow_*.npy; "$PY" flows.py   # electrons drifting along the hills (needs cues.json and land.py)
  else cp ../data/* cache/; fi
fi

if want render; then
  # 24 frames per second, in parts of 120 frames, each drawn by its own process
  N=$("$PY" -c "import json;print(int(json.load(open('cues.json'))['dur']*24))")
  seq 0 $(((N-1)/120)) | LP_NUM_THREADS=1 xargs -P"${WORKERS:-4}" -I{} "$PY" seg.py {} "$N"
fi

if want encode; then NEWSOUND=$REMAKE "$PY" finish.py; mv final.mp4 ../quantum-hall-effect.mp4; fi   # joins the parts, adds the sound, encodes
