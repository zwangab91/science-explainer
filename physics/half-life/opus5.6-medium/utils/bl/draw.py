# charcoal horse, painted with many grainy dabs
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,zoom
R=np.random.default_rng(3);W,H=3000,2100;S=W/104
A=np.zeros((H,W),'f4')
def cr(P,n=60):
    P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        t=np.linspace(0,1,n,endpoint=False)[:,None];a,b,c,d=Q[i-1:i+3];o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.vstack(o+[P[-1:]])
def stroke(P,w=.55,d=1.,rep=2,jit=.25,taper=True):
    for k in range(rep):
        c=cr(P);c=c+gaussian_filter(R.normal(0,1,c.shape),(14,0))*jit*3+R.normal(0,jit*.6,2);L=len(c)
        pr=np.clip(.75+gaussian_filter(R.normal(0,1,L),10)*1.6,.25,1.3)
        for i in range(0,L):
            u=i/L;ww=1.25*w*(.55+.45*np.sin(np.pi*min(1,max(0,u*.92+.04))) if taper else 1)*pr[i];x,y=(c[i]+[2,2])*S;r=int(ww*S*1.2)+2
            x0,y0=int(x)-r,int(y)-r
            if x0<0 or y0<0 or x0+2*r>=W or y0+2*r>=H: continue
            g=np.arange(2*r)-r;q=np.hypot(*np.meshgrid(g,g))/(ww*S*.6);A[y0:y0+2*r,x0:x0+2*r]+=np.exp(-q**4)*d*.16*pr[i]
def smudge(P,w,d):
    m=np.zeros_like(A)[::10,::10];c=cr(P,20)
    yy,xx=np.mgrid[:m.shape[0],:m.shape[1]]
    for x,y in (c+2)*S/10: m+=np.exp(-((xx-x)**2+(yy-y)**2)/(w*S/10)**2)
    m=np.clip(m/6,0,1);A[:]+=zoom(m,10,order=1)[:H,:W]*d
stroke([(24.5,9),(19,14.5),(15,20),(11.5,26),(8.2,31)],.7,1.2,3)
stroke([(8.2,31),(7.8,33.5),(9.5,36),(13,35.6),(17,33),(22,31.5),(26,29.5)],.6,1.1,2)
stroke([(9.5,33.8),(12.5,33.4)],.35,1,1)
stroke([(24.5,9.5),(24,5.2),(27,8.2)],.5,1.2,2)
stroke([(26,29),(28.5,36),(30,43),(33,50)],.7,1,2)
stroke([(26.5,8.5),(33,11.5),(41,18),(50,21.8),(62,22.6),(74,20.6),(82,22.6),(87,29),(88.2,38)],.8,1.2,3)
stroke([(37,50.5),(48,53),(60,52),(71,47)],.65,1,2)
stroke([(33,50),(33.6,58),(31.8,66),(30.5,69.5),(34.5,69.8),(36,65),(38,58),(39.5,51)],.55,1,2)
stroke([(41,51),(42.5,59),(41,67)],.45,.8,1)
stroke([(88.2,38),(84.5,46.5),(87.2,55),(85,64),(84,69.3),(80.4,69.3),(81.4,62),(81.4,56),(76,50),(71,46.5)],.6,1,2)
stroke([(76,51),(74.5,59),(75,67)],.45,.8,1)
stroke([(86,26.5),(92,33),(93.5,43),(91.5,52)],.7,1,3,.6)
stroke([(16.2,19.6),(17.4,18.6),(18.6,19.6)],.4,1.4,2)
for i in range(26):
    u=i/25;x=25.5+19*u;y=8.2+11.6*u**1.15;stroke([(x,y),(x+1.6+R.normal(0,.5),y+3.2+2.4*np.sin(np.pi*u)),(x+2.5+R.normal(0,.8),y+6.5+3*np.sin(np.pi*u))],.4,.8,1,.2)
smudge([(28,12),(35,17),(43,24)],3.0,.55);smudge([(9.5,31),(12,33)],2.4,.55);smudge([(48,48.5),(60,48.5),(70,44)],2.8,.3);smudge([(84,28),(85.5,38),(82,46)],2.8,.3);smudge([(30,36),(33,44)],2.6,.28)
n=gaussian_filter(R.normal(0,1,(H,W)),1.6);n/=n.std();n2=gaussian_filter(R.normal(0,1,(H,W)),7);n2/=n2.std()
A=np.clip(A*2.3,0,1.4)*np.clip(.72+.42*n+.25*n2,0,1.15)
Image.fromarray((np.clip(A,0,1)*255).astype('u1')).save('horse.png')
