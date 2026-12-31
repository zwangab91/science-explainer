import numpy as np,sys
from scipy.ndimage import map_coordinates,gaussian_filter,zoom
from PIL import Image
M=1600
def pn(seed,beta,lo=0): # power-law noise, unit variance, tileable
    r=np.random.default_rng(seed);f=np.fft.fftfreq(M)[:,None];g=np.fft.rfftfreq(M)[None];k=np.sqrt(f*f+g*g)*M;k[0,0]=1e9
    n=np.fft.irfft2(np.fft.rfft2(r.normal(size=(M,M)))*np.where(k<lo,0,k**(-beta/2)),(M,M)).astype('f4');return (n-n.mean())/n.std()
def galaxy(seed,wind,armw,bar,inc,pa,out,N=9_000_000,G=1536,dustk=2.6):
    ax=(np.arange(M)+.5)/M*2.3-1.15;X,Y=np.meshgrid(ax,ax);R=np.hypot(X,Y);T=np.arctan2(Y,X)
    w=pn(seed,3.2,2);w2=pn(seed+1,2.7,4);f=pn(seed+2,2.2,8);f2=pn(seed+3,2.5,6)
    ph=2*(T-wind*np.log(R+.02))+.55*w+.25*w2
    A=(.5+.5*np.cos(ph))**(armw*1.8);A3=(.5+.5*np.cos(2*ph+1.1+w))**3*.35*np.clip((R-.35)*3,0,1)
    A=A+A3;inn=np.clip((R-(.20 if bar else .07))/.12,0,1);ed=1-np.clip((R+.05*w-.80)/.25,0,1);ed=ed*ed*(3-2*ed)
    fil=np.exp(.75*f)
    old=np.exp(-R/.26)*ed*(1+.5*A*inn)
    if bar: old+=1.1*np.exp(-((X*.97+Y*.24)/.24)**4-((-X*.24+Y*.97)/.075)**2)*.8
    yng=np.exp(-R/.40)*ed*inn*A*np.exp(.75*f+.4*w2)
    # dust: thin ridged lanes on the inside of the arms plus feathers
    lane=np.exp(-((np.mod(ph+.95+np.pi,2*np.pi)-np.pi)/.42)**2);rid=np.exp(-np.abs(f2)*2.6)*.9+np.exp(-np.abs(w2)*3.)*.6
    D=dustk*np.exp(-R/.42)*ed*np.clip((R-.05)/.06,0,1)*(lane*(.5+rid)*1.9+rid*.55*(.3+A))*np.exp(.35*f)
    r=np.random.default_rng(seed+9);img=np.zeros((G,G,3),'f4');back=np.zeros((G,G,3),'f4');ci,si=np.cos(inc),np.sin(inc);cp,sp=np.cos(pa),np.sin(pa)
    def put(x,y,z,c,wt):
        # line of sight (0,si,ci): screen v = y*ci - z*si ; depth = y*si+z*ci ; star is behind dust plane if z*ci<0
        v=y*ci-z*si;yc=y+z*0-(-z)*np.tan(inc)*-1. # crossing point of the ray with the plane z=0
        yc=v/ci;b=z<0
        tau=map_coordinates(D,[(yc+1.15)/2.3*M,(x+1.15)/2.3*M],order=1,mode='constant')/max(ci,.3);tau=np.where(b,tau,tau*.12)
        u=x*cp-v*sp;vv=x*sp+v*cp;iu=((u/1.15*.5+.5)*G);iv=((.5-vv/1.15*.5)*G);ok=(iu>1)&(iu<G-2)&(iv>1)&(iv<G-2);iu,iv,tau=iu[ok],iv[ok],tau[ok];c=c[ok] if np.ndim(c)==2 else c;wt=wt[ok] if np.ndim(wt) else wt
        a=iu.astype(int);b_=iv.astype(int);fx,fy=iu-a,iv-b_
        for q,k in enumerate((.75,1.,1.4)):
            e=np.exp(-tau*k)*wt*(c[:,q] if np.ndim(c)==2 else c[q])
            for dx,dy,g in((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)): img[:,:,q]+=np.bincount((b_+dy)*G+a+dx,e*g,G*G).reshape(G,G)
    def samp(P,n):
        c=np.cumsum(P.ravel());i=np.searchsorted(c,r.random(n)*c[-1]);return ax[i%M]+(r.random(n)-.5)*2.3/M,ax[i//M]+(r.random(n)-.5)*2.3/M
    q=N//6
    for _ in range(2): x,y=samp(old,q);put(x,y,r.laplace(0,.022,q),np.array([1.,.76,.52]),1.0*G*G/N*1.6)
    for _ in range(2): x,y=samp(yng,q);put(x,y,r.laplace(0,.008,q),np.array([.50,.68,1.]),1.0*G*G/N*1.7)
    n=q;rb=.0+.042*(-np.log(r.random(n)))**1.45;d=r.normal(size=(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True);put(d[:,0]*rb,d[:,1]*rb,d[:,2]*rb*.7,np.array([1.,.76,.47]),1.0*G*G/N*.75)
    # bright clusters and pink clouds
    n=5200;x,y=samp(yng**1.7,n);k=r.pareto(1.5,n)+.3;k=np.minimum(k,14);pk=r.random(n)<.30
    for i in range(26): s=.0016*np.where(pk,2.2,1.);put(x+r.normal(0,1,n)*s,y+r.normal(0,1,n)*s,r.normal(0,.004,n),np.where(pk[:,None],[1.,.26,.42],[.60,.78,1.]),k*.055)
    h=gaussian_filter(img,(14,14,0));img=gaussian_filter(img,(.55,.55,0))*.95+h*.06;l=img.mean(-1,keepdims=True)+1e-6;q=np.arcsinh(l*1.1)/np.arcsinh(40.)*.62;q=q**1.75*1.5;img=img/l;img=np.maximum(img,0)**1.35;img=img/img.mean(-1,keepdims=True).clip(1e-6)*q
    np.save(out,img.astype('f2'));J=1-np.exp(-img*1.2);Image.fromarray((np.clip(J,0,1)**(1/2.2)*255).astype('u1')).resize((768,768),1).save(out+'.jpg')
S=dict(mw=(21,2.9,1.5,1,.95,.25),an=(44,-4.2,1.2,0,1.22,.62),fo=(68,-3.1,1.7,0,.50,0.),g3=(90,3.6,1.3,0,.8,-.5))
if __name__=="__main__": k=sys.argv[1];galaxy(*S[k],"gal/h_"+k)
