#!/bin/bash
# Draws six frames and compares them with a finished film: ./test.sh /path/to/asymptotic-freedom.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; export CHROME=${CHROME:-$PWD/chrome-linux64/chrome}; cd src
F=${FRAMES:-60 1000 2400 4100 6100 7746}
node web/bundle.cjs; node web/frames.cjs test $F
for n in $F; do
  s=$(awk "BEGIN{printf \"%.3f\", $n/30}"); a=$(awk "BEGIN{printf \"%.4f\", ($n>0)?($n-.5)/30:0}")
  r=$(ffmpeg -hide_banner -nostats -i test/film-$n.jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n (${s} s): $r"
done
