#!/bin/bash
# Draws six frames and compares them with a finished film: bash test.sh "/path/to/GPS and Einstein.mp4"
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ -x node/bin/node ] && export PATH=$ROOT/node/bin:$PATH
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
STEP=prepare bash build.sh; cd src
F=${FRAMES:-650 1700 3120 4440 5950 7000}
L=; M=   # each with one frame of run-up; frames from 6775 on are drawn by a browser of their own, as in the film
for n in $F; do for m in $((n-1)) $n; do [ $m -lt 0 ] || if [ $m -lt 6775 ]; then L=$L,$m; else M=$M,$m; fi; done; done
rm -rf test; for l in $L $M; do node web/render.mjs out=test w=1920 fps=30 frames=${l#,}; done
for n in $F; do
  s=$(awk "BEGIN{printf \"%.3f\", $n/30}"); a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}"); [ $n = 0 ] && a=0
  r=$(ffmpeg -hide_banner -nostats -i test/$(printf %06d $n).jpg -ss $a -i "$film" -filter_complex "[0:v]scale=out_range=tv,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n (${s} s): $r"
done
