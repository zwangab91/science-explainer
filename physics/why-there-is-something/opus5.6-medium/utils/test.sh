#!/bin/bash
# Draws eight frames and compares them with a finished film: ./test.sh "/path/to/Why Is There Something.mp4"
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; PY=${PY:-$ROOT/venv/bin/python}
[ -f src/plates/np/b_full.npy ] && [ -f src/clips/tank/0420.jpg ] || STEP=prepare bash build.sh
F=${FRAMES:-420 830 1700 2475 4350 5670 6180 7030}; mkdir -p test-frames; cd src
LP_NUM_THREADS=1 "$PY" frame.py ../test-frames $F
for n in $F; do
  a=$(awk "BEGIN{printf \"%.4f\", ($n>0?$n-.5:0)/30}")
  r=$(ffmpeg -hide_banner -nostats -i "../test-frames/$n.png" -ss $a -i "$film" -filter_complex "[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\", $n/30}") s): $r"
done
