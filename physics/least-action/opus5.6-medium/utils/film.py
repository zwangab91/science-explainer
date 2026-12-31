from s_end import *
import s_pond
from s_pond import pond,END
f=t0
CUT=[(lambda t:pond(t,'a'),0,f('b1')-.35),(beach,f('b1')-.35,f('b4')-.4),(lambda t:pond(t,'b'),f('b4')-.4,f('c1')-.45),(ball,f('c1')-.45,f('d1')-.5),(lambda t:pond(t,'d'),f('d1')-.5,f('e1')-.6),(mir,f('e1')-.6,f('e5')-.5),(cd,f('e5')-.5,f('e6')-.45),(dots,f('e6')-.45,f('f1')-.5),(thread,f('f1')-.5,f('f3')-.45),(surf,f('f3')-.45,f('f4')-.35),(montage,f('f4')-.35,f('g1')-.5),(lambda t:pond(t,'g'),f('g1')-.5,END+1)]
XF=.5
def frame(t):
    out=None; tx=[]
    for i,(s,a,b) in enumerate(CUT):
        w=float(ss(a-XF/2,a+XF/2,t)) if i else 1.; w*=float(1-ss(b-XF/2,b+XF/2,t)) if i<len(CUT)-1 else 1.
        if w<=0: continue
        im,q=s(t); out=im*w if out is None else out+im*w; tx+=[(z[0],z[1],z[2],z[3],z[4]*w,*z[5:]) for z in q]
    y=post(out,int(round(t*24))); 
    for s,x,yy,sz,a,wt,col,an,*r in tx: text(y,s,x,yy,sz,float(a),wt,col,an,*r)
    fd=float(ss(0,.7,t)*(1-ss(END-1.1,END-.1,t))); return np.clip(y,0,1)*fd
