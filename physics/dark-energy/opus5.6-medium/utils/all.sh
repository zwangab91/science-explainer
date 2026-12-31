#!/bin/bash
mkdir -p seg cache
export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -c "
for k in range(136):
    print(k)" | xargs -P4 -I{} sh -c "python3 seg.py {} 6492 >/dev/null 2>>err.log || echo FAIL {}" > all.log 2>&1; echo done >> all.log
