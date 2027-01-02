#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh   also records the narration again and rebuilds the sound mix
#   STEP="sound" ./build.sh   runs one step only: sound, render or encode
#   CHROME=/path/to/chrome    uses another Chrome
# Result: twin-paradox.mp4 and twin-paradox.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-linux64/chrome} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p a r
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then
  if [ -n "$REMAKE" ]; then
    $PY tts.py eleven wL5XZMjDi4k4GNoG3ZFW                    # narration: a/vo.wav, and the line timings cues.json
    node shot.mjs events              # effect times, read out of the animation: events.json
    $PY music.py                           # music, effects and voice: a/mix.wav
    ffmpeg -y -nostats -loglevel error -i a/mix.wav -af "volume=2.8dB,aresample=192000,alimiter=limit=0.84:attack=4:release=80:level=0,aresample=48000,ebur128=peak=true:framelog=quiet" a/final.wav
  else
    ffmpeg -y -loglevel error -i ../audio/final-mix.flac a/final.wav
  fi
  python3 srt.py; cp sub.srt ../twin-paradox.srt   # captions, from cues.json
fi

if want render; then
  # The film is drawn in pieces of 1000 frames, four at a time, then joined. Finished pieces are kept, so an interrupted run can go on: delete src/r to start afresh.
  # Pieces 16000 and 20000 were drawn from slightly earlier line timings, cues_early.json (see BUILD.md, "Two sets of timings").
  n=$(python3 -c "import json;print(int(json.load(open('events.json'))['dur']*30))")
  seq 0 1000 $((n-1)) | xargs -P 4 -I{} bash -c 'i={}; e=$((i+1000)); [ $e -gt '$n' ] && e='$n'; f=r/$(printf %05d $i); [ -f $f.mp4 ] || { c=; case $i in 16000|20000) c=cues_early.json;; esac; CUES=$c node shot.mjs video $i $e $f.part.mp4 && mv $f.part.mp4 $f.mp4; }'
  ls r/[0-9]*.mp4 | grep -v part | sed "s#r/#file '#;s#\$#'#" > r/p.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i r/p.txt -c copy r/p.mp4
fi

if want encode; then
  # The published film's own compressed sound is reused, because another build of ffmpeg can compress it a hair differently.
  snd=../audio/film-sound.m4a; ac="-c:a copy"; if [ -n "$REMAKE" ] || [ ! -f $snd ]; then snd=a/final.wav; ac="-c:a aac -b:a 256k"; fi
  ffmpeg -y -loglevel error -i r/p.mp4 -i $snd -i sub.srt -map 0:v -map 1:a -map 2 -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 $ac -c:s mov_text -metadata:s:a:0 language=eng -metadata:s:s:0 language=eng -disposition:s:0 0 -metadata title="The Twin Paradox" -movflags +faststart ../twin-paradox.mp4
fi
