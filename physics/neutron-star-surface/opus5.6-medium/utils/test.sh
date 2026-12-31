#!/bin/bash
# Draws six frames and compares them with a finished film: bash test.sh /path/to/film.mp4     (after setup.sh and STEP=prepare bash build.sh)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; PY=${PY:-$PWD/venv/bin/python}; mkdir -p work/test
for n in ${FRAMES:-72 700 1400 2950 4680 5300}; do
  "$PY" -c "import sys;sys.path.insert(0,'src');from film import frame;from PIL import Image;Image.fromarray(frame($n/24)).save('work/test/$n.png')" 2>/dev/null
  a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/24}")
  r=$(ffmpeg -hide_banner -nostats -i work/test/$n.png -ss $a -i "$film" -filter_complex "[0:v]scale=out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\", $n/24}") s): $r"
done
