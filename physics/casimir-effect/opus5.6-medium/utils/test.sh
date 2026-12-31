#!/bin/bash
# Draws a few frames and compares them with a finished film: ./test.sh /path/to/film.mp4       FRAMES="300 1200" picks others
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; mkdir -p work
export CHROME=${CHROME:-$ROOT/browser/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/system/fonts.conf
new=(); old=(); F=${FRAMES:-250 1300 3300 4900 5400 6300 8100}
tl(){ # film frame -> timeline and frame there
  if [ $1 -lt 857 ] || { [ $1 -ge 4625 ] && [ $1 -lt 5212 ]; } || { [ $1 -ge 6165 ] && [ $1 -lt 6416 ]; } || { [ $1 -ge 7312 ] && [ $1 -lt 7360 ]; }; then echo "final $1"; else echo "first $(($1-84))"; fi; }
for n in $F; do set -- $(tl $n); if [ $1 = final ]; then new+=($2); else old+=($2); fi; done
cd src/web
[ ${#new[@]} = 0 ] || "$ROOT/venv/bin/python" render.py final frames "$ROOT/work/test" "${new[@]}"
[ ${#old[@]} = 0 ] || "$ROOT/venv/bin/python" render.py first frames "$ROOT/work/test" "${old[@]}"
for n in $F; do set -- $(tl $n)
  s=$(awk "BEGIN{printf \"%.3f\",$n/30}"); a=$(awk "BEGIN{x=($n-.5)/30; printf \"%.4f\",x<0?0:x}")
  r=$(ffmpeg -hide_banner -nostats -i "$ROOT/work/test/$1-$2.jpg" -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($s s): $r"
done
