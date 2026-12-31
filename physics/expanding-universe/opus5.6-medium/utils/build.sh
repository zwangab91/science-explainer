#!/bin/bash
# Makes the film: ./build.sh        (run ./setup.sh first)
#   REMAKE=1 ./build.sh             first makes again everything that is included: voice, sound, simulation, galaxies, loaf
#   STEP="voice" ./build.sh         runs one step only: voice, sound, sim, galaxies, loaf, render, captions or encode
# Result: expanding-universe.mp4 and expanding-universe.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; J=${JOBS:-4}
cd src; mkdir -p seg loaf/r
want(){ if [ "$STEP" = all ]; then [ -z "${2:-}" ] || [ -n "$REMAKE" ]; else [ "$STEP" = "$1" ]; fi; }

if want voice slow; then $PY vo.py; ffmpeg -loglevel error -y -i audio/vo.wav -c:a flac -compression_level 8 audio/vo.flac; fi      # narration and cues.json
if want sound slow; then
  [ -f audio/vo.wav ] || ffmpeg -loglevel error -y -i audio/vo.flac audio/vo.wav
  $PY audio.py; ffmpeg -loglevel error -y -i audio/mix.wav -c:a flac -sample_fmt s32 -compression_level 8 audio/mix.flac            # music, effects, voice
fi
if want sim slow; then (cd sim && $PY nb.py); $PY world.py; $PY mapcache.py; fi                                                     # gravity simulation
if want galaxies slow; then
  for k in mw an fo g3; do $PY hero.py $k; done
  for k in 0 1 2 3; do $PY atlas.py $k & done; wait; $PY atlas_pack.py
fi
if want loaf slow; then
  export TH=2; $PY loaf/bg.py
  $PY loaf/loaf.py 1280 20 loaf/r/ $(seq 1 2 94) & a=$!; $PY loaf/loaf.py 1280 20 loaf/r/ $(seq 2 2 94) & b=$!; wait $a; wait $b      # the loaf rising
  $PY loaf/loaf.py 1920 32 loaf/s_ 0 95; mv loaf/s_000.jpg loaf/lo.jpg; mv loaf/s_095.jpg loaf/hi.jpg                                 # before and after
  CL=1 $PY loaf/loaf.py 860 24 loaf/c_ 0 95; mv loaf/c_000.jpg loaf/c0.jpg; mv loaf/c_095.jpg loaf/c1.jpg                             # raisin close-ups
fi
if want render; then # 32 parts of 240 frames; a part that exists is skipped, so an interrupted run can go on
  seq 0 31 | LP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 xargs -P$J -I{} $PY seg.py {} 7673
fi
if want captions; then $PY srt.py; mv "The Expanding Universe.srt" ../expanding-universe.srt; fi
if want encode; then # join, bring the sound to -14.5 LUFS, encode
  for k in $(seq -f %03g 0 31); do echo "file 'seg/$k.mp4'"; done > list.txt
  L=$(ffmpeg -hide_banner -i audio/mix.flac -af loudnorm=print_format=json -f null - 2>&1 | grep '"input_i"' | tr -dc '0-9.-')
  G=$(python3 -c "print(-14.5-($L))")
  ffmpeg -loglevel error -y -f concat -i list.txt -i audio/mix.flac -map 0:v -map 1:a -af "volume=${G}dB,alimiter=limit=0.84:level=0,aresample=48000" -c:v libx264 -preset medium -crf 19 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart -shortest ../expanding-universe.mp4
fi
