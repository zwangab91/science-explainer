#!/bin/bash
# look.sh out.jpg segs... : 3 frames of each
o=$1;shift;rm -rf out/k;mkdir -p out/k;for s in "$@";do [ -f seg/$s.mp4 ]&&ffmpeg -y -loglevel error -i seg/$s.mp4 -vf "select='not(mod(n-4,16))',scale=640:-1,tile=3x1" -frames:v 1 out/k/$s.jpg;done
python3 - $o <<'P'
import glob,sys;from PIL import Image,ImageDraw
f=sorted(glob.glob('out/k/*.jpg'));S=Image.new('RGB',(1920,362*len(f)))
for i,p in enumerate(f): S.paste(Image.open(p),(0,362*i));ImageDraw.Draw(S).text((5,362*i+5),p[-7:-4],fill='white')
S.save(sys.argv[1])
P
