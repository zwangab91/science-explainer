#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also records the narration again and rebuilds the sound mix
#   STEP=sound ./build.sh     runs one step only: sound, render or encode
#   JOBS=8 ./build.sh         draws that many parts at once (default 4)
# Result: gradient-and-curl.mp4 and gradient-and-curl.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
PY=${PY:-$PWD/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
# Picture size, ground mesh fineness (420 is what the film used) and one drawing thread per process.
export RW=1920 RH=1080 GR=420 LP_NUM_THREADS=1
cd src; mkdir -p seg vo/af_heart
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" tts.py af_heart 0.94       # narration: vo/af_heart/*.wav, and the line times timing.json
    "$PY" mkcues.py                  # times of on-screen events for the sound effects: cues.py
    "$PY" audio.py                   # music, effects and voice: mix.wav
  else
    for f in ../audio/narration/*.flac; do ffmpeg -y -loglevel error -i "$f" vo/af_heart/"$(basename "$f" .flac)".wav; done
    ffmpeg -y -loglevel error -i ../audio/final-mix.flac -c:a pcm_s24le mix.wav
  fi
  "$PY" srt.py; cp sub.srt ../gradient-and-curl.srt     # captions, from timing.json
fi

if want render; then
  # 31 parts of 225 frames (7.5 s), listed in jobs.txt: first frame, end frame, file.
  xargs -P "${JOBS:-4}" -L 1 "$PY" part.py < jobs.txt
fi

if want encode; then
  awk '{print "file \x27" $3 "\x27"}' jobs.txt > list.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i mix.wav -i sub.srt -map 0:v -map 1:a -map 2:s -c:v libx264 -preset medium -crf 21 -maxrate 12M -bufsize 24M -pix_fmt yuv420p -af "volume=-1.1dB" -c:a aac -b:a 256k -c:s mov_text -metadata:s:s:0 language=eng -metadata title="Gradient and Curl" -movflags +faststart ../gradient-and-curl.mp4
fi
