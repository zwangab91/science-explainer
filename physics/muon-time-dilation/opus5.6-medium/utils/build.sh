#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also downloads the ground heights, bakes the landscape, records the narration and rebuilds the sound
#   STEP=sound ./build.sh     runs one step only: land, sound, render or encode
#   CHROME=/path/to/chrome    uses another Chrome;  JOBS=4 sets how many parts are drawn at once
# Result: time-dilation.mp4 and time-dilation.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export PATH=$ROOT/node/bin:$PATH CHROME=${CHROME:-$ROOT/chrome-linux64/chrome} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; JOBS=${JOBS:-4}; FRAMES=7110
cd src; mkdir -p audio seg
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want land && [ -n "$REMAKE" ]; then      # otherwise the finished files in src/data/ are used
  "$PY" dem.py                              # real ground heights: data/dem2k.bin
  "$PY" bake.py                             # sunset light and mesh: data/terrain.jpg, data/h513.bin
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" vo.py                             # narration: audio/vo.wav, and the timings cues.json
    "$PY" music.py                          # music, effects and voice: audio/mix.wav
    ffmpeg -y -nostdin -loglevel error -i audio/mix.wav -af "volume=3.0dB,alimiter=limit=0.80:level=false" -ar 48000 -c:a aac -b:a 256k -t 237 audio/final.m4a
  else
    cp ../audio/final-mix.m4a audio/final.m4a   # the published film's own sound
  fi
  python3 srt.py; cp muons.srt ../time-dilation.srt    # captions, from cues.json
fi

if want render; then
  # 40 parts of 180 frames (6 seconds). A finished part is marked with .ok and is not drawn again; delete src/seg to start over.
  part(){ i=$1; o=$(printf seg/s%02d.mp4 "$i"); [ -f "$o.ok" ] && return; a=$((i*180)); b=$((a+180)); [ $b -gt $FRAMES ] && b=$FRAMES
    node render.mjs seq "$o" $a $b 30
    [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$o")" = $((b-a)) ] && touch "$o.ok"; }
  export -f part; export FRAMES
  seq ${FIRST:-0} ${LAST:-$(((FRAMES-1)/180))} | xargs -P "$JOBS" -I{} bash -c 'part {}'     # FIRST and LAST: draw only these parts
fi

if want encode; then
  for i in $(seq -f %02g 0 $(((FRAMES-1)/180))); do [ -f seg/s$i.mp4 ] || { echo "part $i is missing, run STEP=render" >&2; exit 1; }; echo "file 'seg/s$i.mp4'"; done > parts.txt
  # The browser's pictures arrive as BT.601 colour; this converts them to BT.709, joins the parts and adds sound and captions.
  ffmpeg -y -nostdin -loglevel error -f concat -safe 0 -i parts.txt -i audio/final.m4a -i muons.srt -map 0:v -map 1:a -map 2 \
    -vf scale=in_color_matrix=bt601:in_range=tv:out_range=tv:out_color_matrix=bt709 -c:v libx264 -preset veryfast -crf 19 -maxrate 9M -bufsize 18M -pix_fmt yuv420p \
    -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -c:s mov_text -metadata:s:s:0 language=eng -disposition:s:0 0 \
    -metadata title="Time Dilation" -movflags +faststart -t 237 ../time-dilation.mp4
  echo "made time-dilation.mp4"
fi
