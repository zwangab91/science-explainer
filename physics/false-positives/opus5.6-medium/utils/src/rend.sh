# draws every missing frame: bash rend.sh first_second last_second workers
cd "$(dirname "$0")/web"; N=${3:-4}
for k in $(seq 0 $((N-1))); do (for r in 1 2 3; do node render.mjs out=../fr w=1920 fps=24 start=$1 end=$2 n=$N k=$k >> /tmp/r$k.log 2>&1 && break; done) & done; wait; echo "done $1 $2 $(date +%T)" >> /tmp/rdone
