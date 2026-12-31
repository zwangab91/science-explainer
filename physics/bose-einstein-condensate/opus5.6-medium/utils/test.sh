#!/bin/bash
# Draws eight frames and compares them with a finished film: bash test.sh /path/to/film.mp4
#   FRAMES="288 912" picks other frame numbers (24 a second, 0 to 6932). Run STEP=prepare and STEP=simulate of build.sh first.
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; PY=${PY:-$PWD/venv/bin/python}; export PY film; cd src; mkdir -p out
export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MESA_SHADER_CACHE_DISABLE=true
one(){ n=$1; "$PY" -c "
import sys,film;from PIL import Image
Image.fromarray(film.frame(int(sys.argv[1])/24)).save('out/t%s.png'%sys.argv[1])" $n
  a=$(awk "BEGIN{printf \"%.4f\", ($n>0?$n-.5:0)/24}")
  r=$(ffmpeg -hide_banner -nostats -i out/t$n.png -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "frame $n ($(awk "BEGIN{printf \"%.2f\", $n/24}") s): $r"; }
export -f one
printf '%s\n' ${FRAMES:-288 912 1704 2568 3400 4416 5160 6168} | xargs -P4 -I{} bash -c 'one {}'
