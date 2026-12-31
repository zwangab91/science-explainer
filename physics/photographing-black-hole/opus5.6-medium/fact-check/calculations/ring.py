import sys, numpy as np
P=sys.argv[1].rstrip('/')+'/'
n=48;fov=110.;px=fov/n;c=(np.arange(n)-(n-1)/2)*px
def samp(I,x,y):
    fx=x/px+(n-1)/2;fy=y/px+(n-1)/2;i=np.clip(np.floor(fx).astype(int),0,n-2);j=np.clip(np.floor(fy).astype(int),0,n-2);a=fx-i;b=fy-j
    return (I[j,i]*(1-a)*(1-b)+I[j,i+1]*a*(1-b)+I[j+1,i]*(1-a)*b+I[j+1,i+1]*a*b)
th=np.linspace(0,2*np.pi,90,endpoint=False);r=np.arange(4,40,.5)
def ring(I):
    best=None
    for x0 in np.arange(-16,16.1,1.5):
        for y0 in np.arange(-16,16.1,1.5):
            p=samp(I,x0+r[:,None]*np.cos(th),y0+r[:,None]*np.sin(th));rm=r[p.argmax(0)];s=rm.std()/rm.mean()
            if rm.mean()>12 and rm.min()>7 and (best is None or s<best[0]): best=(s,2*rm.mean(),2*rm.std(),samp(I,np.array(x0),np.array(y0))/p.max(0).mean(),p.max(0).max()/p.max(0).min())
    return best
for f in sys.argv[2:] or ("101_blob","sdisc_blob","sdisc_disc","sdisc_two2","095_disc","096_disc"):
    I=np.load(P+'r_'+f+'.npz')['I'];b=ring(I);print(f,"no ring") if b is None else print(f,'diam %.1f +- %.1f  centre/ring %.2f  bright/faint %.1f  scatter %.2f'%(b[1],b[2],b[3],b[4],b[0]))
