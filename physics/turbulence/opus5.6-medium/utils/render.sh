#!/bin/bash
# draw the film in two-second pieces, one process per core; "render.sh 10 20" draws only pieces 10 to 20
cd "$(dirname "$0")"; mkdir -p seg; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['dur']*24))"); L=$(((N-1)/48))
seq ${1:-0} ${2:-$L} | xargs -P${J:-$(nproc)} -I{} python3 seg.py {} $N
