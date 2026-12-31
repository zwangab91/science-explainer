# rr.sh start end workers
for k in $(seq 0 $(($3-1))); do node render.mjs out=fr fps=30 start=$1 end=$2 n=$3 k=$k > r$1_$k.log 2>&1 & done; wait
