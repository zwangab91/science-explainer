#!/bin/bash
# Draws a few frames and compares them with a finished film: ./test.sh film.mp4   (FRAMES="..." picks other frames)
# QUICK=1 first renders only what the listed test frames need, instead of the whole STEP=render.
set -euo pipefail
v=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; export PATH=$PWD/venv/bin:$PATH
if [ -n "${QUICK:-}" ]; then cd bl; mkdir -p ../film/o; E="python3 earth.py th=4"
  $E shot=wall spp=48; $E shot=globe spp=48; for k in big small tied brick1 brickG hammer feather; do $E shot=sprites which=$k spp=64; done; $E shot=sprites which=astro spp=48; cd ..
  FRAMES=${FRAMES:-1480 1700 2100 2400 4250 4500 4700}; fi
cd film; for n in ${FRAMES:-100 400 900 1700 3400 5000}; do python3 -c "import film,cv2;cv2.imwrite('t.png',film.frame($n)[...,::-1])"
  r=$(ffmpeg -hide_banner -nostats -i t.png -ss $(awk "BEGIN{printf \"%.4f\",($n-.5)/24}") -i "$v" -filter_complex "[0:v]scale=out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | tr '\n' ' ')
  echo "frame $n ($(awk "BEGIN{printf \"%.2f\",$n/24}") s): $r"; done
