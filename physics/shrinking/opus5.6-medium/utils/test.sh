#!/bin/bash
# Draws eight frames and compares them with a finished film: bash test.sh /path/to/film.mp4      (needs setup.sh and STEP=prepare bash build.sh)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; PY=${PY:-$PWD/venv/bin/python}; cd src; mkdir -p t
F=${FRAMES:-250 900 1370 2350 3024 3800 5260 6000}
MESA_SHADER_CACHE_DISABLE=true "$PY" frames.py t $F
for n in $F; do
  a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/24}")
  r=$(ffmpeg -hide_banner -nostats -i t/$n.png -ss $a -t 0.5 -i "$film" -filter_complex "[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,setpts=0,split[c][d];[a][c]ssim;[b][d]psnr" -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\", $n/24}") s): $r"
done
