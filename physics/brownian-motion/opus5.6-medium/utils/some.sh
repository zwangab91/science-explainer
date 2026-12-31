#!/bin/bash
# some.sh P K1 K2 ... : render the given 2 s pieces, P at a time
cd /root/bm; export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MESA_SHADER_CACHE_DISABLE=true
N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['dur']*24))"); P=$1; shift
echo $@ | tr ' ' '\n' | xargs -P$P -I{} sh -c "python3 seg.py {} $N || echo FAIL {}" >> all.log 2>&1; echo done >> all.log
