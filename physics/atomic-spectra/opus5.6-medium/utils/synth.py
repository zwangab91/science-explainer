"""LTE spectrum synthesis of the Sun (MARCS model) and Vega (grey model), disk-integrated flux.
Line data: VALD extract + Stehle & Hutcheon H profiles shipped with Korg.jl. Molecules left out."""
import numpy as np,h5py,re,sys
from numba import njit,prange
from scipy.special import wofz,expn
K='/home/user/ajwheeler/korg.jl/';h=6.62607e-27;c=2.99792458e10;kB=1.380649e-16;kev=8.617333e-5;me=9.10938e-28;amu=1.66054e-24;ec=4.80320e-10
SY='H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi'.split()
ab=[];lines=open(K+'test/data/sun.mod').read().split('\n');i0=[i for i,l in enumerate(lines) if 'Logarithmic' in l][0]
for l in lines[i0+1:i0+11]: ab+=[float(x) for x in l.split()]
AB={s:10**(a-12) if a>-50 else 0 for s,a in zip(SY,ab)}
ION={l.split()[1]:[float(x) for x in l.split()[2:5]] for l in open(K+'data/barklem_collet_2016/BarklemCollet2016-ionization_energies.dat') if l[0]!='#'}
pf=h5py.File(K+'data/atomic_partition_funcs/partition_funcs.h5');lt=np.arange(201)*pf['logT_step'][()]
def U(s,st,T):
    k=s+' '+['I','II','III'][st]
    return np.interp(np.log(T),lt,pf[k][:]) if k in pf else np.ones_like(T)
def ion(s,T,ne):
    n=2 if s=='H' else 3;r=[np.ones_like(T)]
    for i in range(n-1): r.append(r[-1]*2*U(s,i+1,T)/U(s,i,T)*(2*np.pi*me*kB*T/h**2)**1.5*np.exp(-ION[s][i]/kev/T)/ne)
    S=sum(r);return [x/S for x in r]
def cont(lam,T,ne,nH1,nHp,nHe,rho):# lam cm (L,), depth (D,) -> alpha (D,L) absorption, scattering
    A=lam*1e4;T=T[:,None];ne=ne[:,None];nH1=nH1[:,None];th=5040/T;nu=c/lam;st=1-np.exp(-h*nu/kB/T);pe=ne*kB*T
    # H- bf (John 1988), per H atom per dyne/cm2 of electron pressure
    Cn=[152.519,49.534,-118.858,92.536,-34.194,4.982];l0=1.6419;x=np.maximum(1/A-1/l0,0);f=sum(Cn[n]*x**(n/2) for n in range(6));s=1e-18*A**3*x**1.5*f
    al=1.439e8
    bf=.750*T**-2.5*np.exp(al/l0/1e4*1e4/1e4/T*1.0)*(1-np.exp(-al/1e4/A/T))*s if 0 else .750*T**-2.5*np.exp(14388/l0/T)*(1-np.exp(-14388/A/T))*s
    P=[[0,0,0,0,0,0],[2483.346,285.827,-2054.291,2827.776,-1341.537,208.952],[-3449.889,-1158.382,8746.523,-11485.632,5303.609,-812.939],[2200.040,2427.719,-13651.105,16755.524,-7510.494,1132.738],[-696.271,-1841.400,8624.970,-10051.530,4400.067,-655.020],[88.283,444.517,-1863.864,2095.288,-901.788,132.985]]
    ff=1e-29*sum((5040/T)**((n+2)/2)*(A**2*p[0]+p[1]+p[2]/A+p[3]/A**2+p[4]/A**3+p[5]/A**4) for n,p in enumerate(P))
    a=(bf+ff)*pe*nH1
    # H bf + ff hydrogenic
    for n in range(2,9):
        w=nu*h/1.602177e-12>13.598/n**2;a=a+w*2.815e29/n**5/nu**3*nH1*n*n*np.exp(-13.598*(1-1/n**2)/kev/T)*st*(1.0 if n>2 else .9)
    a=a+3.692e8*ne*nHp[:,None]*T**-.5/nu**3*st*1.1
    La=A*1e4;ray=(5.799e-13/La**4+1.422e-6/La**6+2.784/La**8)*nH1
    return a,ray+6.652e-25*ne
@njit(parallel=True,fastmath=True)
def addl(al,lam,l0,amp,dop,gam):# lam grid uniform cm ; amp,dop,gam (N,D)
    N,D=amp.shape;L=len(lam);d=lam[1]-lam[0]
    for j in prange(D):
        for i in range(N):
            a=amp[i,j]
            if a<=0: continue
            s=dop[i,j];g=gam[i,j];y=g/s;cen=(l0[i]-lam[0])/d
            # window where opacity > 1e-5 of continuum-like threshold
            w=6*s
            wL=np.sqrt(a*g/np.pi/(1e-3*al[j,min(max(int(cen),0),L-1)]+1e-30));w=min(max(w,wL),30e-8)
            for k in range(max(0,int(cen-w/d)),min(L,int(cen+w/d)+2)):
                x=abs(lam[k]-l0[i])/s
                # Humlicek w4 (real part)
                S=x+y
                t=complex(y,-x)
                if S>=15: v=(t*.5641896/(.5+t*t)).real
                elif S>=5.5: u=t*t;v=(t*(1.410474+u*.5641896)/(.75+u*(3+u))).real
                elif y>=.195*x-.176: v=((16.4955+t*(20.20933+t*(11.96482+t*(3.778987+t*.5642236))))/(16.4955+t*(38.82363+t*(39.27121+t*(21.69274+t*(6.699398+t)))))).real
                else:
                    u=t*t;v=(np.exp(u)-t*(36183.31-u*(3321.9905-u*(1540.787-u*(219.0313-u*(35.76683-u*(1.320522-u*.56419))))))/(32066.6-u*(24322.84-u*(9022.228-u*(2186.181-u*(364.2191-u*(61.57037-u*(1.841439-u)))))))).real
                al[j,k]+=a*v/(s*1.7724539)
def grey(Te,g,tau):
    T=Te*(.75*(tau+.7104-.1331*np.exp(-3.4488*tau)))**.25;Pg=np.full_like(T,1e2)
    A=1+sum(AB.values())
    return T
def atmosphere_sun():
    rows=[]
    j=[i for i,l in enumerate(lines) if l.strip().startswith('k lgTauR')][0]
    for l in lines[j+1:j+57]: rows.append([float(x) for x in l.split()])
    a=np.array(rows);T=a[:,4];return a[:,3],T,a[:,5]/kB/T,(a[:,6]-a[:,5])/kB/T   # depth cm, T, ne, n_nuclei-ish
def state(T,ntot):# ntot: heavy particles; solve ne
    ne=ntot*1e-3
    for _ in range(200):
        nH=ntot/sum(AB.values());q=0
        for s,f in AB.items():
            if f>1e-7: r=ion(s,T,ne);q=q+f*(r[1]+(2*r[2] if len(r)>2 else 0))
        ne=np.sqrt(ne*nH*q)
    return ne
def tot(T,nt):
    ne=nt*.3;SA=sum(AB.values())
    for _ in range(60):
        q=0
        for s in ('H','He','C','Si','Fe','Mg'):
            r=ion(s,T,ne);q=q+AB[s]*(r[1]+(2*r[2] if len(r)>2 else 0))
        Q=q/SA;ne=np.sqrt(ne*nt*Q/(1+Q))
    return ne
def atmosphere_grey(Te,logg):
    tau=np.logspace(-6,2,64);T=Te*(.75*(tau+.7104-.1331*np.exp(-3.4488*tau)))**.25
    lam=np.linspace(2500e-8,20000e-8,400);P=np.zeros_like(T);kap=np.full_like(T,1.);m=sum(AB[s]*AMU[s] for s in AB)/sum(AB.values())*amu
    for it in range(60):
        P=10**logg*np.concatenate([[tau[0]/kap[0]],tau[0]/kap[0]+np.cumsum(np.diff(tau)*.5*(1/kap[1:]+1/kap[:-1]))])
        nt=P/kB/T;ne=tot(T,nt);nh=nt-ne
        nH=nh/sum(AB.values());r=ion('H',T,ne);rho=nh*m
        a,s=cont(lam,T,ne,nH*r[0],nH*r[1],None,rho);k=(a+s)/rho[:,None]
        x=h*c/lam/kB/T[:,None];w=x**4*np.exp(x)/np.expm1(x)**2/lam**2*lam**0;kn=np.trapezoid(w,lam)/np.trapezoid(w/k,lam)
        if it>5 and abs(kn/kap-1).max()<1e-3: break
        kap=np.sqrt(kap*kn)
    z=np.concatenate([[0],np.cumsum(np.diff(tau)*.5*(1/(kap*rho)[1:]+1/(kap*rho)[:-1]))]);print('grey iters',it)
    return z,T,ne,nh
AMU=dict(zip(SY,[1.008,4.0026,6.94,9.012,10.81,12.011,14.007,15.999,18.998,20.18,22.99,24.305,26.98,28.085,30.97,32.06,35.45,39.95,39.1,40.078,44.956,47.867,50.94,51.996,54.938,55.845,58.93,58.69,63.546,65.38]+[70+1.72*i for i in range(200)]))
ST=h5py.File(K+'data/Stehle-Hutchson-hydrogen-profiles.h5')
def vac2air(l):# Angstrom, Ciddor/Morton
    s2=(1e4/l)**2;return l/(1+8.34254e-5+2.406147e-2/(130-s2)+1.5998e-4/(38.9-s2))
def linelist(lo,hi):
    R=[]
    for l in open(K+'data/linelists/vald_extract_stellar_solar_threshold001.vald'):
        if l[0]!="'": continue
        p=l.split(',');sp=p[0].strip("'").split()
        if sp[0] not in SY[:83] or sp[0]=='H': continue
        try: w=float(p[1])
        except ValueError: continue
        if lo<w<hi: R.append((sp[0],int(sp[1])-1,w,float(p[2]),float(p[4]),float(p[5]),float(p[6]),float(p[7])))
    return R
def synth(atm,scale=1.,lo=3700,hi=7600,step=.02,vmic=1e5,only=None,parts=False):
    z,T,ne,nn=atm;nH=nn/(sum(AB.values()));D=len(T);lam=np.arange(lo,hi,step)*1e-8
    rH=ion('H',T,ne);nH1=nH*rH[0]
    # continuum on coarse grid
    lc=np.linspace(lo,hi,200)*1e-8;a,s=cont(lc,T,ne,nH1,nH*rH[1],None,None)
    al=np.stack([np.interp(lam,lc,(a+s)[j]) for j in range(D)]);ac=al.copy()
    LL=linelist(lo-20,hi+20);N=len(LL);amp=np.zeros((N,D));dop=np.zeros((N,D));gam=np.zeros((N,D));l0=np.array([q[2] for q in LL])*1e-8;cache={}
    for i,(s,st,w,E,gf,gr,gs,gw) in enumerate(LL):
        if only and s not in only: continue
        if s not in cache: cache[s]=(ion(s,T,ne),[U(s,k,T) for k in range(3)])
        fr,u=cache[s];ab_=AB[s]*(scale if s!='He' else 1)
        if st>1: continue
        amp[i]=np.pi*ec**2/me/c*10**gf*nH*ab_*fr[st]/u[st]*np.exp(-E/kev/T)*(1-np.exp(-h*c/l0[i]/kB/T))*l0[i]**2/c
        dop[i]=l0[i]/c*np.sqrt(2*kB*T/AMU[s]/amu+vmic**2)
        g=np.zeros(D)+(10**gr if gr else 2.2e7/(w/1e4)**2*1.)
        g+=ne*10**(gs if gs else -5.8)*(T/1e4)**(1/6)
        if gw>=20:
            sg=int(gw)*2.8003e-17;aa=gw-int(gw);from math import gamma as G
            mu=1/(1/1.008+1/AMU[s])*amu;vb=np.sqrt(8*kB*T/np.pi/mu);g+=2*(4/np.pi)**(aa/2)*G(2-aa/2)*1e6*sg*(vb/1e6)**(1-aa)*nH1
        else: g+=nH1*10**(gw if gw else -7.6)*(T/1e4)**.3
        gam[i]=g*l0[i]**2/(4*np.pi*c)
    addl(al,lam,l0,amp,dop,gam)
    # hydrogen
    if not only or 'H' in only:
      from scipy.interpolate import RegularGridInterpolator as RG
      UH=U('H',0,T);nu=c/lam;F0=1.25e-9*ne**(2/3)
      for up in range(3,25):
        q=ST[f'2_{up}'];P=np.log(np.maximum(q['profile'][:],1e-300));x=np.log(np.maximum(q['delta_nu_over_F0'][:],1e-12));x[0]=x[1]-8
        te=q['temps'][:];nn_=np.log(q['electron_number_densities'][:]);I=RG((x,nn_,te),P)
        l00=float(np.median(q['lambda0'][:]))*1e-8;El=13.598*.75;Eu=13.598*(1-1/up**2)
        for j in range(D):
            if ne[j]>np.exp(nn_[-1]): continue
            if up>8 and ne[j]>10**(23.26-7.5*np.log10(up)): continue   # Inglis-Teller: level dissolved
            m=np.abs(lam-l00)<250e-8
            dx=np.log(np.maximum(np.abs(nu[m]-c/l00)/F0[j],1e-12))
            pr=np.exp(I(np.stack([np.clip(dx,x[0],x[-1]),np.full(m.sum(),np.clip(np.log(ne[j]),nn_[0],nn_[-1])),np.full(m.sum(),np.clip(T[j],te[0],te[-1]))],-1)))/F0[j]
            pr=pr*F0[j]
            al[j,m]+=np.pi*ec**2/me/c*10**q.attrs['log_gf']*nH1[j]/UH[j]*(np.exp(-El/kev/T[j])-np.exp(-Eu/kev/T[j]))*pr
            if up<=5:
                sg,aa={3:(1180.,.677),4:(2320.,.455),5:(4208.,.380)}[up];from math import gamma as G
                sg*=2.8003e-17;mu=.504*amu;vb=np.sqrt(8*kB*T[j]/np.pi/mu);g=2*(4/np.pi)**(aa/2)*G(2-aa/2)*1e6*sg*(vb/1e6)**(1-aa)*nH1[j]
                gg=g*l00**2/(4*np.pi*c);s=l00/c*np.sqrt(2*kB*T[j]/amu/1.008);v=wofz((lam[m]-l00+1j*gg)/s).real/(s*np.pi**.5)
                al[j,m]+=np.pi*ec**2/me/c*10**q.attrs['log_gf']*nH1[j]/UH[j]*(np.exp(-El/kev/T[j])-np.exp(-Eu/kev/T[j]))*v*l00**2/c
    def flux(A):
        out=np.empty(len(lam))
        for k in range(0,len(lam),20000):
            a_=A[:,k:k+20000];la=np.log(a_);dz=np.diff(z)[:,None];seg=dz*np.where(abs(la[1:]-la[:-1])>1e-4,(a_[1:]-a_[:-1])/np.where(la[1:]==la[:-1],1,la[1:]-la[:-1]),a_[1:])
            t=np.concatenate([a_[:1]*1e6*0+1e-7,np.cumsum(seg,0)+1e-7]);x=h*c/lam[k:k+20000]/kB/T[:,None];B=2*h*c*c/lam[k:k+20000]**5/np.expm1(x)
            E3=expn(3,np.minimum(t,300))
            # F=2pi*(B E2 dtau)= 2pi*sum of linear-source segments
            dt=np.diff(t,axis=0);E4=expn(4,np.minimum(t,300));sl=np.diff(B,axis=0)/np.maximum(dt,1e-30)
            out[k:k+20000]=2*np.pi*(B[0]*(.5-E3[0])+np.sum(B[:-1]*E3[:-1]-B[1:]*E3[1:]+sl*(E4[:-1]-E4[1:]),0)+B[-1]*E3[-1])
        return out
    return lam*1e8,flux(al),flux(ac)
NORM=False
def broaden(w,f,v):# gaussian FWHM-ish velocity km/s (e-folding)
    from scipy.ndimage import gaussian_filter1d
    lw=np.log(w);g=np.linspace(lw[0],lw[-1],len(w));y=np.interp(g,lw,f);y=gaussian_filter1d(y,v/2.998e5/1.4142/(g[1]-g[0]));return np.interp(lw,g,y)
def rot(w,f,v):
    g=np.linspace(np.log(w[0]),np.log(w[-1]),len(w));y=np.interp(g,np.log(w),f);n=int(v/2.998e5/(g[1]-g[0]));x=np.arange(-n,n+1)/n;e=.6
    k=2*(1-e)*np.sqrt(1-x*x)+np.pi*e/2*(1-x*x);k/=k.sum();return np.interp(np.log(w),g,np.convolve(np.pad(y,n,mode='edge'),k,'valid'))
if __name__=='__main__':
    a=atmosphere_sun();w,F,C=synth(a);r=broaden(w,F/C,3.6);wa=vac2air(w)
    np.savez('cache/sun.npz',w=wa,r=r.astype('f4'),C=C)
    print('sun continuum 500nm flux',C[np.argmin(abs(wa-5000))],'(obs disk-mean continuum ~ pi*3.0e14? )')
    def ew(l,d): m=abs(wa-l)<d;return np.trapezoid(1-r[m],wa[m])*1000
    for n,l,d,o in [('Na D2',5889.95,1.0,752),('Na D1',5895.92,.8,564),('Ha',6562.8,20,4020),('Hb',4861.3,12,3680),('Mg b1',5183.6,2,1584),('Fe 5250.2',5250.21,.1,65),('Fe 6302.5',6302.5,.2,83),('Fe 5434.5',5434.53,.3,184),('Ca 6162',6162.18,.8,222),('CaII K',3933.66,12,20253)]: print(n,round(ew(l,d)),'obs',o,'min',r[abs(wa-l)<.3].min().round(3))
    print('lines deeper 1%:',((r[1:-1]<r[:-2])&(r[1:-1]<r[2:])&(r[1:-1]<.99)).sum())
