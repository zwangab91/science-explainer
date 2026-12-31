#!/bin/bash
# Draws frames and compares them with a finished film: ./test.sh /path/to/film.mp4      (FRAMES="90 1400" picks others)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-linux64/chrome} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
F=${FRAMES:-90 1400 3300 4000 5280 5955 6840}; mkdir -p work/frames; node src/render.mjs frames work/frames 1920 $F | grep -E "ERR" || true
for n in $F; do a=$(awk "BEGIN{printf \"%.4f\", $n?($n-.5)/30:0}")
  r=$(ffmpeg -hide_banner -nostats -i work/frames/$n.jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\", $n/30}") s): $r"; done
