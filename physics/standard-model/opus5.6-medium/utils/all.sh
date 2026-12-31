export MESA_SHADER_CACHE_DISABLE=true
for w in 0 1 2 3; do LP_NUM_THREADS=1 python3 seg.py $(seq $w 4 63) > seg/log$w 2>&1 & done; wait
