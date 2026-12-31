#!/bin/bash
# Draws eight frames and compares them with a finished film: bash test.sh /path/to/Lasers.mp4      (FRAMES="720 1100" for others)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; . ./env.sh; people; cd src
for n in ${FRAMES:-150 720 1150 2350 3400 4550 5030 5700}; do
  tl=timeline.json; if [ $n -lt 300 ] || { [ $n -ge 560 ] && [ $n -lt 3295 ]; }; then tl=timeline-a.json; fi
  node web/render.mjs out=test frames=$((n-1))-$n tl=$tl force=1 > /dev/null   # one frame of run-up
  a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/24}")
  s=$(ffmpeg -hide_banner -nostats -i test/$(printf %06d $n).jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\", $n/24}") s): $s"
done
