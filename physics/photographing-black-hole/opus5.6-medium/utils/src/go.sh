#!/bin/bash
# 4 s segments; $1 = workers, rest = segment numbers
P=$1;shift;export LP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;echo $@|tr ' ' '\n'|xargs -P$P -I{} python3 seg.py {}
