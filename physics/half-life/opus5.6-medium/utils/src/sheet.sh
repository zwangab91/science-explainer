#!/bin/bash
# sheet.sh out.jpg cols t1 t2 ...
o=$1;c=$2;shift 2;export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1;rm -f out/s_*.png
echo "$@"|tr ' ' '\n'|awk -v n=4 '{a[NR%n]=a[NR%n]" "$1}END{for(i in a)print a[i]}'|xargs -P4 -I{} sh -c "python3 still.py x {} || echo FAIL {}"
python3 - $o $c <<'P'
import sys,glob
from PIL import Image
F=sorted(glob.glob('out/s_*.png'));c=int(sys.argv[2]);w=1920//c;h=w*9//16;o=Image.new('RGB',(1920,h*-(-len(F)//c)))
for i,f in enumerate(F):o.paste(Image.open(f).resize((w,h),Image.LANCZOS),(i%c*w,i//c*h))
o.save(sys.argv[1],quality=90)
P
