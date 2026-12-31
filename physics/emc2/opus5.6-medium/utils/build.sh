#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh    also records the narration again and rebuilds the sound
#   STILLS=1 ./build.sh    also draws the 43 Blender pictures again (about 45 minutes)
#   STEP=sound ./build.sh  runs one step only: stills, sound, render or encode
#   CHROME=/path/to/chrome-headless-shell   uses another browser;  WORKERS=4 sets how many draw at once
# Result: emc2.mp4 and emc2.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; STILLS=${STILLS:-}; W=${WORKERS:-4}
mkdir -p work/frames src/sound/out
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want stills && [ -n "$STILLS" ]; then
  # Blender (Cycles) pictures: the paper clip, the tea close up, and the balance at 41 tilts, 0 to 6.6 degrees
  A=$(python3 -c "print(','.join('%.3f'%(i*.165) for i in range(41)))")
  # (one=1 skips pictures already in work/stills, so a stopped run can be continued)
  mkdir -p work/stills
  (cd src/stills
   "$PY" clip.py spp=48 out="$ROOT/work/stills/clip"
   "$PY" tea.py spp=48 ang=6 shot=close out="$ROOT/work/stills/close"
   "$PY" tea.py spp=20 ang="$A" shot=wide out="$ROOT/work/stills/wide" one=1)
  cp work/stills/*.jpg src/web/pl/
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    (cd src/sound; "$PY" tts.py; cp timeline.json ../web/)      # narration: out/vo.wav, and the line times timeline.json
    (cd src/web; node render.mjs ev=../sound/events.json w=480)  # effect times, read out of the animation: events.json
    (cd src/sound; "$PY" audio.py)                               # music, effects and voice: out/mix.wav
    ffmpeg -y -loglevel error -i src/sound/out/mix.wav -af "volume=6.2dB,alimiter=limit=0.84:attack=3:release=60:level=disabled" -ar 48000 src/sound/out/m.wav
  else
    ffmpeg -y -loglevel error -i audio/final-mix.flac src/sound/out/m.wav
  fi
  (cd src/sound; python3 srt.py); cp src/sound/out/emc2.srt emc2.srt
fi

if want render; then
  # 216.54 s at 30 per second: 6,496 pictures. Worker k draws every W-th one. Pictures already in work/frames are kept.
  p=(); for ((k=0;k<W;k++)); do (cd src/web; exec node render.mjs out="$ROOT/work/frames" fps=30 start=0 end=216.54 n=$W k=$k) & p+=($!); done
  for q in "${p[@]}"; do wait "$q"; done
fi

if want encode; then
  # Both thread counts are fixed (the values a 4-core machine picks), because the film grain and the encoder depend on them.
  ffmpeg -y -loglevel error -filter_threads 5 -framerate 30 -i work/frames/%06d.jpg -i src/sound/out/m.wav -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p,noise=alls=2:allf=t" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset medium -crf 17 -threads 6 -c:a aac -b:a 256k -shortest -movflags +faststart emc2.mp4
fi
