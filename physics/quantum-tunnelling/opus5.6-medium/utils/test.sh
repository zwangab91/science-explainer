#!/bin/bash
# Draws six frames and compares them with a finished film: bash test.sh /path/to/quantum-tunnelling.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export PATH="$ROOT/node/bin:$PATH" CHROME="${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}" FONTCONFIG_FILE="$ROOT/fonts/fonts.conf"; cd src
F=${FRAMES:-200 970 2160 3300 4850 6250}; rm -rf t; node web/render.mjs out=t frames=$(echo $F | tr ' ' ',')
for n in $F; do
  s=$(awk "BEGIN{printf \"%.3f\", $n/30}"); a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}"); [ $n = 0 ] && a=0
  r=$(ffmpeg -hide_banner -nostats -i t/$(printf %06d $n).jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n (${s} s): $r"
done
