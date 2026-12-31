#!/bin/bash
# Draws eight frames and compares them with a finished film: bash test.sh /path/to/film.mp4      (FRAMES="45 1500" picks others)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; PY=${PY:-$ROOT/venv/bin/python}
export GALLIUM_OVERRIDE_CPU_CAPS=${GALLIUM_OVERRIDE_CPU_CAPS-avx}
FRAMES=${FRAMES:-45 900 1700 2850 3900 5000 6100 7300}
cd src; mkdir -p cache; [ -f cache/terr.npz ] || cp ../data/*.npz cache/
for n in $FRAMES; do
  "$PY" frames.py "$n"
  a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}")
  r=$(ffmpeg -hide_banner -nostats -i "frames/$n.png" -ss $a -i "$film" -filter_complex "[0:v]scale=out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.2f\", $n/30}") s): $r"
done
