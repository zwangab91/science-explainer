#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run bash setup.sh first)
#   REMAKE=1 bash build.sh   also draws the backgrounds in Blender, records the narration and makes the sound again
#   STEP=render bash build.sh   runs one step only: check, plates, voice, sound, captions, render or encode
#   WORKERS=4   how many frames are drawn at once (one processor core each)
# Result: least-action.mp4 and captions.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
PY=${PY:-$PWD/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
mkdir -p work/vo work/seg plates
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want check; then "$PY" src/phys.py; fi            # calculates the physics and prints the checks

if want plates; then
  for k in fish pond mirror; do
    if [ -n "$REMAKE" ] || [ ! -f plates/$k.exr ]; then "$PY" src/bpond.py $k; [ $k != pond ] || rm -f work/pond.npz; fi
  done
fi

if want voice; then
  if [ -n "$REMAKE" ]; then (cd src && "$PY" tts.py af_heart 0.95)     # work/vo/*.wav, and the line times src/tl.json
  else "$PY" src/lines.py; fi                                          # the recorded lines, from audio/narration.flac
fi

if want sound && [ -n "$REMAKE" ]; then
  "$PY" src/audio.py                                                   # music, effects and voice: work/mix.wav
  ffmpeg -y -loglevel error -i work/mix.wav -af "loudnorm=I=-14.5:TP=-1.2:LRA=9" -ar 48000 work/norm.wav
fi

if want captions; then "$PY" src/srt.py; fi                            # captions.srt

if want render; then
  rm -f work/seg/*.lock work/seg/*.tmp                                 # left over if an earlier run was stopped
  "$PY" -c "import sys; sys.path.insert(0,'src'); import s_pond"       # prepares work/pond.npz once, before the workers start
  p=(); for i in $(seq ${WORKERS:-4}); do "$PY" src/rend.py & p+=($!); done; for q in "${p[@]}"; do wait $q; done
fi

if want encode; then
  n=$(ls work/seg/*.mp4 | wc -l); [ "$n" = 117 ] || { echo "only $n of 117 pieces are drawn: run STEP=render bash build.sh"; exit 1; }
  (cd work && printf "file '%s'\n" seg/*.mp4 > list.txt)
  if [ -n "$REMAKE" ]; then a=(-i work/norm.wav) c=(-c:a aac -b:a 256k); else a=(-i audio/final-mix.m4a) c=(-c:a copy); fi
  ffmpeg -y -loglevel error -f concat -safe 0 -i work/list.txt "${a[@]}" -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 20 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 "${c[@]}" -movflags +faststart -shortest least-action.mp4
fi
