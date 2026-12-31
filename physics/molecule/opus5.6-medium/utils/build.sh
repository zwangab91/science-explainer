#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   STEP="render" ./build.sh   runs one step only: prepare, motion, stills, sound, render or encode
#   REMAKE=1 ./build.sh        also runs the simulations, renders the Blender stills and records the voice again.
#                              New simulations give other molecular paths, so use REMAKE=1 with STEP=stills or STEP=sound
#                              to check those parts, and STEP=motion only if you want a new, different film.
#   WORKERS=2                  how many pieces of film to draw at once (two threads and about 4 GB each)
# Result: what-if-you-were-a-molecule.mp4 and .srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
PY=${PY:-$PWD/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; mkdir -p sim out seg still
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want prepare; then
  # the molecule renderer
  g++ -O3 -march=native -ffast-math -fno-finite-math-only -fopenmp -shared -fPIC -std=c++17 -o src/libmolr.so src/molr.cpp
  # snowflakes grown by a cellular automaton: size, vapour, supply, diffusion, step limit, file
  g++ -O3 -march=native -ffast-math -o out/frost src/frost.cpp
  out/frost 640 .4 .001 1 20000 out/f1.bin; out/frost 640 .35 .001 1.3 20000 out/f2.bin; out/frost 640 .5 .0005 1 20000 out/f3.bin
  out/frost 1300 .4 .001 1 40000 out/hero.bin
  [ -z "$REMAKE" ] || "$PY" src/frosttex.py          # frosted-window pictures tex/frost.png, tex/frost2.png
fi

if want motion; then
  if [ -z "$REMAKE" ]; then "$PY" src/traj.py unpack; else
    "$PY" src/liquid.py 4 3896; mv sim/liquid.npy sim/liquid_langevin.npy   # hot water at 353 K
    "$PY" src/liquid2.py 3895; "$PY" src/undrift.py     # 363 K, recorded until a molecule leaves; then remove the drift
    "$PY" src/ice.py; "$PY" src/gas.py; "$PY" src/validate.py
    echo "New motion recorded. Now choose the molecules and moments again in src/cfg.json (see BUILD.md)."
  fi
fi

if want stills && [ -n "$REMAKE" ]; then
  for m in cup frost; do for d in 1 4 16 64; do [ $m$d = frost64 ] || "$PY" src/cup.py $m $([ $d = 1 ] && echo 1.3 || echo 1.0) $d 36 "$PWD/still/$m$d.png"; done; done
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" src/voice.py af_heart                        # whole narration: audio/voice_v1.wav, audio/cues_v1.json
    "$PY" src/revoice.py zoom1                         # one corrected line set in place: audio/voice_af_heart.wav, audio/cues.json
    "$PY" src/audio.py                                 # music, effects and voice: audio/mix_raw.wav
    ffmpeg -y -loglevel error -i audio/mix_raw.wav -af "volume=3.4dB,alimiter=limit=0.84:level=false:attack=4:release=60" -ar 48000 audio/master.wav
  else ffmpeg -y -loglevel error -i audio/final-mix.flac audio/master.wav; fi
  "$PY" src/srt.py; cp out/molecule.srt what-if-you-were-a-molecule.srt
fi

if want render; then      # 57 pieces of 4 seconds, seg/000.mp4 to seg/056.mp4. Can be stopped and started again.
  rm -f seg/*.lock; p=(); for i in $(seq ${WORKERS:-2}); do "$PY" src/drive.py ${FROM:-0} ${TO:-227} & p+=($!); sleep 1; done; for q in "${p[@]}"; do wait $q; done
fi

if want encode; then
  for i in $(seq 0 56); do printf "file '%s/seg/%03d.mp4'\n" "$PWD" $i; done > out/list.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i out/list.txt -i audio/master.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -shortest what-if-you-were-a-molecule.mp4
fi
