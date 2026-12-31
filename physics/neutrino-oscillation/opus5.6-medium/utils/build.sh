#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also recalculates the physics, fetches the terrain and person again, records the voice again and remakes the sound
#   STEP="render" ./build.sh  runs one step only: prepare, voice, sound, render or encode
#   JOBS=8 ./build.sh         draws with 8 processes instead of 4
#   CHROME=/path/to/shell     uses another Chrome headless shell
# Result: neutrino-oscillation.mp4 and neutrino-oscillation.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; [ ! -d node/bin ] || export PATH=$ROOT/node/bin:$PATH
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; JOBS=${JOBS:-4}
cd src; mkdir -p out fr
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want prepare && [ -n "$REMAKE" ]; then
  "$PY" prep_osc.py            # the physics: app/osc.json, and the numbers quoted in the film on screen
  "$PY" prep_japan.py          # central terrain: app/tex/japan.bin
  "$PY" prep_terrain.py        # terrain of all Japan and its neighbours: app/tex/jp*
  "$PY" prep_person.py         # the standing figure: app/a/
  ffmpeg -v error -y -i inputs/leo_body_color.orig.jpg out/tx.png
  "$PY" prep_jacket.py         # its plain jacket: app/a/leo_body_color.jpg
fi

if want voice; then
  if [ -n "$REMAKE" ]; then "$PY" tts.py   # out/vo.wav, and the time of every sentence: app/timeline.json
  else ffmpeg -v error -y -i ../audio/narration.flac out/vo.wav; fi
fi

if want sound; then
  if [ -n "$REMAKE" ]; then "$PY" audio.py # music, effects and voice: out/mix.wav
  else ffmpeg -v error -y -i ../audio/mix.flac out/mix.wav; fi
  "$PY" srt.py; cp out/film.srt ../neutrino-oscillation.srt
fi

if want render; then
  # 6567 pictures, shared out among the processes. Pictures already in fr/ are kept, so a stopped run can go on.
  p=(); for ((k=0;k<JOBS;k++)); do node app/render.mjs out=fr w=1920 fps=30 start=0 end=218.9 n=$JOBS k=$k & p+=($!); done; for q in "${p[@]}"; do wait $q; done
fi

if want encode; then
  A=(-i ../audio/final-mix.m4a) C=(-c:a copy)        # the film's own compressed sound
  [ -z "$REMAKE" ] || { A=(-i out/mix.wav); C=(-af "acompressor=threshold=-20dB:ratio=2:attack=15:release=250:makeup=1,volume=7.4dB,alimiter=limit=0.80:attack=3:release=80:level=disabled" -c:a aac -aac_coder fast -b:a 256k -ar 48000); }
  ffmpeg -y -v error -framerate 30 -i fr/%06d.jpg "${A[@]}" -i out/film.srt -map 0:v -map 1:a -map 2:s -c:v libx264 -preset veryfast -crf 18 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 "${C[@]}" -c:s mov_text -metadata:s:s:0 language=eng -metadata title="Neutrino Oscillation" -movflags +faststart ../neutrino-oscillation.mp4
fi
