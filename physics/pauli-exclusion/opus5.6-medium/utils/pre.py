import numpy as np
from concurrent.futures import ProcessPoolExecutor as P
from atoms import *
B=np.exp(np.linspace(np.log(2e-4),np.log(40),700))
def tab(r,h,d):
    e=d/d.max();w=np.sum(e*r)*h;I=np.zeros(len(B))
    for i,b in enumerate(B):
        u=np.linspace(0,np.sqrt(max(45**2-b*b,1)),1) # placeholder
        L=np.concatenate([[0],np.exp(np.linspace(np.log(b*.02+1e-6),np.log(45),500))]);f=np.interp(np.sqrt(b*b+L*L),r,e);I[i]=np.trapezoid(f,L)*2/w
    c=np.cumsum(d*r)*h;c/=c[-1];q=np.interp(np.linspace(0.0005,.9995,256),c,r)
    return I,q
def on(Z):
    a=atom(Z);r,h=a['r'],a['h'];I=np.zeros((6,len(B)));q=np.zeros((6,256));cnt=np.zeros(6);cfg=config(Z)
    for n in range(1,7):
        d=sum((v for (m,l),v in a['orb'].items() if m==n),np.zeros(N))
        if d.max()>0: I[n-1],q[n-1]=tab(r,h,d);cnt[n-1]=sum(f for (m,l),f in cfg.items() if m==n)
    nmax=int(np.max(np.nonzero(cnt)))+1
    top=max((mean(r,h,v) for (m,l),v in a['orb'].items()))
    return I,q,cnt,top
def off(Z):
    b=boson(Z);return (*tab(b['r'],b['h'],b['D']),mean(b['r'],b['h'],b['D']))
if __name__=='__main__':
    zs=list(range(1,87))
    with P(4) as p: A=list(p.map(on,zs,chunksize=4));O=list(p.map(off,zs,chunksize=4))
    np.savez('atoms.npz',B=B,I=[a[0] for a in A],q=[a[1] for a in A],cnt=[a[2] for a in A],top=[a[3] for a in A],offI=[o[0] for o in O],offq=[o[1] for o in O],offr=[o[2] for o in O])
    print([(z,round(A[z-1][3],2),round(O[z-1][2],3)) for z in(1,2,3,10,11,18,19,26,55,79,86)])
    # checks
    a=atom(79,1e4);print('Au nonrel LDA',a['E'],'NIST -17860.790943 (recalled)')
    g=(atom(79)['E']-boson(79)['E'])*27.2114*1.602177e-19;n=5/196.967*6.02214e23;print('5 g ring: J',g*n,'tons TNT',g*n/4.184e9)
    ne=19.32e6/196.967*6.02214e23;hb=1.0545718e-34;me=9.10938e-31;EF=hb**2/2/me*(3*np.pi**2*ne)**(2/3);print('Au EF eV',EF/1.602e-19,'P atm',.4*ne*EF/101325)
    M=.54;print('WD R/RE',.01125*np.sqrt(1-(M/1.454)**(4/3))/M**(1/3)*695700/6371)
