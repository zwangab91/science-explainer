#!/bin/bash
# Draws nine frames and compares them with a finished film: bash test.sh /path/to/film.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; PY=${PY:-venv/bin/python}; mkdir -p out
F="${FRAMES:-90 750 1065 2850 4050 5400 6450 6480 7470}"; a=(); for n in $F; do a+=("$n" "out/f$n.png"); done
$PY src/still.py "${a[@]}"
for n in $F; do
  t=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}")
  r=$(ffmpeg -hide_banner -nostats -i out/f$n.png -ss $t -i "$film" -filter_complex "[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "frame $n ($(awk "BEGIN{printf \"%.3f\", $n/30}") s): $r"
done
