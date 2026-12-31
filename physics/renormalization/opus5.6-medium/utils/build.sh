# renders the 32 parts (4 at a time) and joins them
set -e
cd /tmp/w; export LP_NUM_THREADS=1
seq 0 31 | xargs -P4 -I{} python3 seg.py {} 7583
bash fin.sh
