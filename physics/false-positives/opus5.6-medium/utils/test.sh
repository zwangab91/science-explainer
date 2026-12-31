#!/bin/bash
# Draws six frames and compares them with a finished film: bash test.sh /path/to/film.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; export CHROME=${CHROME:-$PWD/chrome-headless-shell-linux64/chrome-headless-shell}; cd src/web
for n in ${FRAMES:-240 700 1320 2100 3090 5000}; do
  rm -rf ../tst; node render.mjs out=../tst w=1920 fps=24 start=$(awk "BEGIN{print ($n-1)/24}") end=$(awk "BEGIN{print ($n+1)/24}") > /dev/null
  r=$(ffmpeg -hide_banner -nostats -i ../tst/$(printf %06d $n).jpg -ss $(awk "BEGIN{print ($n-.5)/24}") -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p[a];[1:v]trim=end_frame=1[b];[a][b]ssim" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+")
  echo "frame $n: $r"; done
