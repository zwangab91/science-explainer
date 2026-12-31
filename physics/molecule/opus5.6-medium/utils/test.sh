#!/bin/bash
# Draws test frames and compares them with a finished film: ./test.sh /path/to/film.mp4
# Needs ./setup.sh, then STEP=prepare ./build.sh and STEP=motion ./build.sh. FRAMES="60 1000" picks other frames.
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; mkdir -p out/test
fr=${FRAMES:-60 636 1092 2040 3660 4524 5244}; "${PY:-venv/bin/python}" src/frames.py $fr
for n in $fr; do a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/24}")
  r=$(ffmpeg -hide_banner -nostats -i out/test/$n.png -ss $a -i "$film" -filter_complex "[0:v]scale=out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.2f\", $n/24}") s): $r"
done
