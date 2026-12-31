#!/bin/bash
# Draws six frames and compares them with a finished film: bash test.sh "/path/to/The Quantum Eraser.mp4"
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; [ ! -d node/bin ] || export PATH="$ROOT/node/bin:$PATH"
export CHROME="${CHROME:-$ROOT/browser/chrome-headless-shell-linux64/chrome-headless-shell}"
F=${FRAMES:-60 1500 3000 4100 5900 7300}; mkdir -p test; cd src/web; node render.mjs frames $(echo $F | tr ' ' ,) "$ROOT/test"; cd "$ROOT/test"
for n in $F; do
  a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}")
  r=$(ffmpeg -hide_banner -nostats -i $n.jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\", $n/30}") s): $r"
done
