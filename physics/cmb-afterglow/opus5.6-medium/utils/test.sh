#!/bin/bash
# Draws seven frames and compares them with a finished film: bash test.sh /path/to/cmb-afterglow.mp4
# Needs setup.sh, and STEP=prepare and STEP=sim of build.sh. Other frames: FRAMES="100 200" bash test.sh film.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME="${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}" FONTCONFIG_FILE="$ROOT/fonts/fonts.conf"; PY="${PY:-$ROOT/venv/bin/python}"; cd src
F=${FRAMES:-90 1470 2010 3000 5580 6120 6870}
L=$(for n in $F; do echo $((n>0?n-1:0)) $n; done | tr '\n' ' ' | sed 's/ $//;s/ /,/g')
ONLY=$L "$PY" nbr.py rew web0/seq/rew 1920 30 0 1; ONLY=$L "$PY" nbr.py web web0/seq/web 1920 30 0 1
mkdir -p test; for n in $F; do (cd web0; node render.mjs out=../test w=1920 fps=30 start=$(awk "BEGIN{printf \"%.6f\",($n>0?$n-1:0)/30}") end=$(awk "BEGIN{printf \"%.6f\",($n+1)/30}") force=1 >test.log || { cat test.log; exit 1; })
  s=$(awk "BEGIN{printf \"%.3f\", $n/30}"); a=$(awk "BEGIN{printf \"%.4f\", ($n>0?$n-.5:0)/30}")
  r=$(ffmpeg -hide_banner -nostats -i test/$(printf %06d $n).jpg -ss $a -i "$film" -filter_complex "[0:v]scale=out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n (${s} s): $r"
done
