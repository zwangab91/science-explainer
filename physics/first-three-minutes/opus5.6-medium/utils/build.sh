#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also does the physics, the particle motion, the voice and the sound again (otherwise the saved ones are used)
#   BLENDER=1 ./build.sh      also draws the three glass pictures again (needs BLENDER=1 ./setup.sh; about 15 minutes)
#   STEP=prepare ./build.sh   runs one step only: prepare, render or encode
#   WORKERS=4                 how many pieces to draw at once
# Result: "The First Three Minutes.mp4" and "The First Three Minutes.srt" in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; BLENDER=${BLENDER:-}; WORKERS=${WORKERS:-4}
export MODELS=${MODELS:-$ROOT/models}; NAME="The First Three Minutes"; FRAMES=7592
cd src; mkdir -p audio seg cache
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want prepare; then
  if [ -n "$BLENDER" ]; then                                   # output, zoom, samples, width, height, water level (cm)
    "$PY" glass/glass.py glass/wide.jpg 1 40 2560 1440 8.6      # the full glass
    "$PY" glass/glass.py glass/low.jpg 1 40 2560 1440 3.4       # the same glass, mostly drunk
    "$PY" glass/glass.py glass/x4.jpg 4 32 1920 1080 8.6        # the full glass through a lens four times as long
  fi
  if [ -n "$REMAKE" ]; then
    "$PY" vo.py                        # voice: audio/vo.wav, and the time of every sentence: cues.json
    (cd phys && "$PY" bbn.py)          # nuclear reactions of the first minutes: phys/bbn.json, phys/therm.npz
    "$PY" sim.py A; "$PY" sim.py B      # motion of quarks (cache/A.npz) and of 160 nucleons (cache/B.npz)
    "$PY" flash_times.py               # times of the antimatter flashes: film_times.py
    "$PY" audio.py                     # music, effects and voice: audio/mix.wav
  fi
  "$PY" srt.py; cp "$NAME.srt" ..       # captions, from cues.json
fi

if want render; then                   # 32 pieces of 240 frames. Finished pieces are kept, so a stopped run can go on.
  rm -f seg/t*.mp4
  seq 0 31 | LP_NUM_THREADS=1 xargs -P"$WORKERS" -I{} "$PY" seg.py {} $FRAMES
fi

if want encode; then
  for k in $(seq -f %03g 0 31); do echo "file 'seg/$k.mp4'"; done > cat.txt
  if [ -n "$REMAKE" ]; then            # louder, with a limiter, then AAC
    ffmpeg -v error -y -f concat -i cat.txt -i audio/mix.wav -map 0:v -map 1:a -c:v copy -af "volume=4dB,alimiter=limit=0.8:level=disabled:attack=3:release=80,aresample=48000" -c:a aac -aac_coder fast -b:a 256k -movflags +faststart master.mp4
  else                                 # the published film's own sound
    ffmpeg -v error -y -f concat -i cat.txt -i ../audio/final-mix.m4a -map 0:v -map 1:a -c copy -movflags +faststart master.mp4
  fi
  # -threads 6 is what x264 chose by itself on the 4-core machine that made the film; another number changes the file a little
  ffmpeg -v error -y -i master.mp4 -map 0:v -map 0:a -c:v libx264 -preset fast -crf 19 -threads 6 -pix_fmt yuv420p -c:a copy -movflags +faststart "../$NAME.mp4"
fi
