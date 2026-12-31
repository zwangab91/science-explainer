#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh       makes everything again, also the voice, the sound, the egg and gas simulations and the Blender pictures
#   STEP=egg bash build.sh       runs one step only: voice, gas, egg, galaxies, sound, render or encode
#   CHROME=/path/to/chrome-headless-shell    uses another browser
#   JOBS=4                       how many browsers draw at once
# Result: entropy.mp4 and entropy.srt in this folder. The drawn frames need about 1.5 GB in src/film/fr.
# A picture that already exists is kept, so a stopped build can be started again.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export PATH=$ROOT/node-v22.24.0-linux-x64/bin:$PATH FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; JOBS=${JOBS:-4}
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }
mkdir -p src/film/{out,fr,web/data} src/egg/clip src/cos/out

if want voice; then cd "$ROOT/src/film"
  if [ -n "$REMAKE" ]; then rm -rf tc; "$PY" tts.py                          # narration out/vo.wav, and timeline.json (start and end of every line)
  else ffmpeg -y -loglevel error -i ../../audio/narration.flac out/vo.wav; fi
  "$PY" srt.py; cp out/film.srt "$ROOT/entropy.srt"                          # captions, from timeline.json
fi

if want gas; then cd "$ROOT/src/gas"
  if [ -n "$REMAKE" ]; then "$PY" gas.py                                     # boxes of 4 and 100 atoms, forward, reversed and nudged
  else cp ../../data/gas100.npz ../../data/gas4.npz .; fi
  cd ../film; "$PY" pair.py; "$PY" export.py                                 # the two colliding atoms; the paths as plain numbers for the browser
fi

if want egg; then cd "$ROOT/src/egg"
  if [ -n "$REMAKE" ]; then rm -rf m clip/*.jpg
    if [ -f "$ROOT/egg-simulation.bin.xz" ]; then xz -dc "$ROOT/egg-simulation.bin.xz" > fin.bin   # the recorded simulation, if you downloaded it
    else g++ -O3 -march=native -ffast-math -fopenmp sim.cpp -o sim
      SEED=23 DR=1500 MU=2 ./sim -215 20 16 .32 5e-5 .1 fin.bin; fi          # break of the egg: speed down, speed along, spin, seconds, time step, particle spacing
    "$PY" mesh.py                                                            # surfaces of the white, yolk and shell: m/
    "$PY" scene.py 'range(153)' 1440 12 clip                                 # Blender: 153 pictures, 1440 wide, 12 samples and denoising
    cd ../film; "$PY" export.py 74                                           # arrows on egg picture 74, web/data/arrows.json
  else cp ../../data/blender-frames/*.jpg clip/; cp ../../data/arrows.json ../film/web/data/; fi
fi

if want galaxies; then cd "$ROOT/src/cos"
  [ -f nb_d.npy ] || "$PY" sim.py nbody                                      # gravity simulation: nb_x.npy, nb_d.npy
  "$PY" ren.py 'range(4091,4716)' out                                        # its pictures, numbered as in the film
fi

if want sound; then cd "$ROOT/src/film"
  if [ -n "$REMAKE" ]; then "$PY" audio.py                                   # music, effects and voice: out/mix.wav
    ffmpeg -y -loglevel error -i out/mix.wav -af "volume=5dB,alimiter=limit=0.72:level=0:attack=3:release=80,aresample=48000" -c:a aac -b:a 256k out/mix.m4a
  else cp ../../audio/final-mix.m4a out/mix.m4a; fi
fi

if want render; then cd "$ROOT/src/film/web"; p=()
  for k in $(seq 0 $((JOBS-1))); do node render.mjs out=../fr fps=24 start=0 end=212.9583333333 n=$JOBS k=$k & p+=($!); done
  for q in "${p[@]}"; do wait $q; done
  [ "$(ls ../fr/*.jpg | wc -l)" = 5111 ] || { echo "some frames are missing in src/film/fr"; exit 1; }
fi

if want encode; then cd "$ROOT/src/film"
  ffmpeg -y -loglevel error -framerate 24 -i fr/%06d.jpg -i out/mix.m4a -i out/film.srt -map 0:v -map 1:a -map 2:s -vf "format=yuv420p" -c:v libx264 -preset medium -crf 16 -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -c:s mov_text -metadata title="Entropy and the Arrow of Time" -metadata:s:s:0 language=eng -movflags +faststart "$ROOT/entropy.mp4"
fi
