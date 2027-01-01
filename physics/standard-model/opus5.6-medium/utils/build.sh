#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh        also records the narration again, rebuilds the sound mix, and packs the atomic nuclei again
#                                 (needs setup.sh to have run without NO_VOICE=1)
#   STEP=data bash build.sh       runs one step only: data, sound, render or encode
#   WORKERS=4                     pieces drawn at the same time
# Result: standard-model.mp4 and standard-model.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; WORKERS=${WORKERS:-4}
export MESA_SHADER_CACHE_DISABLE=true
cd src; mkdir -p cache audio seg
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want data; then
  "$PY" tex.py                               # walnut, velvet with brass plates, lid with the title: cache/{wood,top,lid}.npy
  # Positions of the balls in the nuclei and in the heap of electrons. If they are not there, the film code calculates them.
  if [ -n "$REMAKE" ]; then rm -f cache/pack*.npy; else cp ../data/pack*.npy cache/; fi
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    rm -f cache/v_*.npy
    "$PY" vo.py                              # narration: audio/vo.wav, and the time of every sentence: cues.json
    "$PY" -c "import film,json;json.dump({k:float(v) for k,v in film.LAND.items()},open('land.json','w'))"   # moment each marble lands
    "$PY" audio.py                           # music, effects and voice: audio/mix.wav
    ffmpeg -y -loglevel error -i audio/mix.wav -af "volume=3.7dB,alimiter=limit=0.72:level=disabled" -ar 48000 audio/fin.wav
  else ffmpeg -y -loglevel error -i ../audio/final-mix.flac audio/fin.wav; fi
  "$PY" srt.py; cp film.srt ../standard-model.srt      # captions, from cues.json
fi

if want render; then
  # 5,997 frames in 63 pieces of 4 seconds. A finished piece is kept, so a stopped run can go on. Delete src/seg/ to draw again.
  p=(); for w in $(seq 0 $((WORKERS-1))); do LP_NUM_THREADS=1 "$PY" seg.py $(seq "$w" "$WORKERS" 62) & p+=($!); done
  for q in "${p[@]}"; do wait "$q"; done
fi

if want encode; then
  for k in $(seq -f %03g 0 62); do echo "file 'seg/$k.mp4'"; done > list.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy cut.mp4
  # The published film's own compressed sound is reused, because another build of ffmpeg can compress it a hair differently.
  snd=../audio/film-sound.m4a; ac="-c:a copy"; if [ -n "$REMAKE" ] || [ ! -f $snd ]; then snd=audio/fin.wav; ac="-c:a aac -b:a 256k"; fi
  ffmpeg -y -loglevel error -i cut.mp4 -i $snd -i film.srt -map 0:v -map 1:a -map 2:s -c:v libx264 -preset medium -b:v 9M -maxrate 14M -bufsize 20M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 $ac -c:s mov_text -metadata:s:s:0 language=eng -metadata title="The Standard Model" -movflags +faststart ../standard-model.mp4
fi
