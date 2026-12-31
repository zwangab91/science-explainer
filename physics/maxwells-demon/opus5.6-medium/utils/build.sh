#!/usr/bin/env bash
# Makes the film from start to finish. Run setup.sh first. Resumable: frames already drawn are kept.
#   ./build.sh                      the whole film, using the recorded narration and simulations in data/
#   REMAKE=1 ./build.sh             also remake simulations, demon shapes, narration, timing, subtitles and sound mix
#   FRAMES=0,24,480 ./build.sh      draw only these frame numbers (24 a second) and stop
#   WORK=dir  where to work (default build/)    JOBS=n  render workers (default 4)
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; WORK="${WORK:-$ROOT/build}"; JOBS="${JOBS:-4}"; REMAKE="${REMAKE:-0}"; FRAMES="${FRAMES:-}"
PY="$ROOT/tools/venv/bin/python"; export CHROME="${CHROME:-$ROOT/tools/chrome-headless-shell-linux64/chrome-headless-shell}"
mkdir -p "$WORK"/{out,web/sim,fr}; WORK="$(cd "$WORK" && pwd)"; cd "$WORK"
cp "$ROOT"/src/*.py .; mkdir -p sim; cp "$ROOT"/src/sim/* sim/; (cd "$ROOT/src/web" && cp *.js *.mjs *.html *.json "$WORK/web/")
ln -sfn "$ROOT/src/web/node_modules" web/node_modules; ln -sfn "$ROOT/tools/models" models

echo "== 1. simulations and demon shapes"
if [ "$REMAKE" = 1 ]; then
  g++ -O3 -march=native sim/gas.cpp -o sim/gas
  # gas: mode(0 demon door, 1 flap) molecules seconds seed output [time after which the door stays open]
  sim/gas 0 80 45 12 web/sim/hook.bin > sim/hook.txt & sim/gas 0 80 70 59 web/sim/sort.bin > sim/sort.txt &
  sim/gas 0 80 80 12 web/sim/open.bin 26 > sim/open.txt & sim/gas 0 80 80 59 web/sim/open2.bin 46.2 > sim/open2.txt &
  wait; sim/gas 1 80 45 24 web/sim/flap.bin > sim/flap.txt
  (cd sim && "$PY" demon.py)
else cp "$ROOT"/data/sim/*.bin web/sim/; cp "$ROOT"/data/{head,horn,torso}.bin web/; fi

echo "== 2. narration, timing, subtitles"
if [ "$REMAKE" = 1 ]; then "$PY" tts.py
else cp "$ROOT/data/timeline.json" web/; ffmpeg -v error -y -i "$ROOT/data/vo.flac" -c:a pcm_s16le out/vo.wav; fi
"$PY" srt.py

echo "== 3. music, effects and mix"
if [ "$REMAKE" = 1 ]; then "$PY" audio.py; else ffmpeg -v error -y -i "$ROOT/data/mix.flac" -c:a pcm_s16le out/mix.wav; fi

echo "== 4. draw the frames"
if [ -n "$FRAMES" ]; then
  for f in ${FRAMES//,/ }; do (cd web && node render.mjs out="$WORK/fr" w=1920 fps=24 start="$(awk "BEGIN{printf \"%.9f\",$f/24}")" end="$(awk "BEGIN{printf \"%.9f\",($f+1)/24}")"); done
  echo "frames are in $WORK/fr"; exit; fi
P=(); for ((k=0;k<JOBS;k++)); do
  (cd web && for try in 1 2 3; do node render.mjs out="$WORK/fr" w=1920 fps=24 start=0 end=258.6 n="$JOBS" k="$k" && exit 0; done; exit 1) > "fr.log$k" 2>&1 & P+=($!); done
for p in "${P[@]}"; do wait "$p"; done
N=$(ls fr/*.jpg | wc -l); [ "$N" = 6206 ] || { echo "expected 6206 frames, found $N"; exit 1; }

echo "== 5. encode, in the same two pieces as the published file"
# The last 16 s were encoded separately after the closing shot was corrected.
V=(-vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset fast -crf 18 -threads 6 -colorspace bt709 -color_range tv -video_track_timescale 12288)
ffmpeg -v error -y -framerate 24 -i fr/%06d.jpg -i out/mix.wav "${V[@]}" -color_primaries bt709 -color_trc bt709 -af "loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000" -c:a aac -aac_coder fast -b:a 256k -shortest out/full.mp4
ffmpeg -v error -y -i out/full.mp4 -map 0:v -c copy -frames:v 5815 -video_track_timescale 12288 out/a.mp4
ffmpeg -v error -y -framerate 24 -start_number 5815 -i fr/%06d.jpg "${V[@]}" out/b.mp4
printf 'file a.mp4\nfile b.mp4\n' > out/list.txt
ffmpeg -v error -y -f concat -i out/list.txt -i out/full.mp4 -map 0:v -map 1:a -c copy -movflags +faststart -video_track_timescale 12288 "out/Maxwell's Demon.mp4"
cp out/film.srt "out/Maxwell's Demon.srt"; echo "done: $WORK/out/Maxwell's Demon.mp4"
