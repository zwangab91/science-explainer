#!/bin/bash
# test.sh film.mp4 : draws ten frames again and compares them with the published film (SSIM). Run "build.sh prepare" first.
set -e
F=$(realpath "$1"); cd "$(dirname "$0")/src"; mkdir -p out; export LP_NUM_THREADS=1
T="5 36 62.5 80 98 124 160 210 221 229"
echo $T | tr ' ' '\n' | xargs -P 4 -I{} python3 still.py test {} >/dev/null
for t in $T; do
  n=$(python3 -c "print(round($t*24))"); p=$(printf "out/test_%07.2f.png" $t)
  s=$(ffmpeg -hide_banner -nostats -i "$p" -ss $(python3 -c "print(max(0,$n/24-.01))") -i "$F" -frames:v 1 -lavfi "[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[a];[1:v]trim=end_frame=1,setpts=0,format=yuv420p[b];[a][b]ssim" -f null - 2>&1 | grep -o "All:[0-9.]*")
  echo "$t s  $s"
done
