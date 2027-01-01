export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MESA_SHADER_CACHE_DISABLE=true
N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['dur']*24))")
printf '%s\n' ${PIECES:-$(seq 0 $(((N-1)/48)))} | shuf --random-source=script.py | xargs -P4 -I{} sh -c 'python3 seg.py {} '$N' || echo "piece {} failed"'
echo finished
