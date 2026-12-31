#!/bin/bash
# Draws six frames and compares them with a finished film: bash test.sh /path/to/film.mp4     (needs STEP=simulate first)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; PY=${PY:-$PWD/venv/bin/python}; cd src
F=${FRAMES:-90 1000 2500 4900 6700 8500}
LP_NUM_THREADS=4 "$PY" testframes.py testframes $F
for n in $F; do
  a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}")
  r=$(ffmpeg -hide_banner -nostats -i testframes/$n.png -ss $a -i "$film" -filter_complex "[0:v]scale=out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.2f\", $n/30}") s): $r"
done
