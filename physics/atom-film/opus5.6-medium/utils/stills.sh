#!/bin/bash
# stills.sh name times...
cd ~/w; rm -f out/s_*.ppm; n=$1; shift; a=("$@"); for k in 0 1 2 3; do l=(); for ((i=k;i<${#a[@]};i+=4)); do l+=(${a[i]}); done; [ ${#l[@]} -gt 0 ] && ./render ${RW:-960} ${RH:-540} list ${l[@]} & done; wait; echo
v/bin/python - $n <<'P'
import glob,sys
from PIL import Image,ImageDraw
f=sorted(glob.glob('out/s_*.ppm'));c=3 if len(f)>2 else len(f);w=640 if c==3 else 960;h=w*9//16;r=-(-len(f)//c)
S=Image.new('RGB',(c*w,r*h))
for i,x in enumerate(f):
    im=Image.open(x).resize((w,h));ImageDraw.Draw(im).text((6,4),x[6:-4],fill='white');S.paste(im,(i%c*w,i//c*h))
S.save(f'out/{sys.argv[1]}.png')
P
