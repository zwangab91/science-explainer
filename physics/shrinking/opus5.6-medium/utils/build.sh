#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh       also remakes the narration, the sound and the Blender skin plates
#   STEP=sound bash build.sh     runs one step only: sound, prepare, render or encode
# Pieces that are already there are kept, so a stopped build can be started again.
# Result: shrinking.mp4 and shrinking.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
export MESA_SHADER_CACHE_DISABLE=true   # a shader cache left by another processor can crash the drawing
cd src; mkdir -p cache plates seg audio
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }
waitall(){ local q; for q in "$@"; do wait "$q"; done; }

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" vo.py                          # narration: audio/vo.wav, and the time of every sentence: cues.json
    "$PY" audio.py                       # music, effects and voice: audio/mix.wav
  fi
  "$PY" srt.py; cp film.srt ../shrinking.srt
fi

if want prepare; then
  [ -f cache/dna.npz ] && [ -f cache/cell.npz ] || "$PY" geo.py   # DNA from the measured structure, cells, chromatin, dead skin flakes
  [ -n "$REMAKE" ] || "$PY" pack_plates.py unpack                 # the 14 stored skin plates, into cache/
  a=(); b=(); for i in 0 1 2 3 4 5 6 7 8 9 10 11 12 13; do
    n=$(printf %02d $i); [ -f cache/plate$n.npy ] || [ -f plates/p${n}B.exr ] || { if [ $i -lt 8 ]; then a+=($i); else b+=($i); fi; }; done
  if [ $((${#a[@]}+${#b[@]})) -gt 0 ]; then
    [ -f cache/hand.npz ] || "$PY" hand_mesh.py                   # smooth hand
    [ -f cache/ridge.npz ] || "$PY" skin_tex.py                   # fingerprint ridges and creases
    [ ${#a[@]} = 0 ] || "$PY" plates.py s 16 "${a[@]}"            # wide views: 16 samples, random-walk skin
    [ ${#b[@]} = 0 ] || "$PY" plates.py r 12 "${b[@]}"            # close views: 12 samples, faster skin method
  fi
  "$PY" -c "import film;film.pload()"                             # turns new plates into cache/plateNN.npy before four workers need them
fi

if want render; then
  # 64 pieces of 4 seconds, four workers, one drawing thread each. Piece 13 was made as four 1-second pieces.
  p=(); for w in 0 1 2 3; do
    k=(); for i in $(seq $w 4 63); do [ $i = 13 ] || [ -f seg/$(printf %03d $i).mp4 ] || k+=($i); done
    ( [ ${#k[@]} = 0 ] || LP_NUM_THREADS=1 "$PY" seg.py "${k[@]}"; LP_NUM_THREADS=1 "$PY" seg13.py $w ) & p+=($!); done; waitall "${p[@]}"
fi

if want encode; then
  for i in $(seq -w 0 63); do if [ $i = 13 ]; then printf "file '013_%d.mp4'\n" 0 1 2 3; else echo "file '0$i.mp4'"; fi; done > seg/list.txt
  # The published film's own compressed sound is reused, because another build of ffmpeg can compress it a hair differently.
  snd=(-i ../audio/film-sound.m4a); ac=(-c:a copy)
  if [ -n "$REMAKE" ] || [ ! -f ../audio/film-sound.m4a ]; then
    m=audio/mix.wav; [ -f $m ] || m=../audio/final-mix.flac
    snd=(-i $m); ac=(-af "loudnorm=I=-14.5:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 256k); fi
  ffmpeg -v error -y -f concat -safe 0 -i seg/list.txt "${snd[@]}" -map 0:v -map 1:a "${ac[@]}" -c:v libx264 -preset fast -threads 6 -b:v 9500k -maxrate 16M -bufsize 24M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -metadata title="What If I Kept Shrinking?" ../shrinking.mp4
fi
