#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also calculates the physics numbers, records the narration and rebuilds the sound mix
#   REMAKE=sound ./build.sh   rebuilds the music, effects and mix, but keeps the recorded narration
#   STEP="sound" ./build.sh   runs one step only: sound, render or encode
#   WORKERS=8 ./build.sh      draws this many pieces at once (default 4)
#   CHROME=/path/to/chrome    uses another Chrome
# Result: asymptotic-freedom.mp4 and asymptotic-freedom.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-linux64/chrome}
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p audio out r
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then
  if [ "$REMAKE" = 1 ]; then
    "$PY" physics.py                         # the physics: web/phys.json
    "$PY" tts.py                             # narration: audio/vo.wav, and the line timings web/cues.json
  else
    ffmpeg -y -loglevel error -i ../audio/narration.flac audio/vo.wav
  fi
  if [ -n "$REMAKE" ]; then
    OMP_NUM_THREADS=1 "$PY" score.py         # music, effects and voice: audio/mix.wav
    # Loudness: measure first, then set to -14 LUFS with peaks under -1.5 dB
    ffmpeg -hide_banner -nostats -i audio/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2> audio/loudness.txt
    m(){ grep "\"$1\"" audio/loudness.txt | cut -d'"' -f4; }
    ffmpeg -y -loglevel error -i audio/mix.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I=$(m input_i):measured_TP=$(m input_tp):measured_LRA=$(m input_lra):measured_thresh=$(m input_thresh)" -ar 48000 audio/final.wav
    "$PY" intro.py                           # adds the 3.2 s musical opening under the title: audio/final2.wav
  else
    ffmpeg -y -loglevel error -i ../audio/final-mix.flac -c:a pcm_s24le audio/final2.wav
  fi
  python3 srt.py; cp out/asymptotic-freedom.srt ..    # captions, from web/cues.json
fi

if want render; then
  node web/bundle.cjs                      # packs scenes, three.js and font into web/index.html
  for l in r/*.lock; do [ -e "${l%.lock}.done" ] || rm -f "$l"; done    # pieces left unfinished by a stopped run
  p=(); for i in $(seq "${WORKERS:-4}"); do node web/chunk.cjs r 30 & p+=($!); done; for q in "${p[@]}"; do wait "$q"; done
fi

if want encode; then
  { echo "file 'opening.mp4'"; for i in $(seq -f %03g 0 43); do echo "file '$i.mp4'"; done; } > r/list.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i r/list.txt -i audio/final2.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 23 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart ../asymptotic-freedom.mp4
fi
