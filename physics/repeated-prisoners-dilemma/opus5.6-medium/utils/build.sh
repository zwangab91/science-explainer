#!/usr/bin/env bash
# Makes the film from start to finish. Run setup.sh first. Resumable: frames already drawn are kept.
#   ./build.sh                      the whole film, using the recorded narration and results in data/
#   REMAKE=1 ./build.sh             also remake the tournament, grid, people, narration, timing and sound mix (needs SOURCES=1 ./setup.sh)
#   REMAKE=1 STOP=draw ./build.sh   the same, stopping before the frames
#   FRAMES=0,24,480 ./build.sh      draw only these frame numbers (24 a second) and stop
#   WORK=dir  where to work (default build/)    JOBS=n  render workers (default 4)
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; WORK="${WORK:-$ROOT/build}"; JOBS="${JOBS:-4}"; REMAKE="${REMAKE:-0}"; FRAMES="${FRAMES:-}"
PY="$ROOT/tools/venv/bin/python"; export CHROME="${CHROME:-$ROOT/tools/chrome-headless-shell-linux64/chrome-headless-shell}"
mkdir -p "$WORK"/{out,web/a,fr,sim}; WORK="$(cd "$WORK" && pwd)"; cd "$WORK"
cp "$ROOT"/src/*.py .; cp "$ROOT"/src/sim/* sim/; (cd "$ROOT/src/web" && cp *.js *.mjs *.html *.json "$WORK/web/")
ln -sfn "$ROOT/src/web/node_modules" web/node_modules; ln -sfn "$ROOT/tools/models" models

echo "== 1. tournament, grid and people"
if [ "$REMAKE" = 1 ]; then
  make -s -C "$ROOT/tools/TourExec" bin/libstrategies.so || make -s -C "$ROOT/tools/TourExec"
  cp "$ROOT/tools/TourExec/bin/libstrategies.so" sim/A.so; cp sim/A.so sim/B.so; gcc -O2 sim/tourney.c -o sim/tourney -ldl
  (cd sim; for k in 0 1 2 3; do ./tourney "$PWD/A.so" "$PWD/B.so" $((k*250)) 250 r$k.csv m$k.bin & done; wait
   "$PY" an.py; "$PY" data.py)
  "$PY" conv.py "$ROOT/tools/rocketbox"
else cp "$ROOT"/data/data.json web/; cp "$ROOT"/data/people/* web/a/; fi

echo "== 2. narration, timing, subtitles"
if [ "$REMAKE" = 1 ]; then "$PY" tts.py
else cp "$ROOT/data/timeline.json" web/; ffmpeg -v error -y -i "$ROOT/data/vo.flac" -c:a pcm_s16le out/vo.wav; fi
"$PY" srt.py

echo "== 3. music, effects and mix"
if [ "$REMAKE" = 1 ]; then "$PY" audio.py; else ffmpeg -v error -y -i "$ROOT/data/mix.flac" -c:a pcm_s16le out/mix.wav; fi
[ "${STOP:-}" = draw ] && exit 0

echo "== 4. draw the frames"
if [ -n "$FRAMES" ]; then
  for f in ${FRAMES//,/ }; do (cd web && node render.mjs out="$WORK/fr" w=1920 fps=24 start="$(awk "BEGIN{printf \"%.9f\",$f/24}")" end="$(awk "BEGIN{printf \"%.9f\",($f+1)/24}")"); done
  echo "frames are in $WORK/fr"; exit; fi
P=(); for ((k=0;k<JOBS;k++)); do
  (cd web && for try in 1 2 3; do node render.mjs out="$WORK/fr" w=1920 fps=24 start=0 end=239.54 n="$JOBS" k="$k" && exit 0; done; exit 1) > "fr.log$k" 2>&1 & P+=($!); done
for p in "${P[@]}"; do wait "$p"; done
N=$(ls fr/*.jpg | wc -l); [ "$N" = 5749 ] || { echo "expected 5749 frames, found $N"; exit 1; }

echo "== 5. encode"
bash "$ROOT/src/encode.sh" fr out/mix.wav "out/The Repeated Prisoner's Dilemma.mp4"
cp out/film.srt "out/The Repeated Prisoner's Dilemma.srt"; echo "done: $WORK/out/The Repeated Prisoner's Dilemma.mp4"
