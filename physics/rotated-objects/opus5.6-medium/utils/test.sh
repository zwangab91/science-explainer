#!/bin/bash
# draws six frames and compares them with a film file:  bash test.sh film.mp4
set -euo pipefail
F=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; PY=${PY:-$PWD/venv/bin/python}; cd src; mkdir -p frames
export GALLIUM_OVERRIDE_CPU_CAPS=${GALLIUM_OVERRIDE_CPU_CAPS-avx}
for n in 100 1700 3200 5500 5660 6360; do
  LP_NUM_THREADS=1 "$PY" frames.py $n
  echo -n "frame $n: "; ffmpeg -hide_banner -i "$F" -i frames/$n.png -filter_complex "[0:v]select=eq(n\,$n),scale=in_color_matrix=bt709:out_color_matrix=bt709,format=gbrp[a];[1:v]format=gbrp[b];[a][b]psnr" -frames:v 1 -f null - 2>&1 | grep -o 'average:[0-9.a-z]*'
done
