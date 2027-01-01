#!/bin/bash
# Whole film. REMAKE=1 also remakes the narration and the sound mix. STILLS="5 40 72" draws only those seconds (out/st_*.png) and stops.
set -e; cd "$(dirname "$0")"; mkdir -p cache audio seg out sim
python3 gen.py; bash mk.sh
g++ -std=c++17 -O3 -march=native -ffast-math -shared -fPIC vr.cpp -o vr.so
if [ "$REMAKE" = 1 ] || [ ! -f audio/vo.flac ]; then python3 vo.py; else ffmpeg -loglevel error -y -i audio/vo.flac audio/vo.wav; fi
if [ "$REMAKE" = 1 ] || [ ! -f audio/mix.flac ]; then python3 audio.py; REMIX=1; else ffmpeg -loglevel error -y -i audio/mix.flac audio/mix.wav; fi
python3 srt.py
bash sims.sh          # the flows; finished ones are kept
if [ -n "$STILLS" ]; then python3 film.py $STILLS; exit; fi
bash render.sh        # finished two-second pieces are kept
REMIX=$REMIX bash encode.sh
