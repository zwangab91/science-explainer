#!/bin/bash
# Makes the film from start to finish. Plain run: uses the saved voice, sound, textures and 3D models.
# REMAKE=1 bash build.sh also makes those again from the scripts (run "bash setup.sh all" first).
# FRAMES="0 1680 3000" bash build.sh renders only those frames, for a test.
set -e; cd "$(dirname "$0")"; R=$PWD; PY=$R/venv/bin/python; export CHROME=${CHROME:-$R/dl/chrome-headless-shell-linux64/chrome-headless-shell}; cd src; mkdir -p out
if [ "$REMAKE" = 1 ]; then
 $PY script.py; $PY tts.py                 # script.json, out/vo.wav, web/timeline.json
 $PY audio.py                              # out/mix.wav
 $PY tex.py; $PY get_terrain.py            # web/tex, web/m/schie.bin
 $PY shed.py 12; $PY lmpack.py; $PY man.py # web/m/shed.glb and light maps, web/m/man.glb
else
 ffmpeg -y -loglevel error -i ../recorded/narration.flac out/vo.wav; ffmpeg -y -loglevel error -i ../recorded/mix.flac -c:a pcm_s24le out/mix.wav
fi
$PY srt.py; $PY figures.py
if [ -n "$FRAMES" ]; then cd web; for i in $FRAMES; do node render.mjs out=../fr w=1920 fps=24 start=$($PY -c "print($i/24)") end=$($PY -c "print(($i+1)/24)"); done; exit; fi
bash render.sh; $PY glitch.py; bash finish.sh
