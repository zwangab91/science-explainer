import numpy as np,json
from scipy.optimize import brentq
def tdse(x,V,psi,dt,nt,sv,absorb=None,sine=False):
    from scipy.fft import dst,idst
    dx=x[1]-x[0];out=[]
    if sine: k=np.pi*np.arange(1,len(x)+1)/((len(x)+1)*dx);f=lambda p:dst(p.real,1)+1j*dst(p.imag,1);g=lambda p:idst(p.real,1)+1j*idst(p.imag,1)
    else: k=2*np.pi*np.fft.fftfreq(len(x),dx);f=np.fft.fft;g=np.fft.ifft
    a=np.exp(-.5j*dt*V)*(1 if absorb is None else np.exp(-.5*dt*absorb));b=np.exp(-.5j*dt*k*k)
    for i in range(nt+1):
        if i%sv==0:out.append(psi.copy())
        psi=a*g(b*f(a*psi))
    return np.array(out)
# --- wall
V0=3.;k0=2.;s=5.;x0=-28.
def T(k,L):
    E=k*k/2;kap=np.sqrt(np.maximum(2*(V0-E),1e-12)+0j);return (1/(1+V0**2*np.sinh(kap*L)**2/(4*E*(V0-E)))).real
kk=np.linspace(1.4,2.44,4001);w=np.exp(-2*s*s*(kk-k0)**2);w/=w.sum()
Tm=lambda L:(w*T(kk,L)).sum()
Ls=[brentq(lambda L:Tm(L)-p,.2,6) for p in(.1,.01,.001)];print('thickness for 1/10,1/100,1/1000',Ls,'mono T',[T(k0,L) for L in Ls])
print('packet weight above barrier',__import__('math').erfc((np.sqrt(2*V0)-k0)*s*np.sqrt(2))/2)
def run(N,dt,every,L=Ls[0]):
    x=(np.arange(N)-N/2)*160/N;dx=x[1]-x[0]
    V=V0*np.clip((np.minimum(x+dx/2,L)-np.maximum(x-dx/2,0))/dx,0,1)
    p=(2*np.pi*s*s)**-.25*np.exp(-(x-x0)**2/4/s**2+1j*k0*x);o=tdse(x,V,p,dt,int(round(32/dt)),int(round(every/dt)))
    return x,o
for N,dt in((2048,.01),(4096,.004)):
    x,o=run(N,dt,.04);d=x[1]-x[0];P=(abs(o)**2*d);Pd=P[int(23/.04)]/P[0].sum();print(N,'norm',P[0].sum(),P[-1].sum(),'transmitted end',P[-1][x>Ls[0]].sum(),'at t=23',Pd[x>Ls[0]].sum())
# same energy: mean k of the transmitted part
p=np.where(x>Ls[0]+1,o[-1],0);f=abs(np.fft.fft(p))**2;k=2*np.pi*np.fft.fftfreq(len(x),d);print('mean k transmitted',(k*f).sum()/f.sum(),'incident 2')
m=(x>=-45)&(x<45);xs=x[m][::2];w=o[:,m][:,::2];np.stack([w.real,w.imag],-1).astype('<f4').tofile('../web/wall.bin')
meta=dict(wall=dict(n=len(xs),frames=len(w),dt=.04,x0=xs[0],dx=xs[1]-xs[0],L=Ls,V0=V0,E=k0*k0/2,s=s))
# stationary |psi|^2 for three walls (exact, k0)
st=[]
xx=np.linspace(-14,16,1200)
for L in Ls:
    E=2.;kap=np.sqrt(2*(V0-E));A=np.array([[-1,1,1,0],[1j*k0,kap,-kap,0],[0,np.exp(kap*L),np.exp(-kap*L),-np.exp(1j*k0*L)],[0,kap*np.exp(kap*L),-kap*np.exp(-kap*L),-1j*k0*np.exp(1j*k0*L)]],complex)
    r,a,b,t=np.linalg.solve(A,np.array([1,1j*k0,0,0]));ps=np.where(xx<0,np.exp(1j*k0*xx)+r*np.exp(-1j*k0*xx),np.where(xx<L,a*np.exp(kap*xx)+b*np.exp(-kap*xx),t*np.exp(1j*k0*xx)));print('T',abs(t)**2,'R+T',abs(r)**2+abs(t)**2)
    st.append(np.stack([ps.real,ps.imag],-1))
np.array(st).astype('<f4').tofile('../web/stat.bin');meta['stat']=dict(n=1200,x0=-14,x1=16)
# 100 detections drawn from |psi|^2 at end
SEED=next(i for i in range(999) if (np.random.default_rng(i).choice(x,100,p=Pd/Pd.sum())>Ls[0]).sum()==10)
rg=np.random.default_rng(SEED);q=Pd/Pd.sum();dots=[float(v) for v in rg.choice(x,100,p=q)];print('sample beyond wall',sum(v>Ls[0] for v in dots));meta['dots']=dots
# --- volcano: V=C/r outside R, flat floor inside
N=3000;dr=.03;r=dr*np.arange(1,N+1);R=2.6;C=9.0
sm=1/(1+np.exp((R-r)/.12));Vv=sm*C/np.maximum(r,R*.8)+(1-sm)*0
ab=np.where(r>70,.02*(r-70)**1.5,0)
meta['volc']=dict(R=R,C=C,sm=.12)
from scipy.linalg import eigh_tridiagonal
m0=r<9;e,v=eigh_tridiagonal(1/dr**2+np.where(r[m0]<4.2,Vv[m0],C/4.2+3),-.5/dr**2*np.ones(m0.sum()-1),select='i',select_range=(0,2));print('quasi-bound',e,'top',Vv.max())
u=np.zeros(N,complex);u[m0]=v[:,1]*np.sign(v[5,1]);u/=np.sqrt((abs(u)**2).sum()*dr)
o=tdse(r,Vv,u,.005,8000,8,ab,True);ins=(abs(o)**2*dr)[:,r<4.2].sum(1);print('alpha survive',ins[0],ins[len(ins)//2],ins[-1])
z=o[:,:1200:2];np.stack([z.real,z.imag],-1).astype('<f4').tofile('../web/alpha.bin');meta['alpha']=dict(n=z.shape[1],frames=len(z),dt=.04,x0=r[0],dx=2*dr,E=float(e[1]))
kp=1.75;u=np.exp(-(r-34)**2/4/25-1j*kp*r)*(2*np.pi*25)**-.25+0j;o=tdse(r,Vv,u,.005,6400,8,ab,True)
ins=(abs(o)**2*dr)[:,r<R].sum(1);print('proton E',kp*kp/2,'max inside',ins.max(),ins.argmax()*.04)
z=o[:,:1200:2];np.stack([z.real,z.imag],-1).astype('<f4').tofile('../web/proton.bin');meta['proton']=dict(n=z.shape[1],frames=len(z),dt=.04,x0=r[0],dx=2*dr,E=kp*kp/2)
json.dump(meta,open('../web/sim.json','w'))
