#!/bin/bash
# Draws six frames and compares them with a finished film: ./test.sh /path/to/twin-paradox-the-numbers.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-linux64/chrome} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf; cd src
for n in ${FRAMES:-47 4222 9851 15480 21110 25331}; do
  node shot.mjs frames $((n>0?n-1:0)) $n   # one frame of run-up, as in the film: the very first picture after a start can differ by a hair
  s=$(awk "BEGIN{printf \"%.3f\", $n/30}"); a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}"); [ $n = 0 ] && a=0
  r=$(ffmpeg -hide_banner -nostats -i s/$n.jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n (${s} s): $r"
done
