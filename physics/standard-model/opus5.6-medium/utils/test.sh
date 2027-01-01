#!/bin/bash
# Draws eight frames and compares them with a finished film: bash test.sh /path/to/film.mp4      (FRAMES="45 1500" picks others)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; PY=${PY:-$ROOT/venv/bin/python}
export MESA_SHADER_CACHE_DISABLE=true
FRAMES=${FRAMES:-320 620 1120 2230 3130 4400 5000 5760}
cd src; mkdir -p cache; [ -f cache/lid.npy ] || "$PY" tex.py; [ -f cache/pack12_3.npy ] || cp ../data/pack*.npy cache/
"$PY" frames.py $FRAMES
for n in $FRAMES; do
  a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/24}")
  r=$(ffmpeg -hide_banner -nostats -i "frames/$n.png" -ss $a -i "$film" -filter_complex "[0:v]scale=out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.2f\", $n/24}") s): $r"
done
