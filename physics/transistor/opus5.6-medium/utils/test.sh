#!/bin/bash
# Draws eight frames and compares them with a finished film: bash test.sh "/path/to/The Transistor.mp4"
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export PATH="$ROOT/node/bin:$PATH" CHROME="${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}"; mkdir -p src/test; cd src/app
for n in ${FRAMES:-60 288 420 1000 2300 3288 4600 5480}; do
  node render.mjs out=../test w=1920 fps=24 start=$(awk "BEGIN{printf \"%.6f\",($n-1)/24}") end=$(awk "BEGIN{printf \"%.6f\",($n+1)/24}") force=1 > /dev/null   # one frame of run-up
  a=$(awk "BEGIN{printf \"%.4f\",($n-.5)/24}"); f=../test/$(printf %06d $n).jpg
  r=$(ffmpeg -hide_banner -nostats -i $f -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "frame $n ($(awk "BEGIN{printf \"%.2f\",$n/24}") s): $r"
done
