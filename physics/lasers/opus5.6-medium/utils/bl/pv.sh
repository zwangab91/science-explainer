# usage: pv.sh out names...
o=$1;shift;python3 - $o "$@" <<'P'
import sys;from PIL import Image
n=sys.argv[2:];o=Image.new('RGB',(1920,360*(-(-len(n)//3))))
for i,k in enumerate(n):
    try:o.paste(Image.open(f'/root/w/web/a/{k}.png').resize((640,360)),(i%3*640,i//3*360))
    except Exception as e:print(k,e)
o.save(sys.argv[1])
P
