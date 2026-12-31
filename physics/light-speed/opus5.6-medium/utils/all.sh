export OMP_NUM_THREADS=1; mkdir -p /root/film/out/ch
N=$(python3 -c "import json;print(int(json.load(open('/root/film/out/cues.json'))['total']*30))")
for a in $(seq 0 90 $((N-1))); do b=$((a+90)); [ $b -gt $N ] && b=$N; f=$(printf /root/film/out/ch/%05d.mp4 $a); [ -e $f ] || echo $a $b $f; done | shuf --random-source=<(yes) | xargs -P4 -L1 python3 /root/film/src/render.py seq
