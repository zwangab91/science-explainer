mkdir -p seg; export LP_NUM_THREADS=1
N=7982; seq 0 240 $((N-1)) | xargs -P4 -I{} bash -c 'a={};b=$((a+240));[ $b -gt '$N' ]&&b='$N';o=seg/$(printf %05d $a).mp4;[ -f $o ]||../v/bin/python rnd.py r $a $b $o 2>>render.err'
echo done > render.done
