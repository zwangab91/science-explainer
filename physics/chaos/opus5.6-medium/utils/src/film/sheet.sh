#!/bin/bash
# sheet.sh out cols times...
o=$1;export T=out/st_$(basename $1 .jpg);c=$2;shift 2;rm -rf $T;mkdir -p $T;printf '%s\n' "$@" | xargs -P4 -n $(( ($#+3)/4 )) env LP_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 still.py x -l 2>&1 | grep -v "^$" | tail -8
montage $T/st_*.jpg -tile ${c}x -geometry +4+4 -background black $o 2>/dev/null || python3 - "$o" "$c" $T <<'P'
import sys,glob;from PIL import Image
f=sorted(glob.glob(sys.argv[3]+"/st_*"));c=int(sys.argv[2]);n=len(f);r=-(-n//c);S=Image.new('RGB',(c*644,r*364))
for i,p in enumerate(f):S.paste(Image.open(p).resize((640,360)),(i%c*644,i//c*364))
S.save(sys.argv[1],quality=88)
P
