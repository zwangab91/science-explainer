#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh       also records the voice and mixes the sound again (otherwise the saved ones are used)
#   BLENDER=1 bash build.sh      also draws the 77 photoreal pictures again (needs BLENDER=1 bash setup.sh; about 25 minutes)
#   STEP=prepare bash build.sh   runs one step only: prepare, render or encode
#   WORKERS=4                    how many pieces to draw at once
# Result: "Why Is There Something.mp4" and "Why Is There Something.srt" in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; BLENDER=${BLENDER:-}; WORKERS=${WORKERS:-4}
export MODELS=${MODELS:-$ROOT/models}; NAME="Why Is There Something"; FRAMES=7250
cd src; mkdir -p audio seg cache
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want prepare; then
  if [ -n "$BLENDER" ]; then bash plates/render.sh "$PY"; (cd plates && "$PY" conv.py)     # Blender pictures -> plates/np
  else (cd plates && "$PY" pack.py unpack); fi                                             # the original ones
  # two shots from the film "What If You Were a Neutrino?": Earth in a stream of neutrinos, and the Super-Kamiokande tank
  mkdir -p clips/earth clips/tank
  ffmpeg -v error -y -ss 2 -i clips/earth.mp4 -t 8.2 -q:v 2 clips/earth/%04d.jpg
  ffmpeg -v error -y -ss 1.933333 -i clips/tank.mp4 -t 14 -q:v 2 clips/tank/%04d.jpg
  if [ -n "$REMAKE" ]; then
    "$PY" vo.py                        # voice: audio/vo.wav, and the time of every sentence: cues.json
    "$PY" audio.py                     # music, effects and voice: audio/mix.wav
  fi
  "$PY" srt.py; cp "$NAME.srt" ..       # captions, from cues.json
fi

if want render; then                   # 31 pieces of 240 frames. Finished pieces are kept, so a stopped run can go on.
  rm -f seg/t*.mp4
  seq 0 30 | LP_NUM_THREADS=1 xargs -P"$WORKERS" -I{} "$PY" seg.py {} $FRAMES
fi

if want encode; then
  for k in $(seq -f %03g 0 30); do echo "file 'seg/$k.mp4'"; done > list.txt
  # -threads 6 is what x264 chose by itself on the 4-core machine that made the film
  ffmpeg -v error -y -f concat -safe 0 -i list.txt -c:v libx264 -preset medium -crf 17 -maxrate 16M -bufsize 32M -threads 6 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart v.mp4
  snd=../audio/final-mix.m4a           # the published film's own sound
  if [ -n "$REMAKE" ]; then            # or the new mix: louder, with a limiter, then AAC
    snd=a.m4a; ffmpeg -v error -y -i audio/mix.wav -af "volume=4.0dB,alimiter=limit=0.80:attack=3:release=80:level=false" -ar 48000 -c:a aac -aac_coder fast -b:a 256k $snd
  fi
  ffmpeg -v error -y -i v.mp4 -i $snd -i "../$NAME.srt" -map 0:v -map 1:a -map 2:s -c:v copy -c:a copy -c:s mov_text -metadata:s:s:0 language=eng -metadata title="Why Is There Something?" -movflags +faststart "../$NAME.mp4"
fi
