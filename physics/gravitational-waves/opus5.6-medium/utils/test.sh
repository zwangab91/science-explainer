#!/bin/bash
# Draws six frames and compares them with a finished film: ./test.sh /path/to/film.mp4        (FRAMES="300 1200" picks others)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; PY=${PY:-$PWD/venv/bin/python}
F=${FRAMES:-200 1000 2200 3040 4000 5300}; mkdir -p work/test; (cd src && $PY frame.py ../work/test $F)
for n in $F; do
  s=$(awk "BEGIN{printf \"%.3f\", $n/24}"); a=$(awk "BEGIN{printf \"%.4f\", $n?($n-.5)/24:0}")
  r=$(ffmpeg -hide_banner -nostats -i work/test/$n.png -ss $a -i "$film" -filter_complex "[0:v]format=rgb24,scale=out_color_matrix=bt601,format=yuv420p,setparams=colorspace=bt709,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n (${s} s): $r"
done
