#!/bin/bash
# Draws six frames and compares them with a finished film: bash test.sh /path/to/film.mp4      (FRAMES="330 6000" for others)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
[ -x node/bin/node ] && export PATH="$ROOT/node/bin:$PATH"
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
for n in ${FRAMES:-330 1080 2900 4230 5640 6225}; do
  s=$(awk "BEGIN{printf \"%.6f\", ($n-1)/30}"); e=$(awk "BEGIN{printf \"%.6f\", ($n+1)/30}")   # one frame of run-up
  node src/render.mjs out=work/test w=1920 fps=30 start=$s end=$e force=1 >/dev/null
  a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}"); f=work/test/$(printf %06d $n).jpg
  r=$(ffmpeg -hide_banner -nostats -i $f -ss $a -i "$film" -filter_complex "[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\", $n/30}") s): $r"
done
