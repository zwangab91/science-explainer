#!/bin/bash
# sheet.sh out cols files...
o=$1;c=$2;shift 2;python3 - "$o" "$c" "$@" <<'P'
import sys
from PIL import Image
o,c,*f=sys.argv[1:];c=int(c);W=800;H=450;r=-(-len(f)//c);im=Image.new('RGB',(W*c,H*r))
for i,x in enumerate(f):im.paste(Image.open(x).resize((W,H)),((i%c)*W,(i//c)*H))
im.save(o,quality=88)
P
