#!/bin/bash
# Draws frames and compares them with a finished film: ./test.sh /path/to/film.mp4       FRAMES="47 1000" ./test.sh ... picks others
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME="${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}" FONTCONFIG_FILE="$ROOT/fonts/fonts.conf"; cd src; rm -rf t
for n in ${FRAMES:-120 640 1500 2700 3350 4500 6050}; do
  ver=$(awk -v n=$n '$2<=n&&n<$3{print $1}' segments.txt)
  node web/render.mjs out=t ver=$ver frames=$n >/dev/null
  s=$(awk "BEGIN{printf \"%.3f\", $n/24}"); a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/24}"); [ $n = 0 ] && a=0
  r=$(ffmpeg -hide_banner -nostats -i t/$(printf %06d $n).jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n (${s} s): $r"
done
