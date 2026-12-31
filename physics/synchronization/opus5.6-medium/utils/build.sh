#!/bin/bash
# Makes the film from start to finish. Plain run: uses the saved voice, sound, textures and simulations.
# REMAKE=1 bash build.sh makes those again too (run "bash setup.sh all" first; needs g++).
# FRAMES="0 1680 3000" bash build.sh draws only those frames, for a test.
set -e; cd "$(dirname "$0")"; R=$PWD; PY=$R/venv/bin/python; export CHROME=${CHROME:-$R/dl/chrome-headless-shell-linux64/chrome-headless-shell}; cd src; mkdir -p out
if [ "$REMAKE" = 1 ]; then
 "$PY" script.py; "$PY" tts.py; "$PY" maps.py    # script.json, out/vo.wav, web/timeline.json, web/maps.json
 bash sims.sh                              # web/sim
 "$PY" tex.py                                # web/tex
 "$PY" audio.py                              # out/mix.wav (reads the simulated ticks)
else
 ffmpeg -y -loglevel error -i ../recorded/narration.flac out/vo.wav; ffmpeg -y -loglevel error -i ../recorded/mix.flac out/mix.wav
fi
"$PY" srt.py
if [ -n "$FRAMES" ]; then cd web; for i in $FRAMES; do node render.mjs out=../fr w=1920 fps=24 start=$("$PY" -c "print($i/24)") end=$("$PY" -c "print(($i+1)/24)"); done; exit; fi
bash render.sh; "$PY" glitch.py; bash finish.sh
