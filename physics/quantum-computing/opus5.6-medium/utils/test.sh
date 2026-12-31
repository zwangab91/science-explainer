#!/bin/bash
# Draws eight frames and compares them with a finished film: bash test.sh /path/to/film.mp4
#   ORIG=/folder/of/original/frames also compares with the uncompressed originals, if you have them
# Each frame follows two run-up frames, because labels and the browser's first picture depend on the frame before.
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export PATH="$ROOT/node/bin:$PATH" CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}
F=(${FRAMES:-120 470 1700 2700 3120 4200 5200 5760}); o=$ROOT/test-frames; rm -rf "$o"; p=()
h=$(( (${#F[@]}+3)/4 )); for ((i=0;i<${#F[@]};i+=h)); do node src/web/render.mjs out="$o" w=1920 frames=$(IFS=,; echo "${F[*]:i:h}") & p+=($!); done; for q in "${p[@]}"; do wait $q; done
for n in "${F[@]}"; do g=$(printf %06d $n)
  s=$(awk "BEGIN{printf \"%.3f\", $n/24}"); a=$(awk "BEGIN{printf \"%.4f\", $n?($n-.5)/24:0}")
  r=$(ffmpeg -hide_banner -nostats -i "$o/$g.jpg" -ss $a -i "$film" -filter_complex "[0:v]scale=out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  x=; if [ -n "${ORIG:-}" ]; then cmp -s "$o/$g.jpg" "$ORIG/$g.jpg" && x="same bytes as the original" || x="differs from the original"; fi
  echo "film frame $n (${s} s): $r $x"
done
