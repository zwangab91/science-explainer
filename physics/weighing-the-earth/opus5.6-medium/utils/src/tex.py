import numpy as np
from scipy.ndimage import gaussian_filter as G, map_coordinates as MC
from PIL import Image
rg=np.random.default_rng(3);N=1024
def n(sx,sy):x=G(rg.standard_normal((N,N)),(sy,sx),mode='wrap');return x/x.std()
def fb(a,sx,sy):return sum(n(sx/2**i,sy/2**i)*.55**i for i in range(a))
def ramp(v,cs):
    v=np.clip(v,0,1)*(len(cs)-1);i=np.minimum(v.astype(int),len(cs)-2);f=(v-i)[...,None];c=np.array(cs,float);return c[i]*(1-f)+c[i+1]*f
def save(name,a,q=93):Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(f'web/tex/{name}.jpg',quality=q)
def hgt(name,h):h=(h-h.min())/(h.max()-h.min());save(name,h*255)
yy,xx=np.mgrid[0:N,0:N]/N
def wood(name,cs,rings,k=.22):          # grain runs along x
    d=fb(3,220,40);p=yy*rings+d*k*3;g=.5+.5*np.sin(2*np.pi*p+n(200,14)*.8);g=g**1.4
    fine=fb(3,90,1.6);por=np.clip(n(26,.8)-1.35,0,2)
    v=.42+.2*(g-.5)*1.3+.07*fine+.07*fb(2,150,60)
    c=ramp(v,cs)*(1-.38*np.clip(por,0,1))[...,None];save(name,c);hgt(name+'_b',G(-por*1.2+.25*fine+.2*g,.6))
wood('mahog',[(38,12,6),(84,30,14),(128,54,26),(168,84,44)],7)
wood('pine',[(70,48,30),(120,88,58),(158,122,84),(190,156,114)],5,.35)
wood('dark',[(26,18,12),(52,37,25),(80,58,40),(104,80,58)],6,.3)
# lead: dull blue-grey, blotchy oxide, scratches and small dents
b=fb(5,60,60);d=np.zeros((N,N))
for _ in range(420):
    x,y=rg.random(2)*N;r=rg.uniform(3,16);X=(xx*N-x+N/2)%N-N/2;Y=(yy*N-y+N/2)%N-N/2;d-=np.exp(-(X*X+Y*Y)/r/r)*rg.uniform(.2,1)*r/12
sc=.25*np.clip(n(9,.8)-2.5,0,1)+.25*np.clip(n(.8,7)-2.6,0,1)
v=.5+.13*b+.1*n(3,3)*.4+.5*sc+.10*d;save('lead',ramp(v,[(52,55,60),(88,92,98),(124,128,134),(172,175,180)]));hgt('lead_b',G(d+.10*b-.3*sc+.05*n(1.5,1.5),.7));save('lead_r',np.clip(150+34*b-70*sc,60,235))
p=fb(6,120,120);cr=np.abs(fb(4,90,90));cr=np.exp(-(cr/.02)**2)
save('plaster',ramp(.55+.1*p,[(96,88,76),(140,130,112),(176,166,146),(205,197,178)]));hgt('plaster_b',G(p*.3+.1*n(3,3),.8))
save('ivory',ramp(.55+.06*fb(4,300,12)+.05*fb(3,60,60),[(196,178,140),(222,206,170),(238,226,196),(248,240,218)]))
s=np.clip(fb(3,2.2,2.2),-2,2);save('sand',ramp(.5+.2*s,[(110,84,54),(170,138,96),(206,176,130),(236,214,176)]));hgt('sand_b',s)
