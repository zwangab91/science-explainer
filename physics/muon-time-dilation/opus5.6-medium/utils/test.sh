#!/bin/bash
# Draws eight frames and compares them with a finished film: ./test.sh /path/to/time-dilation.mp4
#   FRAMES="300 4000" ./test.sh film.mp4   picks other frames
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export PATH=$ROOT/node/bin:$PATH CHROME=${CHROME:-$ROOT/chrome-linux64/chrome} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf; cd src; mkdir -p st
F=${FRAMES:-75 660 1500 2400 3300 4850 5700 6900}
ts=$(for n in $F; do awk "BEGIN{printf \"%.10f,%.10f,\", ($n>0?$n-1:0)/30, $n/30}"; done)    # one run-up frame before each
node render.mjs still st/t "${ts%,}"
for n in $F; do
  j=$(printf 'st/t_%s.jpg' "$(awk "BEGIN{printf \"%.10f\", $n/30}")")
  a=$(awk "BEGIN{printf \"%.4f\", ($n>0?($n-.5)/30:0)}")
  # Full size: the film's fine grain is partly lost in its compression, so this cannot reach 1. Quarter size averages the grain away.
  for z in 1920:1080 480:270; do
    r=$(ffmpeg -hide_banner -nostats -nostdin -i "$j" -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,scale=$z:flags=area,split[a][b];[1:v]trim=end_frame=1,scale=$z:flags=area,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
    echo "film frame $n ($(awk "BEGIN{printf \"%.2f\", $n/30}") s) at $z: $r"
  done
done
