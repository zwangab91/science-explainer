#!/bin/bash
# Draws six frames and compares them with a finished film: ./test.sh /path/to/neutrino-oscillation.mp4
# FRAMES="47 300" chooses others. RAW=/folder/of/original/frames also compares with uncompressed originals, if you have them.
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; [ ! -d node/bin ] || export PATH=$ROOT/node/bin:$PATH
export CHROME=${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}; cd src; rm -rf t; mkdir t
F=${FRAMES:-400 1300 2800 4200 4900 6300}
L=; for n in $F; do L=$L,$((n>0?n-1:0)),$n; done            # one run-up frame before each
node app/render.mjs out=t w=1920 fps=30 frames=${L#,}
for n in $F; do f=$(printf %06d $n); a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/30}"); [ $n != 0 ] || a=0
  r=$(ffmpeg -hide_banner -nostats -i t/$f.jpg -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  x=; [ -z "${RAW:-}" ] || { cmp -s t/$f.jpg "$RAW/$f.jpg" && x="identical to the original frame" || x="differs from the original frame"; }
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\", $n/30}") s): $r $x"; done
