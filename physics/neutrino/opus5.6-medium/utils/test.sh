#!/bin/bash
# Draws six frames and compares them with a finished film: ./test.sh /path/to/film.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ -d node ] && export PATH="$ROOT/node/bin:$PATH"
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}; cd src; mkdir -p t
for n in ${FRAMES:-150 1500 2700 3900 5100 6600}; do
  # one frame of run-up: the very first picture after a start can differ by a hair
  node app/render.mjs out=t w=1920 fps=30 start=$(awk "BEGIN{printf \"%.6f\",($n>0?$n-1:0)/30}") end=$(awk "BEGIN{printf \"%.6f\",($n+1)/30}") force=1 >/dev/null
  a=$(awk "BEGIN{printf \"%.4f\",($n>0?$n-.5:0)/30}")
  r=$(ffmpeg -hide_banner -nostats -i t/$(printf %06d $n).jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\",$n/30}") s): $r"
done
