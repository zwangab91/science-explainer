#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also remakes the narration, the sound mix and the atom motion
#   STEP=render ./build.sh    runs one step only: simulate, sound, render or encode
#   JOBS=4                    how many film parts are drawn at once
# Result: quantum-fluctuations.mp4 and quantum-fluctuations.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; JOBS=${JOBS:-4}
cd src; mkdir -p au seg
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want simulate; then
  $PY phys.py ho                                        # check only: prints the single-atom ground state
  [ -f zoom.npy ] || $PY phys.py efield                 # electric field of empty space: fields.npy, zoom.npy
  [ -f sky.npy ]  || $PY phys.py cmb                    # oldest light: sky.npy
  [ -f nb_d.npy ] || $PY phys.py nbody                  # growth of galaxies: nb_x.npy, nb_d.npy (690 MB)
  if [ -n "$REMAKE" ]; then $PY atoms.py; else cp ../data/atoms.npz .; fi   # argon and helium jars: atoms.npz
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    $PY tts.py                                          # narration: au/*.wav and timing.json
    $PY phr.py                                          # start of each phrase (a printout; the film uses p_old.json)
    $PY music.py                                        # music, effects and voice: mix.wav
  else
    cp ../data/timing.json .
    for f in ../audio/lines/*.flac; do ffmpeg -v error -y -i $f au/$(basename $f .flac).wav; done
    ffmpeg -v error -y -i ../audio/mix.flac -c:a pcm_s24le mix.wav
  fi
  $PY srt.py > /dev/null; cp subs.srt ../quantum-fluctuations.srt
fi

if want render; then
  # 7982 frames in 35 parts. The boundaries are those of the original. Finished parts are kept if you stop and start again.
  export LP_NUM_THREADS=1
  { echo 0 120; echo 120 240; for a in $(seq 240 240 7981); do b=$((a+240)); [ $b -gt 7982 ] && b=7982; echo $a $b; done; } > parts.txt
  xargs -P $JOBS -L 1 bash -c 'o=seg/$(printf %05d $0).mp4; [ -f $o ] || $PY rnd.py r $0 $1 $o' < parts.txt
fi

if want encode; then
  for f in seg/?????.mp4; do echo "file '$f'"; done > parts-list.txt
  [ $(wc -l < parts-list.txt) = 35 ] || { echo "some film parts are missing: run STEP=render"; exit 1; }
  # Sound first: loudness set to -14 LUFS and cut to the length of the picture. Then the picture is compressed for delivery.
  ffmpeg -v error -y -f concat -safe 0 -i parts-list.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k -movflags +faststart -shortest joined.mp4
  ffmpeg -v error -y -f concat -safe 0 -i parts-list.txt -i joined.mp4 -map 0:v -map 1:a -c:a copy -c:v libx264 -preset fast -crf 19 -maxrate 14M -bufsize 28M -profile:v high -pix_fmt yuv420p -movflags +faststart ../quantum-fluctuations.mp4
fi
