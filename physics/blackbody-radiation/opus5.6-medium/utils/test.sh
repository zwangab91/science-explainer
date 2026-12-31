#!/bin/bash
# Draws ten frames and compares them with a finished film: ./test.sh "/path/to/Blackbody Radiation.mp4"
# Run STEP=data and STEP=plates of build.sh first.
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf; cd src
for n in ${FRAMES:-240 750 1500 2160 3000 4020 4650 6100 6330 6450}; do
  node web/render.mjs out=test fps=30 start=$(awk "BEGIN{printf \"%.6f\",($n-1)/30}") end=$(awk "BEGIN{printf \"%.6f\",($n+1)/30}") force=1 > /dev/null   # one frame of run-up
  a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}"); f=test/$(printf %06d $n).jpg
  r=$(ffmpeg -hide_banner -nostats -i $f -ss $a -i "$film" -filter_complex "[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "frame $n ($(awk "BEGIN{printf \"%.3f\",$n/30}") s): $r"
done
