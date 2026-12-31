# all words and numbers on screen
import json,math,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from tl import *
KD=json.load(open('sim/kd.json'));LT=json.load(open('weblet/letters.json'))
try:POPE=json.load(open('seg/pope.json'))
except Exception:POPE={}
FN={'s':'fonts/Fraunces.ttf','m':'fonts/Inter500.ttf','b':'fonts/Inter600.ttf'};_c={}
def F(k,s):return _c.setdefault((k,s),ImageFont.truetype(FN[k],s))
WHITE=(246,240,230);AMB=(255,196,112);BLUE=(150,180,230);DIM=(176,186,204)
class Hud:
    def __init__(s):s.im=Image.new('RGBA',(1920,1080),(0,0,0,0));s.d=ImageDraw.Draw(s.im);s.any=False;s.lo=s.hi=0
    def t(s,x,y,txt,k='m',z=36,c=WHITE,a=1,an='mm',tr=0):
        if a<=.004:return
        s.any=True;s.d.text((x,y),txt,font=F(k,z),fill=(*c,int(255*min(1,a))),anchor=an)
    def pow(s,x,y,base,e,k,z,c,a,tail=''):  # number with a raised power
        f,g,h=F(k,z),F(k,int(z*.58)),F('m',int(z*.62));w=f.getlength(base)+g.getlength(e)+(h.getlength(' '+tail) if tail else 0);x-=w/2;s.t(x,y,base,k,z,c,a,'lm');x+=f.getlength(base);s.t(x,y-z*.36,e,k,int(z*.58),c,a,'lm');x+=g.getlength(e)
        if tail:s.t(x,y+z*.05,' '+tail,'m',int(z*.62),c,a,'lm')
    def box(s,x0,y0,x1,y1,c,a,fill=None,r=5):
        if a<=.004:return
        s.any=True;s.d.rounded_rectangle((x0,y0,x1,y1),r,outline=(*c,int(255*a)),width=2,fill=(*fill[:3],int(fill[3]*a)) if fill else None)
    def ring(s,x,y,r,c,a,w=3):
        if a<=.004:return
        s.any=True;s.d.ellipse((x-r,y-r,x+r,y+r),outline=(*c,int(255*a)),width=w)
    def out(s,frame):
        if not s.any:return frame
        A=np.asarray(s.im,np.float32);al=s.im.getchannel('A');b=np.asarray(al.resize((480,270),Image.BOX).filter(ImageFilter.GaussianBlur(3.2)).resize((1920,1080),Image.BILINEAR),np.float32)/255;g=np.linspace(0,1,1080)[:,None,None];sh=1-.72*s.lo*np.clip((g-.70)/.17,0,1)**1.3-.6*s.hi*np.clip((.21-g)/.14,0,1);f=frame*sh*(1-.62*np.minimum(1,b*1.7))[...,None];x=A[...,3:]/255;return f*(1-x)+A[...,:3]*x
def win(t,a,b,f=.35):return sst(a,a+f,t)*(1-sst(b-f,b,t))
# the 33 answers: the first 23 follow from the map (yes = east or north), the rest belong to the invented crowd
ANS=[int(c[2]) for c in KD['cut']]+[1,0,1,1,0,1,0,0,1,1];assert len(ANS)==33
HELLO=''.join(f'{ord(c):08b}' for c in 'hello')
def people(q):
    v=POP/2**q
    if q>=23:
        n=989
        for _ in range(q-23):n=math.ceil(n/2)
        return f'{n:,}'+(' person' if n==1 else ' people')
    if v>=1e9:return f'{v/1e9:.1f} billion people'
    if v>=1e7:return f'{v/1e6:.0f} million people'
    if v>=1e6:return f'{v/1e6:.1f} million people'
    return (f'{round(v,-3):,.0f}' if v>=1e4 else f'{round(v,-2):,.0f}')+' people'
def strip(h,x0,y,w,g,bits,a,upto=99,glow=None,z=17):
    for i,b in enumerate(bits):
        x=x0+i*(w+g);on=i<upto
        c=(AMB if b else BLUE) if on else (96,106,128);h.box(x,y-w/2,x+w,y+w/2,c,a*(.95 if on else .5),(*(AMB if b else (40,60,100)),(70 if b else 90)) if on else None,4)
        if on:h.t(x+w/2,y,str(b),'b',z,(255,232,196) if b else (190,210,245),a)
def draw(f):
    t=f/FPS;h=Hud();C=CUT
    a=win(t,C['title']+.45,C['mapA']+.25,.6);h.t(960,330,'What Is a Bit?','s',168,WHITE,a)
    # ---- the search
    q=sum(t>=Q[k] for k in range(1,34));a=win(t,T('a1')+.2,T('c1')-.15,.6);fl=math.exp(-(t-Q[q])*4) if q else 0
    if a>0:
        h.lo=max(h.lo,a);c=tuple(int(w+(v-w)*fl) for v,w in zip(AMB,WHITE));h.t(960,896,people(q),'s',62,c,a)
        s=sst(T('a2')-.2,T('a2')+.4,t);x0=960-(33*26+32*7)/2;strip(h,x0,985,26,7,ANS,a*s,q)
        if q<33:h.t(960,1034,f'{q} of 33 questions answered' if q else '33 questions','m',24,DIM,a*s)
    def ask(t0,ta,te,txt,ans):
        w=win(t,t0,te,.3)
        if w>0:
            h.hi=max(h.hi,w)
            k=sst(ta-.12,ta+.12,t);z=F('m',44).getlength(txt);y=F('b',44).getlength(ans);h.t(960-(y+24)/2*k,108,txt,'m',44,WHITE,w);h.t(960-(y+24)/2*k+z/2+24,108,ans,'b',44,AMB if ans=='Yes' else BLUE,w*k,'lm')
    ask(T('a2',1)+.2,T('a2',3)+.05,T('a3')+.0,'East of this line?','Yes' if ANS[0] else 'No');ask(T('a3',1)-.1,T('a3',2),T('a4')+.6,'North of this line?','Yes' if ANS[1] else 'No')
    b=[T('b1',k) for k in(1,2,3)];ask(b[0]+.1,Q[24]-.05,b[1]-.02,'Birthday before July?','Yes');ask(b[1]+.0,Q[25]-.05,b[2]-.02,'Even house number?','No');ask(b[2]+.0,Q[26]-.05,T('b2')-.05,'Older than the person next to them?','Yes')
    # ---- the string of answers is the person
    a=win(t,T('c1')+.15,FC+.3,.5)
    if a>0:
        h.lo=max(h.lo,a);up=1-sst(T('c2')+3.6,T('c2')+4.4,t)
        y=930-(1-up)*66;strip(h,960-(33*34+32*8)/2+ (1-up)*0,y,34,8,ANS,a,99,None,21);h.t(960,y-56,'1 answer = 1 bit' if t<T('c2')-.1 else 'You: 33 bits','s',46,AMB if t<T('c2')-.1 else WHITE,a*(1-win(t,T('c2')-.35,T('c2')+.15,.25)))
        h.t(960,y+52,'yes = 1,  no = 0','m',26,DIM,a*up*sst(T('c1')+.6,T('c1')+1.2,t));k=sst(T('c2')+4.0,T('c2')+4.7,t)*a;strip(h,960-(40*28+39*6)/2,1000,28,6,[int(x) for x in HELLO],k,99,None,17);h.t(960,952,'“hello”: 40 bits','s',38,BLUE,k)
    # ---- forks
    a=win(t,T('c3',1)-.2,C['pope']+.4,.5)
    if a>0:
        import forkdrv as fd
        n=max(fd.grown(t),float(fd.V(t)));n=int(round(n));y=880;X0=360
        h.t(X0,y+66,f'{n} fork'+('' if n==1 else 's'),'m',38,DIM,a)
        if n<=20:h.t(X0,y,f'{2**n:,} places' if n else '1 place','s',66,WHITE,a)
        else:h.pow(X0,y,'about 10',str(int(math.floor(n*math.log10(2)+.5))),'s',66,WHITE,a,'places')
        e=T('c3',-1);h.pow(960,110,'Atoms in the universe we can see: 10','78','m',34,DIM,0);k=win(t,e-1.3,C['pope']+.4,.4)
        if k>0:
            p=[('Atoms in the universe we can see: roughly 10','78'),(' to 10','82')];x=960-sum(F('m',36).getlength(u)+F('m',21).getlength(v) for u,v in p)/2
            for u,v in p:h.t(x,110,u,'m',36,WHITE,k,'lm');x+=F('m',36).getlength(u);h.t(x,98,v,'m',21,WHITE,k,'lm');x+=F('m',21).getlength(v)
    # ---- the Pope
    no=T('d1',2)
    ye=T('d2')+1.55;a=win(t,T('d1',1)+.2,T('d2')-.1);k=sst(no-.05,no+.2,t)
    if a>0:
        h.hi=h.lo=a;ask2='Is it the Pope?';h.t(960,108,ask2,'m',44,WHITE,a);h.t(960,166,'No','b',44,BLUE,a*k);kk=sst(T('d1',4)+.9,T('d1',4)+1.5,t)*a;h.t(960,960,'Learned: 0.0000000002 bits','s',50,BLUE,kk)
    a=win(t,T('d2'),T('d3')-.1);h.hi=max(h.hi,a);h.lo=max(h.lo,a);h.t(960,108,'Is it the Pope?','m',44,WHITE,a);h.t(960,166,'Yes','b',44,AMB,a*sst(ye-.35,ye-.1,t));h.t(960,960,'Learned: 33 bits','s',58,AMB,a*sst(T('d2',2)+1.7,T('d2',2)+2.2,t))
    P=POPE.get(str(f))
    if P:
        a=win(t,T('d1',2)-1.0,ye+2.0,.4)*(1-.5*sst(T('d1',3)+.55,T('d1',3)+.9,t)*(1-sst(T('d2'),T('d2')+.5,t)));h.ring(P[0],P[1],26,WHITE,a*.9);h.t(P[0]+40,P[1]-26,'The Vatican','m',28,WHITE,a,'lm')
    a=win(t,T('d3')+.3,C['let']+.35,.4)
    if a>0:
        x=1010;h.t(x,292,'Chance of the answer','m',28,DIM,a,'lm');h.t(1420,292,'What it tells you','m',28,DIM,a,'lm')
        for i,(p,b) in enumerate((('1 in 2',1),('1 in 4',2),('1 in 1,000',10),('1 in a million',20),('1 in 8.3 billion',33))):
            k=sst(T('d3')+.6+i*.62,T('d3')+1.1+i*.62,t)*a;y=366+i*84;h.t(x,y,p,'s',42,WHITE,k,'lm')
            if k>.01:h.any=True;h.d.rounded_rectangle((1420,y-15,1420+b*8.4*k,y+15),4,fill=(*AMB,int(230*k)));h.t(1420+b*8.4*k+16,y,f'{b} bit'+('' if b==1 else 's'),'b',34,AMB,k,'lm')
    # ---- switches and letters
    a=win(t,T('e1',2)+.9,T('e1',3)+.1);h.t(960,985,'One switch: room for 1 bit','s',52,WHITE,a);a=win(t,T('e1',3)+1.3,T('e2')-.2);h.t(960,985,'Eight switches: room for 8 bits','s',52,WHITE,a)
    a=win(t,T('e2')+.3,T('e2',2)+.2);h.t(960,930,'Light: how surprising each letter is, in bits','s',46,AMB,a);h.t(960,992,'Measured with a language model, GPT-2, which guesses the next letter from the ones before','m',26,DIM,win(t,T('e2')+.3,T('e2',2)+.2))
    h.t(960,960,'The cat sat on the m…  What comes next?','s',52,WHITE,win(t,T('e2',2)+.3,T('e3')+.6))
    af=LT['after_m'];bt=lambda c:-math.log2(af[c]);h.t(960,960,f"A: {af['a']*100:.0f}% likely, {bt('a'):.1f} bits",'s',50,BLUE,win(t,T('e3')+1.0,T('e3',1)+.15));h.t(960,960,f"O: {af['o']*100:.0f}% likely, {bt('o'):.1f} bits",'s',50,AMB,win(t,T('e3',1)+.55,T('e3',3)+.2));h.t(960,960,'N: almost certain, 0.0 bits','s',50,BLUE,win(t,T('e3',3)+1.5,T('e4')+.5))
    a=win(t,T('e4')+1.3,T('e4',1)+.1);h.t(960,118,'Claude Shannon, 1951','s',56,WHITE,a);a=win(t,T('e4',1)+.4,T('e4',3)-.1);h.t(960,118,'With plenty of context: 0.6 to 1.3 bits a letter','s',50,WHITE,a);h.t(960,970,f"This short sentence: {LT['mean']:.1f} bits a letter",'s',44,AMB,a)
    a=win(t,T('e4',3)+.2,T('e5')-.1);h.t(960,118,f"{8*len(LT['text'])} switches",'s',56,WHITE,a);h.t(960,970,f"With GPT-2’s guesses, {math.ceil(LT['total'])} would do",'s',50,AMB,a*sst(T('e4',4)+.9,T('e4',4)+1.4,t))
    a=win(t,T('e5',2)-.1,C['wall']+.2);h.t(960,108,f'Random letters: {math.log2(27):.1f} bits each','s',52,AMB,a);h.t(960,960,f"“{LT['text']}”: {LT['mean']:.1f} bits each",'s',44,DIM,a*sst(T('e5',2)+.8,T('e5',2)+1.3,t))
    # ---- close
    e=win(t,D-3.6,D-.5,.6);h.t(960,1000,'Population: Kontur (CC BY 4.0)  ·  Buildings and water: © OpenStreetMap contributors, Overture Maps  ·  Coastlines: Natural Earth','m',24,DIM,e)
    return h
