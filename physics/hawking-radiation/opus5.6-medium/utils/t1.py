import time,sys
from lake import *
from eng import postp
from PIL import Image
def show(o,n,e=1.,b=.16):Image.fromarray(postp(o,e,b)).save(f'../out/{n}.png')
S=dict(W=960,H=540)
t0=time.time();o=lake(open=0,flow=0,cy=-9,cz=.9,tz=1.1,foam=0,amb=.05,ambE=.0,t=3,dusk=.45,sky=2.2,skrot=1.2,cx=0,tx=2,**S);print(time.time()-t0);show(o,'s1',9)
t=5;U=Uf(t)[:,None];w=.35;h=(U/w)*np.exp(-(U/w)**2)*ang(-1.2,.5)[None]*1/(1+RR/8)[:,None]
t0=time.time();o=lake(h*.35,np.maximum(h,0)**1.6*3+np.minimum(h,0)*1.,lan=[[3,-1.5,0,1,1],[-2.4,-1,0,1,1],[-5,4,0,1,1]],rip=1,cy=-7,cz=3.4,tz=-.4,ring=.35,t=4,dusk=.5,sky=2,**S);print(time.time()-t0);show(o,'s2',8)
t0=time.time();o=tanks(cx=-14,cy=-22,cz=9,tx=4,ty=40,tz=8,haze=.0015,sky=2.2,dusk=.45,skrot=1.2,**S);print(time.time()-t0);show(o,'s3',9)
