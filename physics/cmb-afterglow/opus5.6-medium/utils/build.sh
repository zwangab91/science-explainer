#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh      also records the narration again, rebuilds the sound mix and remakes the pigeons
#   STEP=sound bash build.sh    runs one step only: sound, prepare, sim, gas, render or encode
#   CHROME=/path/to/chrome      uses another Chrome
# Result: cmb-afterglow.mp4 and cmb-afterglow.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME="${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}" FONTCONFIG_FILE="$ROOT/fonts/fonts.conf"
PY="${PY:-$ROOT/venv/bin/python}"; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p out fr
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }
waitall(){ for q in "${p[@]}"; do wait "$q"; done; }

if want sound; then
  if [ -n "$REMAKE" ]; then
    [ -e tts ] || ln -s ../models tts
    cp script-first.json script.json
    "$PY" tts.py                       # the first recording: out/vo.wav, and the time of every line in timeline.json
    "$PY" patch8.py; "$PY" patch5.py   # two lines were reworded later and set into the same gaps
    "$PY" audio.py                     # music, effects, hiss and voice: out/mix.wav
    ffmpeg -v error -y -i out/mix.wav -af loudnorm=I=-14:TP=-1.2:LRA=11 -ar 48000 out/final.wav
  else
    ffmpeg -v error -y -i ../audio/final-mix.flac out/final.wav
  fi
  "$PY" srt.py; cp out/film.srt ../cmb-afterglow.srt
fi

if want prepare; then
  "$PY" cube.py                        # trims the Planck faces so their edges meet: web0/tex/cmb/
  if [ -n "$REMAKE" ] || [ ! -f web0/tex/pig1.i ]; then "$PY" pigeon.py; fi
fi

if want sim; then
  if [ -n "$REMAKE" ] || [ ! -f sim/nb_d.npy ]; then (cd sim && "$PY" nb.py); fi
fi

if want gas; then
  p=(); for k in 0 1 2; do (OMP_NUM_THREADS=1 "$PY" nbr.py rew web0/seq/rew 1920 30 $k 3; OMP_NUM_THREADS=1 "$PY" nbr.py web web0/seq/web 1920 30 $k 3) & p+=($!); done; waitall
fi

if want render; then
  # Four browsers share the frames. A frame that is already in fr/ is kept, so a stopped run can be continued.
  p=(); for k in 0 1 2 3; do (cd web0 && node render.mjs out=../fr w=1920 fps=30 start=0 end=242.4 n=4 k=$k) & p+=($!); done; waitall
fi

if want encode; then
  ffmpeg -v error -y -framerate 30 -i fr/%06d.jpg -i out/final.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 16 -maxrate 14M -bufsize 28M -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -shortest -movflags +faststart ../cmb-afterglow.mp4
fi
