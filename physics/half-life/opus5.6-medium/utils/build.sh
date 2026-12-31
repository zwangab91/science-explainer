#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh       also draws the Blender pictures again, records the narration again and calculates the sound again
#   STEP=render bash build.sh    runs one step only: prepare, plates, voice, sound, render or encode (plates and voice need REMAKE=1)
#   JOBS=8                       pieces drawn at the same time (4 if left out)
#   PIECES="8 34" STEP=render    draws only these 2-second pieces (0 to 117). Finished pieces in src/seg are never drawn twice.
# Result: half-life.mp4 and half-life.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p a audio cache seg out
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want prepare; then
  cp ../data/earth/earth-day.jpg ../data/earth/earth-water.png a/
  cp ../data/plates/*.json a/; "$PY" plates.py unpack ../data/plates     # the Blender pictures as used in the film
fi

if want plates && [ -n "$REMAKE" ]; then
  # Eight light and scenery pictures. q = size, s = samples per pixel, t = threads. Two run side by side.
  (cd bl
   "$PY" draw.py                                   # the charcoal horse: horse.png
   "$PY" cave.py cam=w q=.86 s=72 t=2 & a=$!       # cave wall: cave_w_amb, cave_w_t1, cave_w_t2
   "$PY" tree.py q=.82 s=80 t=2; wait $a           # tree with and without leaves: tree_live, tree_bare, tree.json
   "$PY" uran.py q=.84 s=64 t=2 & a=$!             # uranium cube and pencil: uran, uran.json
   "$PY" cave.py cam=c q=.84 s=36 t=2; wait $a)    # close view of the burnt stick: cave_c_amb, cave_c_t1, stick.json
fi

if want voice && [ -n "$REMAKE" ]; then
  rm -f cache/v_*.npy; "$PY" vo.py                  # audio/vo.wav and the line times, cues.json
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    [ -f audio/vo.wav ] || ffmpeg -y -loglevel error -i ../audio/narration.flac -c:a pcm_s16le audio/vo.wav
    LP_NUM_THREADS=1 "$PY" times.py                 # the decay moments seen on screen: film_times.py
    "$PY" audio.py                                  # music, effects and voice: audio/mix.wav
  fi
  "$PY" srt.py; cp out/film.srt ../half-life.srt
fi

if want render; then
  export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PY
  N=$("$PY" -c "import json;print(int(json.load(open('cues.json'))['dur']*24))")   # 5645 frames, 24 a second
  printf '%s\n' ${PIECES:-$(seq 0 $(((N-1)/48)))} | xargs -P"${JOBS:-4}" -I{} sh -c '"$PY" seg.py {} '$N' || { echo "piece {} failed" >&2; exit 1; }'
fi

if want encode; then
  for i in $(seq 0 117); do printf "file 'seg/%03d.mp4'\n" $i; done > cat.txt
  ffmpeg -v error -y -f concat -safe 0 -i cat.txt -c copy v.mp4
  # The final sound: the published one, or, with REMAKE=1, the new mix 4.6 dB louder and limited
  if [ -n "$REMAKE" ]; then A=(-i audio/mix.wav -af "volume=4.6dB,alimiter=limit=0.82:level=false,aresample=48000" -c:a aac -aac_coder fast -b:a 256k -shortest)
  else A=(-i ../audio/final-mix.m4a -map 0:v -map 1:a -c:a copy); fi
  ffmpeg -v error -y -i v.mp4 "${A[@]}" -c:v libx264 -preset medium -crf 17.5 -maxrate 13M -bufsize 26M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart ../half-life.mp4
fi
