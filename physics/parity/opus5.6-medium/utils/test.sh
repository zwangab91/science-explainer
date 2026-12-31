#!/bin/bash
# Draws six frames and compares them with a finished film: ./test.sh /path/to/parity-violation.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CH=${CH:-$ROOT/chrome-linux64/chrome} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf; cd src; mkdir -p test
F=${FRAMES:-90 1020 2300 4400 5205 6960}
node render.mjs frames test/f "$(echo $F | tr ' ' ',')"
for n in $F; do a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}")
  r=$(ffmpeg -hide_banner -nostats -i test/f-$n.jpg -ss $a -i "$film" -filter_complex "[0:v]format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\", $n/30}") s): $r"
done
