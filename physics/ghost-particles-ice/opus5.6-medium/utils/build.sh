#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also recalculates the physics, records the voice again and remakes the sound
#   STEP="render" ./build.sh  runs one step only: prepare, voice, sound, render or encode
#   JOBS=8 ./build.sh         draws with 8 processes instead of 4
#   CHROME=/path/to/shell     uses another Chrome headless shell
# Result: ghost-particles-ice.mp4 and ghost-particles-ice.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; [ ! -d node/bin ] || export PATH=$ROOT/node/bin:$PATH
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; JOBS=${JOBS:-4}
cd src; mkdir -p out fr
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want prepare && [ -n "$REMAKE" ]; then
  (cd phys && "$PY" light.py)  # light in the ice, photon by photon: app/tex/doms.json, muon.*, bert.*, ernie.*
  "$PY" phys/sky.py            # the simulated sky map: app/tex/sky.bin, skyz.bin, and the odds quoted in the film
fi

if want voice; then
  if [ -n "$REMAKE" ]; then rm -rf out/v; "$PY" tts.py   # out/vo.wav, and the time of every sentence: app/timeline.json
  else ffmpeg -v error -y -i ../audio/narration.flac out/vo.wav; fi
fi

if want sound; then
  if [ -n "$REMAKE" ]; then "$PY" audio.py # music, effects and voice: out/mix.wav
  else ffmpeg -v error -y -i ../audio/mix.flac out/mix.wav; fi
  "$PY" srt.py; cp out/film.srt ../ghost-particles-ice.srt
fi

if want render; then
  # 7821 pictures, shared out among the processes. Pictures already in fr/ are kept, so a stopped run can go on.
  p=(); for ((k=0;k<JOBS;k++)); do node app/render.mjs out=fr w=1920 fps=30 start=0 end=260.71 n=$JOBS k=$k & p+=($!); done; for q in "${p[@]}"; do wait $q; done
fi

if want encode; then
  A=(-i ../audio/final-mix.m4a) C=(-c:a copy)        # the film's own compressed sound
  [ -z "$REMAKE" ] || { A=(-i out/mix.wav); C=(-af "acompressor=threshold=-20dB:ratio=2:attack=15:release=250:makeup=1,volume=8.2dB,alimiter=limit=0.80:attack=3:release=80:level=disabled" -c:a aac -aac_coder fast -b:a 256k -ar 48000); }
  ffmpeg -y -v error -framerate 30 -i fr/%06d.jpg "${A[@]}" -i out/film.srt -map 0:v -map 1:a -map 2:s -c:v libx264 -preset veryfast -crf 18 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 "${C[@]}" -c:s mov_text -metadata:s:s:0 language=eng -metadata title="Ghost Particles in Antarctic Ice" -movflags +faststart ../ghost-particles-ice.mp4
fi
