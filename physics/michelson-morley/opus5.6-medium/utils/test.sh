#!/bin/bash
# Draws six frames and compares them with a finished film: bash test.sh /path/to/michelson-morley.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-linux64/chrome} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
F=${FRAMES:-60 700 1900 2900 4200 5500}
node src/render.mjs frames work/test $F      # each with one frame of run-up
for n in $F; do
  s=$(awk "BEGIN{printf \"%.3f\", $n/24}"); a=$(awk "BEGIN{printf \"%.4f\", ($n>0)?($n-.5)/24:0}")
  r=$(ffmpeg -hide_banner -nostats -i work/test/$n.jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($s s): $r"
done
