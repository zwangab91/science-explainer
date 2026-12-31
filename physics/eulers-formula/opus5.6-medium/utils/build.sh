#!/bin/bash
# Makes the film from start to finish. Plain run: uses the saved voice, sound and walker model.
# REMAKE=1 bash build.sh also makes those again from the scripts (run "bash setup.sh all" first).
# FRAMES="0 1680 3000" bash build.sh draws only those frames, for a test.
set -e; cd "$(dirname "$0")"; R=$PWD; PY="$R/venv/bin/python"; [ -d dl/node ] && export PATH="$R/dl/node/bin:$PATH"; export CHROME="${CHROME:-$R/dl/chrome-headless-shell-linux64/chrome-headless-shell}"; cd src; mkdir -p out web/m
if [ "$REMAKE" = 1 ]; then
 "$PY" script.py; "$PY" tts.py                                  # script.json, out/vo.wav, web/timeline.json
 "$PY" walker.py                                                # web/m/walker.glb
 (cd web && node render.mjs out=../out/ev w=320 list=1 shots=../events.json)   # shot times and footsteps, for the sound
 "$PY" check.py                                                 # check.txt, the check of the mathematics
 "$PY" audio.py                                                 # out/mix.wav
 rm -f out/mix.m4a
else
 ffmpeg -y -loglevel error -i ../recorded/narration.flac out/vo.wav; ffmpeg -y -loglevel error -i ../recorded/mix.flac -c:a pcm_s24le out/mix.wav; cp ../recorded/final-mix.m4a out/mix.m4a
fi
"$PY" srt.py
if [ -n "$FRAMES" ]; then cd web; for i in $FRAMES; do node render.mjs out=../fr w=1920 fps=24 start=$("$PY" -c "print($i/24)") end=$("$PY" -c "print(($i+1)/24)"); done; exit; fi
bash render.sh; "$PY" glitch.py; bash finish.sh
