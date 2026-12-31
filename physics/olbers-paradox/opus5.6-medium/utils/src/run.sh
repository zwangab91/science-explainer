#!/bin/bash
R="$(cd "$(dirname "$0")/.." && pwd)"
# run.sh [segment numbers]; default all. 4 workers.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1;mkdir -p "$R"/seg;cd "$R"/src
L="${@:-$(seq 0 117)}";echo $L|tr ' ' '\n'|xargs -P4 -I{} sh -c "python3 seg.py {} || echo FAIL {}";echo RUNDONE
