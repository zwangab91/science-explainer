#!/bin/bash
# Draws eight frames and compares them with a finished film: ./test.sh "/path/to/Brownian Motion.mp4"
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; cd src
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MESA_SHADER_CACHE_DISABLE=true
F=${FRAMES:-240 700 1500 1950 2400 3300 4300 5400}
[ -f web/a/p7.bin ] || (cd web && node bake.mjs >/dev/null)
for n in $F; do if [ $n -ge 2162 ] && [ $n -le 2692 ]; then t0=$SECONDS; node web/render.mjs out=crowd w=1920 fps=24 start=$(awk "BEGIN{printf \"%.6f\",$n/24}") end=$(awk "BEGIN{printf \"%.6f\",($n+1)/24}") force=1 >/dev/null; echo "crowd frame $n drawn in $((SECONDS-t0)) s, start included"; fi; done
"$ROOT/venv/bin/python" one.py $F
for n in $F; do
  a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/24}")
  r=$(ffmpeg -hide_banner -nostats -i stills/$(printf %06d $n).png -ss $a -i "$film" -filter_complex "[0:v]scale=out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.2f\", $n/24}") s): $r"
done
