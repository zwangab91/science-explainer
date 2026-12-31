#!/usr/bin/env bash
# Makes the film from start to finish. Run setup.sh first. Finished pieces are kept, so it can be run again after a stop.
#   REMAKE=1  also remake the narration, music, mix, subtitles, the face on the lamp wall and (if setup.sh had GPT2=1) the letter figures
#   WORK=dir  where to work (default build/)     JOBS=n  parallel workers (default 4)     PREP=1  stop before drawing
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; WORK="${WORK:-$ROOT/build}"; JOBS="${JOBS:-4}"; REMAKE="${REMAKE:-0}"
PY="$ROOT/tools/venv/bin/python"; export PATH="$ROOT/tools/node/bin:$PATH" CHROME="${CHROME:-$ROOT/tools/chrome-headless-shell-linux64/chrome-headless-shell}"
export CHROME_ARGS="${CHROME_ARGS:---enable-unsafe-swiftshader --ignore-gpu-blocklist --font-render-hinting=none --disable-lcd-text --force-color-profile=srgb}"
mkdir -p "$WORK"; WORK="$(cd "$WORK" && pwd)"; cd "$WORK"; mkdir -p out seg fr st geo
cp -r "$ROOT"/src/*.py "$ROOT"/src/{sim,weblet,fonts} .; mkdir -p web; (cd "$ROOT/src/web"; cp -r a ./*.js ./*.mjs ./*.html ./*.json "$WORK/web/"); ln -sfn "$ROOT/src/web/node_modules" web/node_modules; ln -sfn ../web/node_modules weblet/node_modules; ln -sfn "$ROOT/tools/models" models
cp "$ROOT"/data/maps/*.parquet sim/; for f in "$ROOT"/data/geo/*.gz; do gunzip -c "$f" > "geo/$(basename "$f" .gz)"; done
cp "$ROOT/data/timeline.json" web/; cp "$ROOT/data/face.png" st/; cp "$ROOT/data/film.srt" out/
all(){ local r=0 p; for p in "$@"; do wait "$p" || r=1; done; return $r; }

echo "== 1. narration, music, mix"
for a in vo music; do ffmpeg -v error -y -i "$ROOT/data/$a.flac" -c:a pcm_s16le out/$a.wav; done
ffmpeg -v error -y -i "$ROOT/data/mix.flac" -c:a pcm_s24le out/mix.wav
if [ "$REMAKE" = 1 ]; then "$PY" script.py; "$PY" tts.py; "$PY" mkq.py; "$PY" srt.py
  if [ -f "$ROOT/tools/data/gpt2-pytorch_model.bin" ]; then ln -sf "$ROOT"/tools/data/gpt2* sim/; "$PY" letters.py; fi; "$PY" audio.py; fi
cp web/timeline.json weblet/

echo "== 2. compile"
for p in map fork wall; do g++ -O3 -march=native -ffast-math -fopenmp -o sim/$p sim/$p.cpp; done

echo "== 3. split the world in half 23 times, prepare the maps"
if [ ! -f sim/ready ] && [ -f "$ROOT/tools/data/k.gpkg" ]; then
  (cd sim && [ -f hex.npy ] || "$PY" kontur.py "$ROOT/tools/data/k.gpkg")
  "$PY" sim/land.py & a=$!; "$PY" sim/city.py & b=$!; all $a $b; "$PY" sim/kd.py; touch sim/ready
fi
[ -f sim/kd.json ] || cp "$ROOT/data/kd.json" sim/
[ -f seg/pope.json ] || cp "$ROOT/data/pope.json" seg/
[ "${PREP:-0}" = 1 ] && exit 0

echo "== 4. map shots (about 10 minutes)"
for s in A P Z; do [ -f seg/$s.mkv ] || { "$PY" mapdrv.py $s 1920 seg/tmp.mkv; mv seg/tmp.mkv seg/$s.mkv; }; done

echo "== 5. forking roads"
if [ ! -f seg/F.mkv ]; then P=(); for k in 0 1 2 3; do OMP_NUM_THREADS=1 "$PY" forkdrv.py 1920 seg/F$k.mkv $k/4 & P+=($!); done; all "${P[@]}"
  for k in 0 1 2 3; do echo "file 'F$k.mkv'"; done > seg/F.txt; ffmpeg -v error -y -f concat -safe 0 -i seg/F.txt -c copy seg/F.mkv; fi

echo "== 6. the square and the letters"
draw(){ # folder out start end
  local P=() k; for ((k=0;k<JOBS;k++)); do (cd $1; for try in 1 2 3; do node render.mjs out=../fr/$2 w=1920 fps=24 start=$3 end=$4 n=$JOBS k=$k && exit 0; done; exit 1) > seg/$2.$k.log 2>&1 & P+=($!); done; all "${P[@]}"; }
draw web crowd 0 14.6; draw web crowd 57.3 94.6; draw web crowd 197.3 204.8; draw weblet let 129.5 186.1
if [ "$REMAKE" = 1 ]; then (cd web; node face.mjs; node render_face.mjs out=../st/face w=1280 list=92); "$PY" -c "from PIL import Image;Image.open('st/face/t092.00.jpg').save('st/face.png')"; fi

echo "== 7. wall of lamps (uses the music, the voice and the first map shot)"
[ -f seg/W.mkv ] || { "$PY" walldrv.py 1920 seg/tmp.mkv; mv seg/tmp.mkv seg/W.mkv; }

echo "== 8. words, joins, encoding"
B=(0 1294 1941 2588 3882 4529 5176); P=(); for k in 0 1 2 3 4 5; do "$PY" compose.py out/c$k.mp4 ${B[k]} ${B[k+1]} & P+=($!); done; all "${P[@]}"
for k in 0 1 2 3 4 5; do echo "file 'c$k.mp4'"; done > out/c.txt
S="$ROOT/data/final-mix.m4a"; A=(-c:a copy); [ "$REMAKE" = 1 ] && { S=out/mix.wav; A=(-af volume=-1.2dB -c:a aac -b:a 256k -ar 48000); }
ffmpeg -v error -y -f concat -safe 0 -i out/c.txt -i "$S" -map 0:v -map 1:a -c:v copy "${A[@]}" -movflags +faststart "out/What Is a Bit.mp4"
cp out/film.srt "out/What Is a Bit.srt"; echo "done: $WORK/out/What Is a Bit.mp4"
