#!/bin/bash
# Draws a few frames and compares them with a finished film: ./test.sh /path/to/gradient-and-curl.mp4
#   FRAMES="100 2000" ./test.sh film.mp4   chooses the frames
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; PY=${PY:-$PWD/venv/bin/python}
export RW=1920 RH=1080 GR=420; cd src
F=${FRAMES:-90 600 1500 2900 4400 5550 6750}; "$PY" frames.py t $F
for n in $F; do
  a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}")
  r=$(ffmpeg -hide_banner -nostats -i t/$n.png -ss $a -i "$film" -filter_complex "[0:v]format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "frame $n ($(awk "BEGIN{printf \"%.3f\", $n/30}") s): $r"
done
