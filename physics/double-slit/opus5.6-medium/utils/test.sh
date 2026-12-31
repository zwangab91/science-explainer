#!/bin/bash
# Draws six frames and compares them with a finished film: bash test.sh /path/to/the-double-slit.mp4
# Needs STEP=prepare and STEP=voice of build.sh first. FRAMES="60 200" chooses other frames.
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; PY=${PY:-$PWD/venv/bin/python}
F=(${FRAMES:-288 1000 2220 3260 4100 5700})
[ -f cache/psi_u.npy ] && [ -f cache/water_e2.npy ] || STEP=prepare bash build.sh
[ -f vo/cues.json ] || STEP=voice bash build.sh
half=$(( (${#F[@]}+1)/2 )); p=()
"$PY" src/onepic.py "${F[@]:0:$half}" & p+=($!)
[ ${#F[@]} -le $half ] || { "$PY" src/onepic.py "${F[@]:$half}" & p+=($!); }
for q in "${p[@]}"; do wait "$q"; done
for n in "${F[@]}"; do
  s=$(awk "BEGIN{printf \"%.3f\", $n/24}"); a=$(awk "BEGIN{printf \"%.4f\", $n?($n-.5)/24:0}")
  r=$(ffmpeg -hide_banner -nostats -i "cache/frame_${n}.png" -ss "$a" -i "$film" -filter_complex "[0:v]scale=out_range=tv:out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame ${n} (${s} s): ${r}"
done
