#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also reconstructs the black hole pictures from the telescope data again,
#                             records the narration again and rebuilds the sound
#   STEP="sound" ./build.sh   runs one step only: prepare, data, sound, plates, render or encode
#   WORKERS=8                 how many processes to run at once (default: all cores)
#   MARCH=native              compiles the C code for your own processor (default: the one that made the film)
# Result: "Photographing a Black Hole.mp4" and .srt in this folder. An interrupted build continues where it stopped.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; WORKERS=${WORKERS:-$(nproc)}; MARCH=${MARCH:-sapphirerapids}
export LP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd src; mkdir -p audio seg plates
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want prepare; then      # compile the two renderers and unpack the sky pictures
  gcc -Ofast -march=$MARCH -mprefer-vector-width=512 -fopenmp-simd -shared -fPIC -o libgas.so gas.c -lmvec -lm
  g++ -Ofast -march=$MARCH -o sdf sdf.cpp
  "$PY" textures.py
fi

if want data && [ -n "$REMAKE" ]; then      # our own imaging of the public telescope data, and its tests on made-up data
  for w in 101 sdisc 095 096 100 stwo sring; do for c in blob disc two two2; do [ -f data/r_${w}_$c.npz ] && echo $w $c; done; done |
    xargs -P"$WORKERS" -L1 "$PY" eht/runs.py
  "$PY" prep.py      # lines up and averages the three real pictures: cache/eht.npz
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    rm -f cache/v_*.npy
    OMP_NUM_THREADS=4 "$PY" vo.py                  # narration: audio/vo.wav, and the line timings cues.json
    "$PY" audio.py               # music, effects and voice: audio/mix.wav
    ffmpeg -y -loglevel error -i audio/mix.wav -af "volume=3.7dB,aresample=192000,alimiter=limit=0.82:attack=2:release=60:level=false,aresample=48000" -c:a pcm_f32le audio/master.wav
  fi
  "$PY" srt.py; cp captions.srt "../Photographing a Black Hole.srt"      # captions, from cues.json
fi

if want plates; then ./plates.sh "$WORKERS"; fi      # the two ray-traced shots

if want render; then      # the film in 60 pieces of 4 seconds
  seq 0 59 | xargs -P"$WORKERS" -I{} "$PY" seg.py {}
fi

if want encode; then
  for k in $(seq -f %03g 0 59); do echo "file 'seg/$k.mp4'"; done > list.txt
  # The published film's own compressed sound is reused, because another build of ffmpeg can compress it a hair differently.
  snd=../audio/final-mix.m4a; ac="-c:a copy"; if [ -n "$REMAKE" ] || [ ! -f $snd ]; then snd=audio/master.wav; ac="-c:a aac -aac_coder fast -b:a 256k -shortest"; [ -f $snd ] || ffmpeg -y -loglevel error -i ../audio/final-mix.flac -c:a pcm_f32le $snd; fi
  ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i $snd -map 0:v -map 1:a -c:v libx264 -preset fast -crf 19 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 $ac -movflags +faststart "../Photographing a Black Hole.mp4"
fi
