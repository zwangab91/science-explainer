# vid.sh scale fps outdir chunkFrames
cd /tmp/q/web; mkdir -p $3; N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['total']*$2))")
seq 0 $4 $((N-1)) | S=$1 xargs -P4 -I{} sh -c 'e=$(({}+'$4')); [ $e -gt '$N' ] && e='$N'; f='$3'/$(printf %05d {}).mp4; [ -f $f ] || (node render.mjs vid {} $e $f.tmp.mp4 '$2' > '$3'/{}.log 2>&1 && mv $f.tmp.mp4 $f)'
echo done > $3/DONE
