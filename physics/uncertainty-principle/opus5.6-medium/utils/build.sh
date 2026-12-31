#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1     also redo the physics tables, the narration and the sound, instead of using the saved ones
#   STEP=physics|sound|render|encode    one step only
#   JOBS=4       how many pieces to draw at once
# Result: uncertainty-principle.mp4 and uncertainty-principle.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
PY=${PY:-venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; JOBS=${JOBS:-4}
mkdir -p seg cache out
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want physics; then
  if [ -n "$REMAKE" ] || [ ! -f cache/laser.npz ]; then $PY src/phys.py laser atom c70 slitmodel numbers; fi
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    rm -f cache/v_*.npy
    $PY src/vo.py > out/vo.log             # narration: audio/vo.wav and the sentence times, cues.json
    $PY src/audio.py                       # music, effects, test tones and voice: audio/mix.wav
    ffmpeg -y -v error -i audio/mix.wav -af "volume=4.2dB,alimiter=limit=0.84:level=false:attack=2:release=60" -ar 48000 -c:a aac -b:a 256k out/sound.m4a
  else
    cp audio/film-sound.m4a out/sound.m4a  # the published film's own compressed sound
  fi
  $PY src/srt.py uncertainty-principle.srt
fi

if want render; then
  # 30 frames a second, in 33 pieces of 240 frames (8 seconds)
  N=$($PY -c "import json;print(int(json.load(open('cues.json'))['dur']*30))")
  rm -f seg/t*.mp4
  seq 0 $(((N-1)/240)) | xargs -P"$JOBS" -I{} env LP_NUM_THREADS=1 "$PY" src/seg.py {} "$N"      # finished pieces are kept, so an interrupted run can go on
fi

if want encode; then
  for f in seg/[0-9]*.mp4; do echo "file '../$f'"; done > out/pieces.txt
  ffmpeg -y -v error -f concat -safe 0 -i out/pieces.txt -i out/sound.m4a -map 0:v -map 1:a -c:v libx264 -preset fast -crf 20 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart -metadata title="The Uncertainty Principle" uncertainty-principle.mp4
fi
