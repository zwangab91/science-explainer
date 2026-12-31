#!/bin/bash
# Draws six frames, in film order, and compares them with a finished film: bash test.sh /path/to/film.mp4
# FRAMES="30 600" picks other frame numbers (30 per second).
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ ! -d node-v22.24.0-linux-x64 ] || export PATH="$ROOT/node-v22.24.0-linux-x64/bin:$PATH"
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}; mkdir -p work/test
for n in ${FRAMES:-420 1050 2010 3900 5480 6330}; do
  # one frame of run-up, because the very first picture after a start can differ by a hair
  read -r s e a t <<< "$(awk "BEGIN{printf \"%.5f %.5f %.4f %.3f\", ($n>0?$n-1:0)/30, ($n+1)/30, ($n>0?($n-.5)/30:0), $n/30}")"
  (cd src/web; node render.mjs out="$ROOT/work/test" fps=30 start=$s end=$e force=1 >/dev/null)
  r=$(ffmpeg -hide_banner -nostats -i work/test/$(printf %06d $n).jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($t s): $r"
done
