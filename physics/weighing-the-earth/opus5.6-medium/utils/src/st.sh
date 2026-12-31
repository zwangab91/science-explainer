# st.sh w sheet t,t,t   parallel stills + contact sheet
cd "$(dirname "$0")/web"; w=$1; sh=$2; IFS=, read -ra T <<< "$3"; d=$(mktemp -d); n=${4:-4}
for k in $(seq 0 $((n-1))); do l=""; for i in "${!T[@]}"; do [ $((i%n)) = $k ] && l="$l,${T[$i]}"; done; [ -n "$l" ] && timeout 500 node render.mjs out=$d w=$w list=${l:1} > $d/$k.log 2>&1 & done; wait; grep -hE "ERR|LOG|timeout|Error|^init" $d/*.log | sort | uniq -c | head -20
python3 - $sh $d <<'P'
import glob,sys;from PIL import Image,ImageDraw
f=sorted(glob.glob(sys.argv[2]+'/*.jpg'));c=3;o=Image.new('RGB',(1920,360*(-(-len(f)//c))))
for i,p in enumerate(f):
    im=Image.open(p).resize((640,360));ImageDraw.Draw(im).text((5,5),p[-10:-4],fill=(255,255,0));o.paste(im,(i%c*640,i//c*360))
o.save(sys.argv[1],quality=90)
P
