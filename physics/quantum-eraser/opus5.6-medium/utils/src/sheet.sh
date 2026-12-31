# sheet.sh out.jpg cols t1 t2 ... : render stills on 4 workers, make a contact sheet
o=$1; c=$2; shift 2; rm -rf /tmp/q/st; mkdir -p /tmp/q/st; cd /tmp/q/web
for k in 0 1 2 3; do l=""; i=0; for t in "$@"; do [ $((i%4)) = $k ] && l="$l,$t"; i=$((i+1)); done; [ -n "$l" ] && (S=${S:-.4} timeout 100 node render.mjs stills "${l#,}" ../st 2>&1 | grep -v '^$' | head -8) & done; wait
cd ../st; python3 - "$o" "$c" <<'P'
import sys,glob
from PIL import Image,ImageDraw
f=sorted(glob.glob('*.jpg'));c=int(sys.argv[2]);I=[Image.open(x) for x in f];w,h=I[0].size
S=Image.new('RGB',(w*c,h*-(-len(I)//c)))
for i,(n,m) in enumerate(zip(f,I)): S.paste(m,(i%c*w,i//c*h));ImageDraw.Draw(S).text((i%c*w+6,i//c*h+4),n[:-4],fill='yellow')
S.save(sys.argv[1],quality=88)
P
