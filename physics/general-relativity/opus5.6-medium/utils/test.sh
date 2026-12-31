#!/bin/bash
# Draws six frames and compares them with a finished film: ./test.sh /path/to/general-relativity.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf; PY=${PY:-$ROOT/venv/bin/python}; cd src
F=${FRAMES:-47 1000 1800 2900 3700 4650}; rm -rf t; mkdir -p t/label
node render.mjs out=t frames=$(echo $F | tr ' ' ',') force=1; "$PY" label.py t t/label >/dev/null; cp t/label/*.jpg t/ 2>/dev/null || true
for n in $F; do
  s=$(awk "BEGIN{printf \"%.3f\", $n/24}"); a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/24}"); [ $n = 0 ] && a=0
  r=$(ffmpeg -hide_banner -nostats -i t/$(printf %06d $n).jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n (${s} s): $r"
done
