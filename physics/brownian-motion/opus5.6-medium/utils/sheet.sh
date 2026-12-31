# sheet.sh t1,t2,... cols
cd /root/bm; python3 film.py $1 2>&1 | grep -iE "error|Trace|line" ; python3 - "$1" "${2:-2}" <<'P'
import sys;from PIL import Image
T=[float(x) for x in sys.argv[1].split(',')];c=int(sys.argv[2]);w=1920//c;h=w*9//16
W=Image.new('RGB',(1920,h*((len(T)+c-1)//c)))
for i,t in enumerate(T): W.paste(Image.open(f'/tmp/st/{t:07.2f}.jpg').resize((w,h)),((i%c)*w,(i//c)*h))
W.save('/tmp/c.jpg',quality=88)
P
