#!/bin/bash
# Makes "The Hammer and the Feather.mp4" and .srt in this folder. STEP=render|sound|draw|encode runs one step only.
# REMAKE=1 records the narration again and rebuilds the sound; otherwise the recordings in film/audio are used.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; export PATH=$ROOT/venv/bin:$PATH; STEP=${STEP:-all}
want(){ [ $STEP = all ] || [ $STEP = $1 ]; }
if want render; then cd "$ROOT/bl"; mkdir -p ../film/o ../film/cache
  M="python3 moon.py th=2"; E="python3 earth.py th=2"
  # Two queues at once, two threads each. Frames that already exist are skipped, so a stopped build can be continued.
  ( set -e
    $M shot=wide spp=80; $M shot=final spp=80; $M shot=title spp=80
    $M shot=med spp=80; $M shot=low spp=80                          # these two also write the depth pictures
    $M shot=med spp=24 name=am frames=0:54:1:0.0416666667
    $M shot=low spp=24 name=al frames=60:240:1:0.00925925926
    $M shot=med spp=80 clean=1; $M shot=low spp=80 clean=1          # the same views without hammer and feather
    $E shot=fspr spp=20 name=af frames=0:180
    $E shot=floor spp=56 ) & a=$!
  ( set -e
    $E shot=wall spp=48; $E shot=globe spp=48
    for k in big small tied slack brick1 brickG hammer feather; do $E shot=sprites which=$k spp=64; done; $E shot=sprites which=astro spp=48
    $E shot=room spp=56; $E shot=room spp=20 name=ar frames=0:102
    $E shot=tubes spp=64; $E shot=tubes glass=0 spp=48; $E shot=tubeobj spp=20 name=at frames=0:120
    $E shot=paper spp=56 i=0; $E shot=paper spp=20 name=ap frames=0:215
    $E shot=desk spp=64; $E shot=slab spp=56 air=0; $E shot=slab spp=56 air=1 ) & b=$!
  wait $a; wait $b; fi
cd "$ROOT/film"; mkdir -p seg cache audio
if want sound && [ -n "${REMAKE:-}" ]; then python3 vo.py; python3 audio.py; ffmpeg -y -loglevel error -i audio/mix.wav -c:a flac -sample_fmt s32 audio/mix.flac; fi
python3 srt.py; cp "The Hammer and the Feather.srt" "$ROOT/"
if want draw; then seq 0 42 | xargs -P 4 -n 11 python3 seg.py; fi
if want encode; then ./master.sh "$ROOT/The Hammer and the Feather.mp4"; fi
