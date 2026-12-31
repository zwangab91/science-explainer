export MESA_SHADER_CACHE_DISABLE=true LP_NUM_THREADS=1
N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['dur']*30))")
printf '%s\n' "$@" | xargs -P4 -I{} python3 seg.py {} $N
