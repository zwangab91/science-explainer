# Redraws the line 'true for a small room, over a short time' on a dark pill, on the finished frames 1600 to 2032.
# Usage: label.py <folder of frames> <folder for changed frames>
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ProcessPoolExecutor
import sys,os
SRC,DST=sys.argv[1:3]
S='true for a small room, over a short time'
F=ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../fonts/InterDisplay-Medium.otf'),28)
ss=lambda a,b,x:(lambda k:k*k*(3-2*k))(min(1,max(0,(x-a)/(b-a))))
t0,end=65.709,84.69
box=(680,26,1240,86)
W,H=box[2]-box[0],box[3]-box[1]
m=Image.new('L',(W*4,H*4),0);ImageDraw.Draw(m).rounded_rectangle((0,0,W*4-1,H*4-1),H*2,fill=255);m=m.resize((W,H),Image.LANCZOS)
pill=Image.new('RGB',(W,H),(14,16,24));ImageDraw.Draw(pill).text((W/2,H/2),S,font=F,fill=(235,235,240),anchor='mm')
def go(n):
    t=n/24;a=ss(.95,1.25,t-t0);f=1-ss(end-.5,end,t)
    if a*f<=0 or not os.path.exists(f'{SRC}/{n:06d}.jpg'):return 0
    p=f'{SRC}/{n:06d}.jpg';q=f'{DST}/{n:06d}.jpg'
    im=Image.open(p).convert('RGB');c=im.crop(box)
    pf=Image.eval(pill,lambda v:int(v*f))
    c=Image.composite(pf,c,Image.eval(m,lambda v:int(v*a)))
    im.paste(c,box[:2]);im.save(q,quality=96,subsampling=0);return 1
if __name__=='__main__':
    os.makedirs(DST,exist_ok=True)
    with ProcessPoolExecutor(4) as e:print(sum(e.map(go,range(1590,2036),chunksize=20)))
