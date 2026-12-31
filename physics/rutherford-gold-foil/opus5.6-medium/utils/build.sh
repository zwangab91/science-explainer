#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh        also records the narration again and rebuilds the sound mix
#   STEP=sound bash build.sh      runs one step only: sound, render or encode
#   JOBS=8 bash build.sh          number of browsers drawing at once (4 for the original)
#   CHROME=/path/to/browser       uses another browser
# Result: rutherford-gold-foil.mp4 and rutherford-gold-foil.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ -x node/bin/node ] && export PATH="$ROOT/node/bin:$PATH"
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; JOBS=${JOBS:-4}
mkdir -p work
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" src/tts.py            # narration: work/vo.wav, and the line timings src/timeline.json
    "$PY" src/audio.py          # music, effects and voice: work/mix.wav
  else
    ffmpeg -y -loglevel error -i audio/narration.flac work/vo.wav
    ffmpeg -y -loglevel error -i audio/final-mix.flac work/mix.wav
  fi
  "$PY" src/srt.py; cp work/captions.srt rutherford-gold-foil.srt
fi

if want render; then
  # Each browser draws every JOBS-th frame. Frames already in work/fr are kept, so a stopped run can go on.
  p=(); for ((k=0;k<JOBS;k++)); do node src/render.mjs out=work/fr w=1920 fps=30 start=0 end=241.7 n=$JOBS k=$k & p+=($!); done; for q in "${p[@]}"; do wait $q; done
  [ "$(ls work/fr/*.jpg | wc -l)" = 7251 ] || { echo "some frames are missing"; exit 1; }
fi

if want encode; then
  # The published film's own compressed sound is reused, because another build of ffmpeg can compress it a hair differently.
  if [ -n "$REMAKE" ]; then snd=(-i work/mix.wav); ac=(-af "volume=6.600000000000001dB,alimiter=limit=0.84:level=false" -c:a aac -b:a 256k -shortest); else snd=(-i audio/film-sound.m4a); ac=(-c:a copy); fi
  ffmpeg -y -loglevel error -framerate 30 -i work/fr/%06d.jpg "${snd[@]}" -map 0:v -map 1:a -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset faster -crf 17 -maxrate 12M -bufsize 24M -colorspace bt709 -color_primaries bt709 -color_trc bt709 "${ac[@]}" -movflags +faststart -metadata title="Rutherford's Gold Foil" rutherford-gold-foil.mp4
fi
