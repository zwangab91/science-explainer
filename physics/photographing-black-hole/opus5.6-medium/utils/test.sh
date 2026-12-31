#!/bin/bash
# Draws eight frames and compares them with a finished film: ./test.sh "/path/to/Photographing a Black Hole.mp4"
# Two of them are ray-traced (frames 2400 and 2880) and take about a minute each. FRAMES="100 200" picks other frames.
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; PY=${PY:-$ROOT/venv/bin/python}
export LP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PLATES=test/plates; FRAMES=${FRAMES:-190 700 1440 2400 2880 3790 4420 5600}
[ -f src/libgas.so ] && [ -f src/sdf ] && [ -f src/cache/night-sky.rgb ] || STEP=prepare ./build.sh
cd src; mkdir -p test/plates; for s in 0 1; do for j in 0 11; do truncate -s 149299200 test/plates/${s}_$(printf %02d $j).raw; done; done
for n in $FRAMES; do      # single pictures for the ray-traced shots, put at their place in otherwise empty files
  read s i < <(awk "BEGIN{t=$n/24; if(t>=97.05&&t<102.9)print 0,int((t-97.05)*24+1e-6); else if(t>=117.9&&t<123.3)print 1,int((t-117.9)*24+1e-6); else print -1,0}")
  [ $s = -1 ] && continue
  t=$(awk "BEGIN{printf \"%.8f\",$i/24}"); ./sdf $s $t $(awk "BEGIN{printf \"%.8f\",($i+1)/24}") 24 1920 1080 3 test/one.raw 4096 2048 4096 2048
  dd if=test/one.raw of=test/plates/${s}_$(printf %02d $((i/12))).raw bs=12441600 seek=$((i%12)) conv=notrunc status=none
done
"$PY" frame.py test/frames $FRAMES
for n in $FRAMES; do a=$(awk "BEGIN{a=($n-.5)/24;printf \"%.4f\",a<0?0:a}")
  r=$(ffmpeg -hide_banner -nostats -i test/frames/$n.png -ss $a -i "$film" -filter_complex "[0:v]scale=out_color_matrix=bt709,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,split[c][d];[a][c]ssim;[b][d]psnr" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+|average:[0-9.a-z]+" | sort -u | tr '\n' ' ')
  echo "film frame $n ($(awk "BEGIN{printf \"%.3f\",$n/24}") s): $r"
done
