#!/bin/bash
# rs.sh workers segment-numbers...   (each segment = 48 frames = 2 s)
export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MESA_SHADER_CACHE_DISABLE=true
P=$1;shift;N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['dur']*24))")
printf '%s\n' "$@" | xargs -P$P -I{} sh -c "python3 seg.py {} $N || echo FAIL {}" >> all.log 2>&1
