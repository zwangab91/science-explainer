#!/bin/bash
# sheet.sh name times... : quick half-size contact sheet
n=$1; shift; rm -f out/$n*_*.png; echo "$@"|tr ' ' '\n'|xargs -P4 -I{} env LP_NUM_THREADS=1 RW=960 RH=540 python3 still.py $n {} 2>&1 | grep -v -E '^[0-9.]+ [0-9.]+$'
ffmpeg -v error -y -pattern_type glob -i "out/${n}_*.png" -vf "tile=2x$(( ($#+1)/2 ))" -frames:v 1 out/$n.jpg
