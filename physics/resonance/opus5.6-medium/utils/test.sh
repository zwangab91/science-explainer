#!/bin/bash
# Draws six frames and compares them with a finished film: bash test.sh /path/to/Resonance.mp4
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; PY="$PWD/venv/bin/python"; [ -x "$PY" ] || PY=python3
PREPARE_ONLY=1 bash build.sh; cd src
for t in ${TIMES:-6 33 76 107 163 188 201 228}; do
  "$PY" film.py st $t; f=st/t$(printf %06.2f $t).jpg; a=$(awk "BEGIN{printf \"%.4f\", $t-0.02}")
  r=$(ffmpeg -hide_banner -nostats -i $f -ss $a -i "$film" -filter_complex "[0:v]scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p[a];[1:v]trim=end_frame=1[b];[a][b]ssim" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+")
  echo "film at $t s: SSIM $r"
done
