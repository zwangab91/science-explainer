#!/bin/bash
# Draws test frames and compares them with a finished film: bash test.sh "/path/to/film.mp4"
#   FRAMES="60 900"   other frame numbers
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ ! -d node-v22.24.0-linux-x64 ] || export PATH="$ROOT/node-v22.24.0-linux-x64/bin:$PATH"
export CHROME="${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}"; F=${FRAMES:-60 700 1800 2900 4300 5400 6300}
l=; for n in $F; do [ $n -lt 4 ] || l+=$((n-4)),; l+=$n,; done   # the frame that the same worker drew before it goes first
(cd src/web && node render.mjs out=../test frames=${l%,}); cd src
for n in $F; do
  a=$(awk "BEGIN{printf \"%.4f\", ($n>0)?($n-.5)/30:0}")
  r=$(ffmpeg -hide_banner -nostats -i test/$(printf %06d $n).jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\", $n/30}") s): $r"
done
