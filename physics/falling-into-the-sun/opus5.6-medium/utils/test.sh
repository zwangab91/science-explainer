#!/bin/bash
# Draws six frames and compares them with a finished film: bash test.sh /path/to/film.mp4     (FRAMES="300 2130" picks others)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; . ./env.sh; cd src; mkdir -p cache shots
[ -f cache/gran.npy ] || "$PY" gran.py
old=(); new=()
for n in ${FRAMES:-300 1200 2130 2650 4500 6900}; do
  # frames that were redrawn for the correction use the second set of files
  if { [ $n -ge 1859 ] && [ $n -lt 2265 ]; } || { [ $n -ge 2598 ] && [ $n -lt 2703 ]; } || { [ $n -ge 3373 ] && [ $n -lt 3813 ]; } || { [ $n -ge 6739 ] && [ $n -lt 7002 ]; }; then new+=($n); else old+=($n); fi
done
[ ${#old[@]} = 0 ] || CUES=cues_first.json "$PY" one.py shots "${old[@]}"
[ ${#new[@]} = 0 ] || "$PY" one.py shots "${new[@]}"
for n in ${old[@]+"${old[@]}"} ${new[@]+"${new[@]}"}; do
  a=$(awk "BEGIN{printf \"%.4f\", ($n>0?($n-.5)/30:0)}")
  r=$(ffmpeg -hide_banner -nostats -i shots/$n.png -ss $a -i "$film" -filter_complex "[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.2f\", $n/30}") s): $r"
done
