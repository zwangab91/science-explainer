#!/bin/bash
# Draws six frames and compares them with a finished film: ./test.sh /path/to/film.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ -d node/bin ] && export PATH="$ROOT/node/bin:$PATH"
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf; cd src/web
one(){ n=$1; f=../test/$(printf %06d $n).jpg; rm -f "$f"
  node render.mjs out=../test w=1920 fps=24 start=$(awk "BEGIN{printf \"%.6f\",$n/24}") end=$(awk "BEGIN{printf \"%.6f\",($n+1)/24}") n=4 k=$((n%4)) >/dev/null
  a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/24}")
  r=$(ffmpeg -hide_banner -nostats -i $f -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\", $n/24}") s): $r sha256 $(sha256sum $f | cut -c1-16)"; }
p=(); set -- ${FRAMES:-240 1200 2528 3024 3601 4500}
while [ $# -gt 0 ]; do one $1 & p+=($!); [ $# -gt 1 ] && { one $2 & p+=($!); shift; }; shift; for q in "${p[@]}"; do wait $q; done; p=(); done
