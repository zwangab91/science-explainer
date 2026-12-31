#!/bin/bash
# Draws six frames and compares them with a finished film: ./test.sh /path/to/film.mp4
# Needs setup.sh, then "STEP=prepare ./build.sh" and "STEP=blender ./build.sh" (or a whole build). FRAMES="50 900" picks other frames.
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; PY=${PY:-$PWD/venv/bin/python}
F=${FRAMES:-54 1500 3200 4800 6500 8000}
OMP_NUM_THREADS=1 $PY src/frame.py $F
for n in $F; do
  a=$(awk "BEGIN{t=($n-.5)/30; printf \"%.4f\", t<0?0:t}")
  r=$(ffmpeg -hide_banner -nostats -i out/test/$n.png -ss $a -i "$film" -filter_complex "[0:v]format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\", $n/30}") s): $r"
done
