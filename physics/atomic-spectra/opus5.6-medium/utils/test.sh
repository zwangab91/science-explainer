#!/bin/bash
# Draws six frames and compares them with a finished film: ./test.sh /path/to/film.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; PY=${PY:-$PWD/venv/bin/python}; cd src
export MESA_SHADER_CACHE_DISABLE=true LP_NUM_THREADS=1 PYTHONUTF8=1
L=${FRAMES:-90 1080 1950 2470 5400 7290}; "$PY" draw.py $L
for n in $L; do
  a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}")
  r=$(ffmpeg -hide_banner -nostats -i test/$n.png -ss "$a" -i "$film" -filter_complex "[0:v]scale=out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "frame $n ($(awk "BEGIN{printf \"%.3f\", $n/30}") s): $r"
done
