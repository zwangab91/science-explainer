# st.sh w sheet t,t,t...   parallel stills + contact sheet
cd ~/w/web; w=$1; sh=$2; IFS=, read -ra T <<< "$3"; rm -rf /tmp/st; n=${4:-2}
for k in $(seq 0 $((n-1))); do l=""; for i in "${!T[@]}"; do [ $((i%n)) = $k ] && l="$l,${T[$i]}"; done; [ -n "$l" ] && timeout 500 node render.mjs out=/tmp/st w=$w list=${l:1} > /tmp/st$k.log 2>&1 & done; wait; grep -hE "ERR|LOG|timeout" /tmp/st[0-9].log | sort | uniq -c | head -20
python3 - $sh <<'P'
import glob,sys;from PIL import Image,ImageDraw
f=sorted(glob.glob('/tmp/st/*.jpg'));c=3;o=Image.new('RGB',(1920,360*(-(-len(f)//c))))
for i,p in enumerate(f):
    im=Image.open(p).resize((640,360));ImageDraw.Draw(im).text((5,5),p[-10:-4],fill=(255,255,0));o.paste(im,(i%c*640,i//c*360))
o.save(sys.argv[1],quality=90)
P
