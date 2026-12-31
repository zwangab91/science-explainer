#!/bin/bash
# rs.sh workers : draw the film in parallel; finished pieces are skipped, so it can be stopped and restarted
export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['dur']*24))"); w=$1
for i in $(seq 0 $((w-1))); do python3 seg.py $i $w $N || echo FAIL $i & done; wait
