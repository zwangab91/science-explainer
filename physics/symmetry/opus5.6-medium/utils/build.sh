#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also records the narration again, reruns the simulations and rebuilds the sound mix
#   STEP="sound" ./build.sh   runs one step only: sound, simulate, render or encode
#   CHROME=/path/to/chrome    uses another Chrome
# Result: symmetry.mp4 and symmetry.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-linux64/chrome} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; mkdir -p work/parts
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then
  if [ -n "$REMAKE" ]; then
    $PY src/voice.py        # narration line by line: audio/vo.wav, and the line times src/cues.json
    $PY -c "import json;c=json.load(open('src/cues.json'));c['END']['s']=251.4;json.dump(c,open('src/cues.json','w'),indent=0)"   # hold the last picture longer
    $PY src/patch_vo.py     # says the years and "Noether" properly (3 lines), fitted to the same places
    $PY src/patch2.py       # the corrected superconductor line, fitted to the same place
    $PY src/music.py        # music, effects and voice: audio/mix.wav
  else
    ffmpeg -y -loglevel error -i audio/final-mix.flac -c:a pcm_s24le audio/mix.wav
  fi
  $PY src/srt.py            # captions from the line times: symmetry.srt
fi

if want simulate && [ -n "$REMAKE" ]; then
  $PY src/flake.py big 1 0.4 0.001 20000 300   # grown snowflake: assets/flake_big.png
  $PY src/mag.py                               # field of the whole and the cut magnet: assets/mag.json
  $PY src/phys.py                              # superconductor field and compass needles: assets/sup.json, needles.bin, needles.json
fi

if want render; then
  # 7,542 frames in 40 parts of 189, four at a time. The part boundaries are those of the original. Finished parts are kept.
  part(){ e=$(($1+189)); [ $e -gt 7542 ] && e=7542; f=$(printf %05d $1); [ -f work/parts/$f.mp4 ] || { node src/render.mjs clip work/parts/$f.tmp.mp4 1920 $1 $e 30 > work/parts/$f.log 2>&1 && mv work/parts/$f.tmp.mp4 work/parts/$f.mp4; }; }
  export -f part; seq 0 189 7541 | xargs -P 4 -I{} bash -c 'part {}'
fi

if want encode; then
  for i in $(seq 0 189 7541); do printf "file 'parts/%05d.mp4'\n" $i; done > work/list.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i work/list.txt -i audio/mix.wav -i symmetry.srt -map 0:v -map 1:a -map 2:s -c:v libx264 -preset veryfast -crf 20 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -c:s mov_text -metadata:s:s:0 language=eng -disposition:s:0 0 -t 251.4 -movflags +faststart symmetry.mp4
fi
