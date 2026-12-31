#!/bin/bash
# Draws frames and compares them with a finished film: ./test.sh /path/to/quantum-fluctuations.mp4
# Needs STEP=simulate to have been run. FRAMES="60 3900" picks other frames (30 per second).
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; PY=${PY:-$PWD/venv/bin/python}; cd src; mkdir -p st
for n in ${FRAMES:-60 450 2490 3930 5300 7050}; do
  LP_NUM_THREADS=1 $PY rnd.py r $n $((n+1)) st/$n.mp4
  a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}")
  r=$(ffmpeg -hide_banner -nostats -i st/$n.mp4 -ss $a -i "$film" -filter_complex "[0:v]setpts=0,split[a][b];[1:v]trim=end_frame=1,setpts=0,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.2f\", $n/30}") s): $r"
done
