import os;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
"""First-principles photometry of the forward sky. SI units; independent of fx.cpp."""
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
import healpy as hp
h,c,k=6.62607015e-34,2.99792458e8,1.380649e-23
lam=np.arange(380,781,5)*1e-9
gg=lambda x,m,a,b:np.exp(-.5*((x-m)/np.where(x<m,a,b))**2);l=lam*1e9
Vl=.821*gg(l,568.8,46.9,40.5)+.286*gg(l,530.9,16.3,31.1)   # CIE y-bar fit (Wyman 2013)
nu=c/lam
def Bnu(n,T):return 2*h*n**3/c**2/np.expm1(np.minimum(h*n/k/T,600))
def cdm2(Inu):return 683*np.sum(Inu*c/lam**2*Vl*5e-9,axis=-1)   # luminance from I_nu'(lam)
def dop(cosw,b1,g):return g*(1+(1-b1)*cosw)                    # D from source-frame angle
# source-frame spectra
def I_dust(n,ebv,T=19.7,b=1.62):return (ebv/1.49e4)*(n/353e9)**b*Bnu(n,T)
def I_cib(n):return 1.3e-5*(n/(c/1e-4))**.64*Bnu(n,18.5)
def I_cmb(n):return Bnu(n,2.72548)
if __name__=='__main__':
    ns=64;v=np.array(hp.pix2vec(ns,np.arange(hp.nside2npix(ns)))).T;G=np.array([[-.0548755604,-.8734370902,-.4838350155],[.4941094279,-.4448296300,.7469822445],[-.8676661490,-.1980763734,.4559837762]])
    lon,lat=np.arctan2(v[:,1],v[:,0]),np.arcsin(v[:,2]);ebv=np.zeros(len(v))
    for nm,s in(('ngp',1),('sgp',-1)):
        d=fits.getdata(ROOT+f'/dl/sfd/{nm}.fits');m=(lat*s)>=0;r=2048*np.sqrt(1-s*np.sin(lat[m]));x=r*np.cos(lon[m])+2047.5;y=-s*r*np.sin(lon[m])+2047.5
        ebv[m]=d[np.clip(np.rint(y),0,4095).astype(int),np.clip(np.rint(x),0,4095).astype(int)]
    print('E(B-V) mean %.3f median %.3f max %.1f'%(ebv.mean(),np.median(ebv),ebv.max()))
    ra,de=5.6*np.pi/12,np.radians(-1.);M=G@np.array([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)]);cw=v@M;dO=4*np.pi/len(v)
    st=np.load(ROOT+'/out/stars.npy').astype(float);fw=np.array([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)]);cs=st[:,:3]@fw;Ts,fs=st[:,3],st[:,4]
    y0=np.array([cdm2(Bnu(nu,T)) for T in Ts[:0]]) if 0 else None
    TT=np.logspace(2.5,8.5,3000);LL=np.array([cdm2(Bnu(nu,T)) for T in TT]);lb=lambda T:np.exp(np.interp(np.log(T),np.log(TT),np.log(LL+1e-300)))
    mag0=2.54e-6 # lux for V=0
    # galactic diffuse starlight: mean 100 S10(V) minus catalogued stars
    print('catalogue stars total V mag',-2.5*np.log10(fs.sum()))
    tot=4.1e6*1e-4;rest=max(tot-fs.sum(),0);print('integrated starlight V mag',-2.5*np.log10(tot))
    print('gamma      %c    | mag stars  n<6.5 | dust  CIB  CMB (V mag) | centre cd/m2: dust CIB CMB | dust lum in-plane max | half-light radius dust deg')
    for g in(1,2,2.3,3,4,4.1,5,5.03,7.1,10,22.4,50,70,100,150,185,224,300,500,700,1000,2000):
        b1=1/(g*g*(1+np.sqrt(1-1/g**2)));D=dop(cs,b1,g);Fs=fs*lb(Ts*D)/lb(Ts)/D**2;ms=-2.5*np.log10(Fs.sum()+rest*np.mean(lb(5500*dop(cw,b1,g))/lb(5500.)/dop(cw,b1,g)**2))
        Dp=dop(cw,b1,g)[:,None];sr=dO/Dp[:,0]**2
        # sub-pixel accuracy is fine: D varies slowly in source angle
        Ld=cdm2(Dp**3*I_dust(nu/Dp,ebv[:,None]));Lc=cdm2(Dp**3*I_cib(nu/Dp));Lm=cdm2(Bnu(nu,2.72548*Dp))
        m=lambda L:-2.5*np.log10((L*sr).sum()/mag0+1e-99)
        cen=lambda f:float(cdm2((2*g)**3*f(nu/(2*g)))) if g>1 else 0
        th=np.degrees(np.arccos(np.clip((cw+(1-b1))/(1+(1-b1)*cw),-1,1)));o=np.argsort(th);w=np.cumsum((Ld*sr)[o]);hr=th[o][np.searchsorted(w,w[-1]/2)]
        print('%6.1f %11.6f | %6.2f %6d | %6.1f %6.1f %6.1f | %.2g %.2g %.2g | %.2g | %.3f'%(g,100*(1-b1),ms,(Fs>10**(-.4*6.5)).sum(),m(Ld),m(Lc),m(Lm),cen(lambda n:I_dust(n,np.median(ebv))),cen(I_cib),cen(I_cmb),Ld.max(),hr))
