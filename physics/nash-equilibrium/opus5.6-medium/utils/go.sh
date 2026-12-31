N=$(python3 -c "import json;print(round(json.load(open('timing.json'))['dur']*30))"); echo $N > nframes
seq 0 436 $((N-1)) | xargs -P4 -I{} sh -c 'e=$(({}+436)); [ $e -gt '$N' ] && e='$N'; f=seg/$(printf %05d {}).mp4; [ -f $f ] || (node render.mjs vid {} $e $f.tmp.mp4 > seg/{}.log 2>&1 && mv $f.tmp.mp4 $f)'
echo done > seg/DONE
