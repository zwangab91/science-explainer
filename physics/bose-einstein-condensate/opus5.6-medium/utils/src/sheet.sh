#!/bin/bash
# sheet.sh out cols times...
o=$1;c=$2;shift 2;rm -f out/st_*;printf '%s\n' "$@" | xargs -P4 -n $(( ($#+3)/4 )) env LP_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 still.py x -l 2>&1 | grep -v "^$" | tail -8
montage out/st_*.jpg -tile ${c}x -geometry +4+4 -background black $o 2>/dev/null || python3 - "$o" "$c" <<'P'
import sys,glob;from PIL import Image
f=sorted(glob.glob('out/st_*'));c=int(sys.argv[2]);n=len(f);r=-(-n//c);S=Image.new('RGB',(c*964,r*544))
for i,p in enumerate(f):S.paste(Image.open(p),(i%c*964,i//c*544))
S.save(sys.argv[1],quality=88)
P
