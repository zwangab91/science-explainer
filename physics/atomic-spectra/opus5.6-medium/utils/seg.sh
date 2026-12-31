#!/bin/bash
# full render: 30 fps in 240-frame segments, 4 workers
N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['dur']*30))")
seq 0 $(((N-1)/240)) | xargs -P4 -I{} env LP_NUM_THREADS=1 python3 seg.py {} $N
