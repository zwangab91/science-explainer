#!/bin/bash
# Makes the film from start to finish. Plain run: uses the saved voice, sound, textures and 3D models.
# REMAKE=1 bash build.sh also makes those again from the scripts (run "bash setup.sh all" first).
# FRAMES="0 1680 3000" bash build.sh draws only those frames, for a test.
set -e; cd "$(dirname "$0")"; R=$PWD; PY="$R/venv/bin/python"; export CHROME="${CHROME:-$R/dl/chrome-headless-shell-linux64/chrome-headless-shell}"; cd src; mkdir -p out web/m web/tex
if [ "$REMAKE" = 1 ]; then
 "$PY" phys.py                                                  # phys.json, the check of the physics
 "$PY" script.py; "$PY" tts.py                                  # script.json, out/vo.wav, web/timeline.json
 "$PY" audio.py                                                 # out/mix.wav
 "$PY" tex.py                                                   # web/tex
 "$PY" hall.py; "$PY" bake.py sky 72; "$PY" bake.py sun 48      # hall.npz, bake_sky.npy, bake_sun.npy
 "$PY" pack.py bake_sky.npy bake_sun.npy 2; "$PY" people.py     # web/m/hall.bin, web/m/people.glb
else
 ffmpeg -y -loglevel error -i ../recorded/narration.flac out/vo.wav; ffmpeg -y -loglevel error -i ../recorded/mix.flac -c:a pcm_s24le out/mix.wav
fi
"$PY" srt.py
if [ -n "$FRAMES" ]; then cd web; for i in $FRAMES; do node render.mjs out=../fr w=1920 fps=24 start=$("$PY" -c "print($i/24)") end=$("$PY" -c "print(($i+1)/24)"); done; exit; fi
bash render.sh; "$PY" glitch.py; bash finish.sh
