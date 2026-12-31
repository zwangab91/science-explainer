#!/bin/bash
# Makes the film from start to finish: bash build.sh          (run setup.sh first)
#   REMAKE=1   also run the light simulation, record the narration and rebuild the sound (otherwise the shipped ones are used)
#   STILLS=1   also render the Blender stills again (about 20 minutes)
#   STEP=...   one step only: stills, sound, people, render or encode
#   WORKERS=4  browsers drawing at once
# Result: Lasers.mp4 and Lasers.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; . ./env.sh
STEP=${STEP:-all}; REMAKE=${REMAKE:-}; STILLS=${STILLS:-}; WORKERS=${WORKERS:-4}
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }
cd src; mkdir -p out fr

if want stills && [ -n "$STILLS" ]; then
  B="q=.75 s=24 t=4"
  (cd bl; "$PY" maiman.py q=.8 s=36 t=4                     # the ruby laser, three light passes
   for f in lrrr dome; do "$PY" $f.py $B; done              # mirror tray on the Moon; observatory
   "$PY" desk.py $B sfix=7                                  # bulb and pointer
   for w in bar fibre steel; do "$PY" small.py w=$w $B; done)
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    "$PY" sim.py                 # light in the rod: web/a/simA.json, web/a/simB.json
    "$PY" script.py              # narration text with pauses: script.json
    "$PY" tts.py                 # voice: out/vo.wav, and the sentence times web/timeline.json
    "$PY" audio.py               # music, effects and voice: out/mix.wav
    ffmpeg -y -loglevel error -i out/mix.wav -af volume=-0.7dB -c:a aac -b:a 256k out/final.m4a
  else
    cp ../audio/final-mix.m4a out/final.m4a      # the sound of the published film
  fi
  python3 srt.py; cp out/film.srt ../Lasers.srt  # captions, from web/timeline.json
fi

if want people || want render; then people; fi

if want render; then
  # Two passes, see "Why there are two timing files" in BUILD.md. Frames already in src/fr are kept.
  draw(){ p=(); for ((k=0;k<WORKERS;k++)); do node web/render.mjs out=fr n=$WORKERS k=$k "$@" & p+=($!); done; for q in "${p[@]}"; do wait $q; done; }
  draw frames=0-299,560-3294 tl=timeline-a.json
  draw frames=300-559,3295-5826
  [ "$(ls fr/*.jpg | wc -l)" = 5827 ] || { echo "some frames are missing"; exit 1; }
fi

if want encode; then
  ffmpeg -v error -y -framerate 24 -i fr/%06d.jpg -i out/final.m4a -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -maxrate 20M -bufsize 40M -vf scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a copy -metadata title="Lasers" -movflags +faststart ../Lasers.mp4
fi
