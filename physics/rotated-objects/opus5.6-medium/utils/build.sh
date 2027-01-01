#!/bin/bash
# Makes the film from start to finish: bash build.sh      (run setup.sh first)
#   REMAKE=1 bash build.sh     also remakes the narration and the sound mix (needs setup.sh without NO_VOICE=1)
#   STEP=sound|render|encode   runs one step only.   WORKERS=4  pieces drawn at the same time
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
export GALLIUM_OVERRIDE_CPU_CAPS=${GALLIUM_OVERRIDE_CPU_CAPS-avx}
cd src; mkdir -p cache audio seg
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }
if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" vo.py; "$PY" audio.py
    ffmpeg -y -loglevel error -i audio/mix.wav -af "volume=4.1dB,aresample=192000,alimiter=limit=0.80:attack=3:release=60:level=false,aresample=48000" -c:a pcm_s24le audio/final.wav
    ffmpeg -y -loglevel error -i audio/final.wav -c:a aac -b:a 256k audio/final.m4a
  else cp ../audio/final-mix.m4a audio/final.m4a; fi
  "$PY" srt.py ../film.srt
fi
if want render; then
  LP_NUM_THREADS=1 "$PY" -c "import lab;lab.slices()"
  N=$("$PY" -c "import json;print(int(json.load(open('cues.json'))['dur']*24))")
  seq 0 $(((N-1)/240)) | LP_NUM_THREADS=1 xargs -P"${WORKERS:-4}" -I{} "$PY" seg.py {} "$N"
fi
if want encode; then
  for f in seg/[0-9]*.mp4; do echo "file '$f'"; done > pieces.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i pieces.txt -i audio/final.m4a -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -threads 4 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -metadata title="Why Fast Objects Look Rotated" -movflags +faststart ../film.mp4
fi
