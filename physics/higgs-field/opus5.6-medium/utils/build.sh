#!/bin/bash
# Makes the film from start to finish: bash build.sh       (run bash setup.sh first)
#   REMAKE=1 bash build.sh    also records the narration again and rebuilds the sound
#   STILLS=1 bash build.sh    also draws the 4 Blender pictures again (about 18 minutes)
#   STEP=sound bash build.sh  runs one step only: stills, sound, render or encode
#   CHROME=/path/to/chrome-headless-shell   uses another browser
# Result: higgs-field.mp4 and higgs-field.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ ! -d node-v22.24.0-linux-x64 ] || export PATH="$ROOT/node-v22.24.0-linux-x64/bin:$PATH"
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; STILLS=${STILLS:-}
mkdir -p work/frames src/sound/out src/sound/v1
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want stills && [ -n "$STILLS" ]; then
  # Blender (Cycles): the apple alone on a clear background, the apple on the scale, the empty table, the apple on the table
  mkdir -p work/stills
  (cd work/stills
   "$PY" ../../src/stills/apple.py what=cut res=2160 spp=40 th=2 & a=$!
   "$PY" ../../src/stills/apple.py what=scale res=1080 spp=64 th=2
   "$PY" ../../src/stills/apple.py what=table res=1080 spp=48 th=2
   "$PY" ../../src/stills/apple.py what=both res=1080 spp=64 th=2
   wait $a
   "$PY" ../../src/stills/ratio.py)      # the apple's shadow on its own: both.png divided by table.png
  cp work/stills/{cut,scale,table,both}.png work/stills/ratio.jpg src/web/pl/
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    (cd src/sound
     "$PY" tts.py      # whole narration from script_first_cut.py: v1/vo.wav and the line times v1/timeline.json
     "$PY" fix20.py    # line 20 again, in its corrected wording from script.py: out/vo.wav, timeline.json
     "$PY" audio.py    # music, effects and voice: out/mix.wav
     cp timeline.json ../web/
     ffmpeg -y -loglevel error -i out/mix.wav -af "volume=7.2dB,alimiter=limit=0.84:level=false" -ar 48000 out/final.wav
     ffmpeg -y -loglevel error -i out/final.wav -t 217.363 -c:a aac -b:a 256k out/final.m4a)
  else
    cp audio/final-mix.m4a src/sound/out/final.m4a   # the published film's own compressed sound
  fi
  (cd src/sound; python3 srt.py); cp src/sound/out/film.srt higgs-field.srt
fi

if want render; then
  # 6,521 pictures (217.37 s at 30 per second), split over four browsers exactly as in the original run. Keep this split: in the
  # scene from 36.9 to 45 s, which of two see-through layers is drawn on top depends on the picture the same browser drew before.
  # Pictures already in work/frames are kept, so a stopped run can be continued.
  draw(){ (cd src/web; exec node render.mjs out="$ROOT/work/frames" fps=30 start=$1 end=$2 n=$3 k=$4); }
  (set -e; draw 0 36.9 1 0; draw 206 217.37 1 0) & p=($!)
  for k in 0 1 2; do draw 36.9 206 3 $k & p+=($!); done
  for q in "${p[@]}"; do wait "$q"; done
fi

if want encode; then
  # Both thread counts are fixed to what a 4-core machine picks, because the colour conversion and the encoder depend on them.
  ffmpeg -y -loglevel error -filter_threads 5 -framerate 30 -i work/frames/%06d.jpg -i src/sound/out/final.m4a -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:v libx264 -preset fast -crf 17 -threads 6 -c:a copy -movflags +faststart -t 217.363 higgs-field.mp4
fi
