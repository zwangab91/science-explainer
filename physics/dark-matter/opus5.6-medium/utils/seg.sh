# see BUILD.md
N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['dur']*24))"); seq 0 $(((N-1)/120)) | xargs -P4 -I{} env LP_NUM_THREADS=1 python3 seg.py {} $N
