#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1 bash build.sh       also records the narration again and rebuilds the sound mix
#   STEP=sound bash build.sh     runs one step only: sound, render or encode
#   JOBS=4                       pieces drawn at the same time
#   CHROME=/path/to/chrome       uses another Chrome
# Result: michelson-morley.mp4 and captions.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-linux64/chrome} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; JOBS=${JOBS:-4}; mkdir -p work
[ ! -d "$ROOT/node-v22.24.0-linux-x64" ] || export PATH="$ROOT/node-v22.24.0-linux-x64/bin:$PATH" # node fetched by setup.sh
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then cd "$ROOT/sound"
  if [ -n "$REMAKE" ]; then
    "$PY" narration.py                     # voice.wav and timeline.json (start and end of every line)
    "$PY" mix.py                           # music, effects and voice: mix.wav
    ffmpeg -y -loglevel error -i mix.wav -af "volume=6.8dB,aresample=192000,alimiter=limit=0.84:attack=3:release=80:level=false,aresample=48000" -c:a pcm_s16le ../work/final.wav
  else
    ffmpeg -y -loglevel error -i ../audio/final-mix.flac -c:a pcm_s16le ../work/final.wav
  fi
  python3 captions.py; mv captions.srt ../captions.srt; cd "$ROOT"
fi

if want render; then
  # 6,154 frames in 26 pieces of 240 (the last is shorter). The first piece is drawn twice, see "Why the opening is made twice" in BUILD.md.
  draw(){ [ -f "work/$1.mp4" ] || { FIRST_OPENING=$4 node src/render.mjs video "work/$1.part.mp4" $2 $3 > "work/$1.log" && mv "work/$1.part.mp4" "work/$1.mp4"; }; }
  export -f draw
  { echo "first0 0 240 1"
    for f in 0 60 120 180; do echo "title$f $f $((f+60))"; done
    for ((f=240;f<6154;f+=240)); do e=$((f+240)); [ $e -le 6154 ] || e=6154; echo "p$(printf %05d $f) $f $e"; done
  } | xargs -P "$JOBS" -L1 bash -c 'set -euo pipefail; draw "$1" "$2" "$3" "${4:-}"' _
fi

if want encode; then cd work
  X="-c:v libx264 -preset medium -crf 20 -threads 6 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709"
  # 1. the whole film with the first opening
  { echo "file 'first0.mp4'"; for ((f=240;f<6154;f+=240)); do printf "file 'p%05d.mp4'\n" $f; done; } > all.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i all.txt -i final.wav -map 0:v -map 1:a $X -c:a aac -b:a 256k -shortest -movflags +faststart whole.mp4
  #    The published AAC sound is included, because other builds of ffmpeg give slightly different AAC bytes. REMAKE=1 uses the new sound.
  SND=../audio/final-mix.m4a; [ -z "$REMAKE" ] || SND=whole.mp4
  # 2. the opening shot with the topic title: 129 frames, up to the key frame at 5.375 s
  printf "file 'title%s.mp4'\n" 0 60 120 180 > title.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i title.txt -c copy title.mp4
  ffmpeg -y -loglevel error -i title.mp4 -frames:v 129 $X -an head.mp4
  # 3. put it in front of the rest, without encoding again
  ffmpeg -y -loglevel error -ss 5.375 -i whole.mp4 -an -c copy -avoid_negative_ts make_zero tail.mp4
  printf "file head.mp4\nfile tail.mp4\n" > join.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i join.txt -i "$SND" -map 0:v -map 1:a -c copy -movflags +faststart ../michelson-morley.mp4
  cd "$ROOT"; n=$(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 michelson-morley.mp4)
  [ "$n" = 6154 ] || { echo "expected 6154 frames, got $n: the key frame at 5.375 s may have moved, see BUILD.md"; exit 1; }
fi
