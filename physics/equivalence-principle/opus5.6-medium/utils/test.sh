#!/bin/bash
# Draws six frames and compares them with a finished film: bash test.sh /path/to/film.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ -x "$ROOT/node/bin/node" ] && export PATH=$ROOT/node/bin:$PATH
export CHROME=${CHROME:-$ROOT/chrome-linux64/chrome} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf; cd src/web; mkdir -p ../out/test
for n in ${FRAMES:-48 744 1536 2280 3408 4944}; do
  rm -f ../out/test/$(printf %06d $n).jpg
  node render.mjs out="$ROOT/src/out/test" w=1920 fps=24 start=$(awk "BEGIN{printf \"%.6f\",$n/24}") end=$(awk "BEGIN{printf \"%.6f\",($n+1)/24}") n=4 k=$((n%4)) > /dev/null
  a=$(awk "BEGIN{x=($n-.5)/24;printf \"%.4f\",x<0?0:x}")
  r=$(ffmpeg -hide_banner -nostats -i ../out/test/$(printf %06d $n).jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\",$n/24}") s): $r"
done
