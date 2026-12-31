#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also records the narration again, recalculates the marbles' landing times and rebuilds the sound mix
#   PLATES=1 ./build.sh       also renders the Blender pictures again (setup.sh with BLENDER=1; about an hour on 4 cores)
#   STEP=sound ./build.sh     runs one step only: data, plates, sound, render or encode
#   WORKERS=4                 how many browsers draw at once
#   END=2                     draws only the first 2 seconds, for a quick try
# Result: "Blackbody Radiation.mp4" and "Blackbody Radiation.srt" in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; PLATES=${PLATES:-}; WORKERS=${WORKERS:-4}
cd src; mkdir -p out fr
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want data; then
  "$PY" physics.py > out/numbers.txt       # Planck's law: web/bb.json (glow colors), and the numbers quoted in the film
  "$PY" stars.py                           # web/stars.json
  "$PY" firas.py                           # web/firas.json
  mkdir -p web/tex/cmb; "$PY" cube.py      # Planck sky maps, trimmed so that their edges meet: web/tex/cmb/*.png
fi

if want plates; then
  if [ -n "$PLATES" ]; then                # Blender: one picture for each source of light
    PB=${PB:-$ROOT/venv-blender/bin/python}; mkdir -p plates/f; export OMP_NUM_THREADS=4
    (cd plates
     "$PB" tea.py res=1080 spp=36 th=4 out=f/t pass=lamp,tea,cup,spoon,table,person,room,therm
     "$PB" iron.py res=1080 spp=32 th=4 out=f/i
     "$PB" kiln.py res=1080 spp=48 th=4 out=f/k pass=lamp,walls,white,black,shiny,clay,blue)
    "$PB" conv.py plates/f                 # web/p/*.bin
  else
    "$PY" pack.py unpack ../plates-packed  # the original pictures, without loss
  fi
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" tts.py                           # out/vo.wav and web/timeline.json
    node web/render.mjs out=out ev=1       # when each marble lands, from the simulation: events.json
    mv events.json web/events.json
    "$PY" audio.py                         # music, effects and voice: out/mix.wav
    ffmpeg -y -v error -i out/mix.wav -af "volume=6dB,alimiter=limit=0.78:attack=3:release=80:level=false" -ar 48000 out/m2.wav
  else
    ffmpeg -y -v error -i ../audio/final-mix.flac out/m2.wav
  fi
  "$PY" srt.py; cp out/film.srt "../Blackbody Radiation.srt"
fi

if want render; then                       # frames that are already in fr/ are kept, so a stopped run can go on
  p=(); for((k=0;k<WORKERS;k++)); do node web/render.mjs out=fr fps=30 start=0 end=${END:-239.433} n=$WORKERS k=$k & p+=($!); done; for q in "${p[@]}"; do wait $q; done
fi

if want encode; then
  ffmpeg -y -v error -framerate 30 -i fr/%06d.jpg -i out/m2.wav -c:v libx264 -preset medium -crf 17 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf "scale=out_color_matrix=bt709:out_range=tv" -c:a aac -aac_coder twoloop -b:a 256k -movflags +faststart -shortest out/first.mp4
  # the sound is then put in again on its own: this is how the corrected narration was added, and it gives the published sound stream
  ffmpeg -y -v error -i out/first.mp4 -i out/m2.wav -map 0:v -map 1:a -c:v copy -c:a aac -aac_coder twoloop -b:a 256k -movflags +faststart -shortest "../Blackbody Radiation.mp4"
fi
