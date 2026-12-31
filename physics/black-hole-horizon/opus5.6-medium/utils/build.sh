#!/bin/bash
# Makes the film from start to finish. Usage:
#   bash build.sh            whole film, using the recorded narration and the saved sound mix
#   REMAKE=1 bash build.sh   also speaks the narration again and makes the music, effects and mix again
#   REMAKE=sound bash build.sh   keeps the recorded narration, makes music, effects and mix again
#   STOP=prepare bash build.sh   stops before the long render
# The render can be stopped and started again: finished two-second pieces are kept in out/seg.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
PY=venv/bin/python; REMAKE=${REMAKE:-}
mkdir -p assets out/voice out/seg
step(){ echo "== $(date +%T) $*"; }

step "1 compile the ray tracer and the camera finish"
# The film was compiled for Intel Sapphire Rapids. A processor with the same instructions gives the identical film;
# on any other one the code is compiled for that processor and the last digits of the rounding differ.
if [ -z "${MARCH:-}" ]; then MARCH=native; grep -qw avx512_fp16 /proc/cpuinfo && grep -qw avx_vnni /proc/cpuinfo && grep -qw amx_tile /proc/cpuinfo && MARCH=sapphirerapids; fi
echo "compiling for $MARCH"
gcc -O3 -march=$MARCH -ffast-math -fno-finite-math-only -shared -fPIC -o src/libbh.so src/bh.c -lm
gcc -O3 -march=$MARCH -ffast-math -shared -fPIC -o src/libpost.so src/post.c -lm

step "2 prepare sky, stars, gas texture and colours"
$PY src/prep.py

step "3 narration"
if [ "$REMAKE" = 1 ]; then $PY src/tts.py af_heart 0.97
else for f in recorded/voice/*.flac; do ffmpeg -v error -y -i "$f" -c:a pcm_s16le "out/voice/$(basename "$f" .flac).wav"; done; fi

step "4 music, effects and mix"
if [ -n "$REMAKE" ]; then # the mix comes out identical; the last sound compression can differ slightly with the ffmpeg build
  $PY src/audio.py; $PY src/mix.py; ffmpeg -v error -y -i out/mix.wav -af volume=-0.7dB -c:a aac -b:a 320k out/mix.m4a
else cp recorded/mix.m4a out/mix.m4a; fi # the compressed sound of the published film
$PY src/srt.py
[ "${STOP:-}" = prepare ] && exit 0

step "5 render 5976 frames as 125 two-second pieces"
$PY src/seg.py
[ "$(ls out/seg/*.mp4 | wc -l)" = 125 ] || { echo "some pieces are missing, run build.sh again"; exit 1; }

step "6 join picture and sound"
for f in out/seg/*.mp4; do echo "file '$PWD/$f'"; done > out/pieces.txt
ffmpeg -v error -y -f concat -safe 0 -i out/pieces.txt -i out/mix.m4a -map 0:v -map 1:a -c copy -t 249 \
  -metadata title="Falling Into a Black Hole" -movflags +faststart out/falling-into-a-black-hole.mp4
step "done: out/falling-into-a-black-hole.mp4 and out/captions.srt"
echo "checksums of the picture and sound in the published film:"
echo "  0,v,MD5=63321689135f214f692d4e334b818739"; echo "  1,a,MD5=ca30cccbca85f9dab0b568523c79178f"
echo "yours:"; ffmpeg -v error -i out/falling-into-a-black-hole.mp4 -map 0:v -map 0:a -c copy -f streamhash -hash md5 -
