# equirectangular galactic sky: real stars (HYG) on a procedural Milky Way glow
import numpy as np,csv
from scipy import ndimage as nd
M=np.array([[-0.0548755604,-0.8734370902,-0.4838350155],[0.4941094279,-0.4448296300,0.7469822445],[-0.8676661490,-0.1980763734,0.4559837762]])
S=[]
for r in csv.DictReader(open('assets/hyg.csv')):
    if r['proper']=='Sol':continue
    m=float(r['mag'])
    if m>8.2:continue
    ra,de=float(r['rarad']),float(r['decrad']);v=M@np.array([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)])
    try:bv=float(r['ci'])
    except:bv=.6
    bv=min(max(bv,-.35),1.9);T=4600*(1/(.92*bv+1.7)+1/(.92*bv+.62));S.append([*v,m,T,r['proper']=='Sirius'])
S=np.array(S);np.save('assets/stars.npy',S);print(len(S),S[S[:,5]>0])
W,H=4096,2048;l=(np.arange(W)+.5)/W*2*np.pi-np.pi;b=np.pi/2-(np.arange(H)+.5)/H*np.pi;L,Bb=np.meshgrid(l,b)
x,y,z=np.cos(Bb)*np.cos(L),np.cos(Bb)*np.sin(L),np.sin(Bb);rs=np.random.default_rng(3)
def n3(f,seed):
    g=np.random.default_rng(seed).random((64,64,64));return nd.map_coordinates(g,[(q*f+31.)%64 for q in(x,y,z)],order=1,mode='wrap')
def fbm(f,s,o=6): return sum(n3(f*2**i,s+i)*.5**(i+1) for i in range(o))
f1=fbm(3,1);f2=fbm(5,20);f3=fbm(9,40)
bb=np.degrees(Bb)+4*(f1-.5);w=7+7*np.exp(-(np.degrees(L)/28)**2)
g=np.exp(-abs(bb)/w)*(.35+.9*np.exp(-(np.degrees(L)/45)**2)+.25*np.cos(L/2)**2)*(.55+.9*f2)
du=np.exp(-(np.degrees(Bb)/(4.2+5*f1))**2)*np.clip((f3*.6+f2*.6-.50)*5,0,1);g*=1-.85*du
im=(g[...,None]*np.array([.95,.90,.95])+(np.exp(-(np.degrees(L)/20)**2-(np.degrees(Bb)/9)**2)*.5*(1-.8*du))[...,None]*np.array([1.,.78,.5]))
np.save('assets/mw.npy',im.astype('f2'))
from PIL import Image;Image.fromarray((np.clip(im,0,1)*255).astype('u1')).resize((1024,512)).save('t_mw.jpg')
