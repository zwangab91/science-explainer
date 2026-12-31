import numpy as np,random
from PIL import Image,ImageDraw,ImageFilter
R=random.Random(12);S=6144;im=Image.new('RGB',(S,S),(60,60,70));h=Image.new('L',(S,S),90);g=ImageDraw.Draw(im);gh=ImageDraw.Draw(h)
pal=[(104,110,150),(84,120,150),(120,104,150),(96,130,140),(150,130,100),(90,96,130),(128,132,150),(110,120,130),(80,110,130),(136,110,140)]
def fill(x0,y0,x1,y1,c,depth):
    k=R.random();w,hh=x1-x0,y1-y0;j=lambda v:tuple(int(max(0,min(255,q*v))) for q in c)
    g.rectangle((x0,y0,x1,y1),j(R.uniform(.55,.9)));gh.rectangle((x0,y0,x1,y1),R.randrange(80,170))
    if k<.5: # memory-like array
        p=R.choice((6,8,12));q=R.choice((5,9,14))
        for y in range(int(y0)+4,int(y1)-4,p):g.line((x0+4,y,x1-4,y),j(1.15),max(1,p//3));gh.line((x0+4,y,x1-4,y),220,max(1,p//3))
        for x in range(int(x0)+4,int(x1)-4,q*7):g.line((x,y0+4,x,y1-4),j(.45),3);gh.line((x,y0+4,x,y1-4),40,3)
    else: # logic: random fine rows
        for y in range(int(y0)+3,int(y1)-3,5):
            x=x0+3
            while x<x1-3:
                l=R.randrange(6,46);v=R.uniform(.5,1.35)
                g.line((x,y,min(x1-3,x+l),y),j(v),3);gh.line((x,y,min(x1-3,x+l),y),int(90*v+60),3);x+=l+R.randrange(2,8)
def split(x0,y0,x1,y1,d,c):
    w,hh=x1-x0,y1-y0
    if d==0 or min(w,hh)<130 or (d<3 and R.random()<.2):fill(x0+3,y0+3,x1-3,y1-3,c,d);return
    if d>4 or R.random()<.35:c=R.choice(pal)
    t=R.uniform(.3,.7)
    if w>hh:split(x0,y0,x0+w*t,y1,d-1,c);split(x0+w*t,y0,x1,y1,d-1,c)
    else:split(x0,y0,x1,y0+hh*t,d-1,c);split(x0,y0+hh*t,x1,y1,d-1,c)
split(40,40,S-40,S-40,9,pal[0]);im.save('bl/die.png');h.filter(ImageFilter.GaussianBlur(.7)).save('bl/dieh.png')
