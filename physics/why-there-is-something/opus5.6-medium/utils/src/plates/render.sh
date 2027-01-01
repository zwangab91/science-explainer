#!/bin/bash
# Draws all 77 Blender pictures: render.sh /path/to/python. Arguments: output, sand level (0 to 1), light, width, height, samples, threads
set -euo pipefail
PY=$1; cd "$(dirname "$(readlink -f "$0")")"; mkdir -p o
"$PY" box.py o/b_full.exr 1 base 1920 1080 64 4
"$PY" box.py o/b_00.exr 0 base 1920 1080 48 4
for i in 12 1 2 3 4 5 6 7 8 9 10 11 13 14 15 16 17 18 19 20 21 22 23; do
  l=$("$PY" -c "print(round($i/24,4))"); n=$(printf %02d $i)
  "$PY" box.py o/b_$n.exr $l base 1280 720 24 4; "$PY" box.py o/f_$n.exr $l flash 960 540 20 4
done
"$PY" box.py o/f_00.exr 0 flash 960 540 24 4; "$PY" box.py o/f_24.exr 1 flash 960 540 24 4
"$PY" bal.py 1280 720 40 4 0 24 24            # brass balance: 24 steps of tilt
"$PY" field.py o/field.exr 1920 1080 64 4     # endless field of boxes
"$PY" grains.py o/grains.exr 2400 1350 110 4 x  # four gold grains
"$PY" person.py o/person.exr 1920 1080 64 4   # woman beside a box of space
