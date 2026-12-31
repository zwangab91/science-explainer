#!/bin/bash
# rs.sh workers seg...
export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['dur']*24))");w=$1;shift
echo "$@"|tr ' ' '\n'|xargs -P$w -I{} sh -c "python3 seg.py {} $N || echo FAIL {}"
