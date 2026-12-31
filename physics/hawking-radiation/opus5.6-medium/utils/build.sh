#!/bin/bash
# Makes the film from start to finish (run setup.sh first). Usage:
#   bash build.sh                whole film, using the recorded narration and the published sound
#   REMAKE=1 bash build.sh       also speaks the narration again and makes the music, effects and mix again (needs VOICE=1 bash setup.sh)
#   REMAKE=sound bash build.sh   keeps the recorded narration, makes music, effects and mix again
#   STOP=prepare bash build.sh   stops before the long render
#   PIECES="0 5 58" bash build.sh   draws only these two-second pieces, then stops
# The render can be stopped and started again: finished two-second pieces are kept in out/seg.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
PY=venv/bin/python; REMAKE=${REMAKE:-}
mkdir -p assets out/voice out/seg
step(){ echo "== $(date +%T) $*"; }

step "1 compile the water, the black hole and the camera finish"
# The film was compiled for Intel Ice Lake servers. A processor with the same instructions gives the identical film;
# on any other one the code is compiled for that processor and the last digits of the rounding differ.
if [ -z "${MARCH:-}" ]; then MARCH=native; grep -qw avx512_vbmi2 /proc/cpuinfo && grep -qw vaes /proc/cpuinfo && grep -qw sha_ni /proc/cpuinfo && grep -qw avx512_vnni /proc/cpuinfo && grep -qw wbnoinvd /proc/cpuinfo && grep -qw GenuineIntel /proc/cpuinfo && MARCH=icelake-server; fi
echo "compiling for $MARCH"
gcc -O3 -march=$MARCH -ffast-math -fno-finite-math-only -shared -fPIC -o src/libbh.so src/bh.c -lm
gcc -O3 -march=$MARCH -ffast-math -shared -fPIC -o src/libpost.so src/post.c -lm
g++ -O3 -march=$MARCH -ffast-math -shared -fPIC -o src/liblake.so src/lake.cpp
g++ -O3 -march=$MARCH -ffast-math -shared -fPIC -o src/liblake_first.so src/lake_first.cpp # see BUILD.md, "Two versions of the water code"

step "2 prepare sky, stars, colours, foam and the Big Bang afterglow"
$PY src/prep.py
$PY src/cube.py
$PY src/prep2.py
$PY -c "import sys;sys.path.insert(0,'src');import lake"

step "3 narration"
if [ "$REMAKE" = 1 ]; then $PY src/tts.py
else for f in recorded/voice/*.flac; do ffmpeg -v error -y -i "$f" -c:a pcm_s16le "out/voice/$(basename "$f" .flac).wav"; done; fi

step "4 music, effects, mix and captions"
if [ -n "$REMAKE" ]; then $PY src/audio.py; ffmpeg -v error -y -i out/mix.wav -c:a aac -aac_coder fast -b:a 256k out/mix.m4a
else cp recorded/mix.m4a out/mix.m4a; fi # the compressed sound of the published film
$PY src/srt.py
[ "${STOP:-}" = prepare ] && exit 0

step "5 render 6645 frames as 139 two-second pieces"
case " ${PIECES:-58} " in *" 58 "*) LAKE=liblake_first.so $PY src/seg.py 58;; esac
$PY src/seg.py ${PIECES:-}
[ -n "${PIECES:-}" ] && exit 0
[ "$(ls out/seg/*.mp4 | wc -l)" = 139 ] || { echo "some pieces are missing, run build.sh again"; exit 1; }

step "6 join picture and sound"
for f in out/seg/*.mp4; do echo "file 'seg/$(basename "$f")'"; done > out/pieces.txt
ffmpeg -v error -y -f concat -safe 0 -i out/pieces.txt -i out/mix.m4a -map 0:v -map 1:a -c copy -movflags +faststart out/hawking-radiation.mp4
step "done: out/hawking-radiation.mp4 and out/captions.srt"
echo "checksums of the picture and sound in the published film:"
echo "  0,v,MD5=974fcd64398e4d02966ab53b15f55841"; echo "  1,a,MD5=8913daf285c25a141c47451fa88f23c2"
echo "yours:"; ffmpeg -v error -i out/hawking-radiation.mp4 -map 0 -c copy -f streamhash -hash md5 -
