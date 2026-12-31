#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1          records the narration again and rebuilds the music, effects and mix
#   REMAKE_ASSETS=1   downloads the people from Microsoft Rocketbox again and converts them (266 MB)
#   STEP=...          runs one step only: assets, sound, render or encode
#   WORKERS=4         number of browsers drawing at once
#   START=, END=      draw only this part of the film, in seconds (default 0 to 220.84)
#   CHROME=/path      uses another Chrome headless shell
# Result: simultaneity.mp4 and simultaneity.srt in this folder. Frames already in src/fr are kept, so a stopped render resumes.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ ! -d node-v22.24.0-linux-x64 ] || export PATH="$ROOT/node-v22.24.0-linux-x64/bin:$PATH"
export CHROME="${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}"
PY="${PY:-$ROOT/venv/bin/python}"; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; W=${WORKERS:-4}
cd src; mkdir -p out
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want assets && [ -n "${REMAKE_ASSETS:-}" ]; then "$PY" prepare.py; fi   # people and movements: web/a

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" tts.py        # narration: out/vo.wav, and the time of every sentence: web/timeline.json
    "$PY" audio.py      # music, effects and voice: out/mix.wav
  else
    ffmpeg -y -v error -i ../audio/final-mix.flac -c:a pcm_s24le out/mix.wav
  fi
  "$PY" srt.py; cp out/film.srt ../simultaneity.srt   # captions, from web/timeline.json
fi

if want render; then    # every frame, as a JPEG in fr/; worker k draws every W-th frame
  p=(); for ((k=0;k<W;k++)); do (cd web && node render.mjs out=../fr w=1920 fps=30 start=${START:-0} end=${END:-220.84} n=$W k=$k) & p+=($!); done
  for q in "${p[@]}"; do wait $q; done
fi

if want encode; then
  # The published film's own compressed sound is reused unless the sound is being remade.
  X=(-c:v libx264 -preset faster -crf 17 -x264-params threads=6 -pix_fmt yuv420p -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv)
  if [ -n "$REMAKE" ]; then
    ffmpeg -v error -y -framerate 30 -i fr/%06d.jpg -i out/mix.wav -af "alimiter=limit=.70:attack=2:release=60:level=0:asc=0" "${X[@]}" -c:a aac -aac_coder twoloop -b:a 256k -movflags +faststart -shortest ../simultaneity.mp4
  else
    ffmpeg -v error -y -framerate 30 -i fr/%06d.jpg -i ../audio/film-sound.m4a "${X[@]}" -c:a copy -movflags +faststart ../simultaneity.mp4
  fi
fi
