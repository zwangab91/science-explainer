#!/bin/bash
# Draws six frames and compares them with a finished film: bash test.sh /path/to/entanglement-bells-theorem.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf; cd src
F=${FRAMES:-150 1300 3000 4700 6120 7420}; mkdir -p t
node render.mjs frames $(echo $F | tr ' ' ',') t     # draws one run-up frame before each
for n in $F; do
  s=$(awk "BEGIN{printf \"%.3f\", $n/30}"); a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}"); [ $n = 0 ] && a=0
  r=$(ffmpeg -hide_banner -nostats -i t/$n.jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,format=yuv420p,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n (${s} s): $r"
done
