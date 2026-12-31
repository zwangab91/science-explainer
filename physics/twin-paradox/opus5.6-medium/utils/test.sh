#!/bin/bash
# Draws six frames and compares them with a finished film: ./test.sh /path/to/twin-paradox.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-linux64/chrome} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf; cd src
for n in ${FRAMES:-47 300 1900 4700 5300 7300}; do
  # frame number in the film -> timeline and frame number there
  if [ $n -lt 94 ]; then t=v2 f=$((n+521)); elif [ $n -lt 615 ]; then t=v2 f=$((n-94)); elif [ $n -lt 4362 ]; then t=v2 f=$n; elif [ $n -lt 5847 ]; then t=new f=$n; else t=v2 f=$((n-1173)); fi
  node shot.mjs $t frames $((f>0?f-1:0)) $f   # one frame of run-up, as in the film: the very first picture after a start can differ by a hair
  s=$(awk "BEGIN{printf \"%.3f\", $n/30}"); a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}"); [ $n = 0 ] && a=0
  r=$(ffmpeg -hide_banner -nostats -i s/$t-$f.jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n (${s} s): $r"
done
