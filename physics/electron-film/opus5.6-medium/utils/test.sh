#!/bin/bash
# Draws eight frames and compares them with a finished film: ./test.sh /path/to/film.mp4      (run ./setup.sh first)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; PY=${PY:-$ROOT/venv/bin/python}
F=${FRAMES:-36 480 1000 1800 2500 3490 4400 5300}
[ -f src/cache/tdse.npy ] || STEP=prepare ./build.sh
cd src; mkdir -p out; "$PY" testframes.py $F
for n in $F; do
  s=$(awk "BEGIN{printf \"%.3f\", $n/24}"); a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/24}"); [ $n = 0 ] && a=0
  r=$(ffmpeg -hide_banner -nostats -i out/test-$n.png -ss $a -i "$film" -filter_complex "[0:v]format=rgb48le,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setpts=0,split[a][b];[1:v]trim=end_frame=1,setpts=0,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n (${s} s): $r"
done
