#!/bin/bash
# Draws a few frames and compares them with a finished film: ./test.sh /path/to/magnets-and-phase-transitions.mp4
# Run first: for s in voice sims; do STEP=$s ./build.sh; done
# Blender pictures needed by these frames are made here if they are missing (about a minute).
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; PY=${PY:-$ROOT/venv/bin/python}
export FONTCONFIG_FILE=$ROOT/fonts/fonts.conf LIBGL_ALWAYS_SOFTWARE=1 GALLIUM_DRIVER=llvmpipe; cd src; mkdir -p test nail
for f in ../plates/*.exr; do [ -f nail/$(basename $f) ] || cp $f nail/; done
[ -f nail/fall012.exr ] || SPP=20 "$PY" nailrun.py fall 12 13 >/dev/null 2>&1
[ -f nail/end038.exr ] || RW=1440 SPP=10 "$PY" nailend.py 38 39 1 end >/dev/null 2>&1
for n in ${FRAMES:-48 288 411 1000 1500 2160 2600 2976 3150 3500 3700 4200 4850 5025 5280 5476 5580}; do
  LP_NUM_THREADS=1 "$PY" -c "
from main import frame
from PIL import Image
Image.fromarray(frame($n)).save('test/$n.png')"
  s=$(awk "BEGIN{printf \"%.3f\", $n/24}"); a=$(awk "BEGIN{printf \"%.4f\", ($n-.5)/24}")
  r=$(ffmpeg -hide_banner -nostats -i test/$n.png -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($s s): $r"
done
