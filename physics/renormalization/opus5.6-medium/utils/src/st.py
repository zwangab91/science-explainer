import numpy as np,sys
def load(p):
    h=np.fromfile(p,'i4',4);d=np.memmap(p,'f4','r',16);n=len(d)//(h[0]*h[1]*3);return h,d[:n*h[0]*h[1]*3].reshape(n,h[1],h[0],3)
if __name__=='__main__':
  for p,D,U in(('ns',72,.08),('srd',70,.22),('fhp',202,.22*.3451)):
    try:h,d=load(f'sim/{p}.bin')
    except Exception as e:print(p,e);continue
    nx,ny=h[0],h[1];s=nx/14.;yc=ny//2;x=int((3.5+2)*s);k=max(1,int(.15*s));v=np.array([q[yc-k:yc+k,x-k:x+k,2].mean() for q in d]);D=h[2];u=h[3]*U/D
    if p=='fhp':pass
    n=len(v);w=v[n//2:]-v[n//2:].mean();z=np.where((w[:-1]<0)&(w[1:]>=0))[0];z=z-w[z]/(w[z+1]-w[z])
    # merge crossings closer than half period
    zz=[]
    for a in z:
        if not zz or a-zz[-1]>2.5/u:zz.append(a)
    print(p,d.shape,'t*=%.1f'%(n*u),'rms v',w.std(),'St',1/(np.diff(zz).mean()*u) if len(zz)>2 else None,len(zz))
