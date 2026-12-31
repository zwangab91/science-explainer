#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE="sound diagrams van"   also remakes these from scratch (any of the three, or REMAKE=1 for all):
#        sound     the narration, the music and the mix
#        diagrams  the list of every diagram, worked out from the rules
#        van       the five Blender pictures of the van (setup.sh with BLENDER=1 first)
#   STEP=prepare | sound | render | encode    runs one step only
#   JOBS=4    pieces drawn at once              SEGS="0 1 2"  draws only these of the 32 pieces
# Result: feynman-diagrams.mp4 and feynman-diagrams.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
PY=$ROOT/venv/bin/python; STEP=${STEP:-all}; JOBS=${JOBS:-4}; REMAKE=${REMAKE:-}; [ "$REMAKE" != 1 ] || REMAKE="sound diagrams van"
cd src/app; mkdir -p cache audio seg
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }
remake(){ [[ " $REMAKE " == *" $1 "* ]]; }

if want prepare; then
  if remake diagrams; then "$PY" diagrams.py 5; else cp ../../data/diag5.pkl cache/; fi   # every diagram, as a list of connections
  "$PY" layout.py                                # draws all 13,743 of them small: cache/hi.npy, cache/lo.npy
  "$PY" tex.py                                   # walnut desk and maple floor: cache/walnut.npy, cache/maple.npy
  if remake van; then (cd ../bl; mkdir -p o; "$PY" van_tex.py
    for l in base red green; do "$PY" van.py shot=wide light=$l rx=2240 spp=40 th=${TH:-2}; done
    for l in base red; do "$PY" van.py shot=close light=$l rx=2240 spp=40 th=${TH:-2}; done; cp o/van_*.exr ../../plates/); fi
  "$PY" plates.py                                # the van pictures as arrays: cache/van_*.npy
fi

if want sound; then
  if remake sound; then
    "$PY" vo.py                                  # narration: audio/vo.wav, and the time of every sentence: cues.json
    "$PY" audio.py                               # music, effects and voice: audio/mix.wav
  fi
  "$PY" srt.py film.srt; cp film.srt ../../feynman-diagrams.srt
fi

if want render; then                           # 32 pieces of 240 frames (the last has 54). A finished piece is kept: delete src/app/seg to start over
  export LP_NUM_THREADS=1
  printf '%s\n' ${SEGS:-$(seq 0 31)} | xargs -P "$JOBS" -I{} "$PY" seg.py {} 7494
fi

if want encode; then
  for h in 0 1 2 3; do for i in $(seq $((h*8)) $((h*8+7))); do printf "file 'seg/%03d.mp4'\n" $i; done > l$h.txt; done
  p=(); for h in 0 1 2 3; do ffmpeg -y -loglevel error -f concat -safe 0 -i l$h.txt -c:v libx264 -preset medium -crf 20 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 seg/h$h.mp4 & p+=($!); done; for q in "${p[@]}"; do wait $q; done
  printf "file 'seg/h%d.mp4'\n" 0 1 2 3 > lf.txt
  out=../../feynman-diagrams.mp4
  if remake sound || [ -f audio/mix.wav ]; then
    ffmpeg -y -loglevel error -f concat -safe 0 -i lf.txt -i audio/mix.wav -map 0:v -map 1:a -c:v copy -af volume=4dB,alimiter=limit=0.8:level=disabled -ar 48000 -c:a aac -b:a 256k -metadata title="Feynman Diagrams" -movflags +faststart $out
  else                                         # the published film's own sound
    ffmpeg -y -loglevel error -f concat -safe 0 -i lf.txt -i ../../audio/final-mix.m4a -map 0:v -map 1:a -c copy -metadata title="Feynman Diagrams" -movflags +faststart $out
  fi
fi
