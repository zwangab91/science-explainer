import numpy as np,synth as S
from PIL import Image
AIR=S.vac2air
def main():
    a=S.atmosphere_grey(9550,3.95);print('T0,T(1)',a[1][0],np.interp(0,np.log10(np.logspace(-6,2,64)),a[1]))
    w,F,C=S.synth(a,scale=.32,vmic=2e5);r=S.rot(w,F/C,22);wa=AIR(w)
    np.savez('cache/vega.npz',w=wa,r=r.astype('f4'),C=C)
    for n,l,o in (('Ha',6562.8,13),('Hb',4861.3,16),('Hg',4340.5,17)):
        m=abs(wa-l)<45;print(n,'EW A',np.trapezoid(1-r[m],wa[m]).round(1),'typical A0V ~',o,'min',r[m].min().round(2))
    m=abs(wa-5893)<4;print('Na D in Vega min',r[m].min())
    # iron emission, LTE 5000 K, from VALD gf values
    L=[q for q in S.linelist(3800,7500) if q[0]=='Fe' and q[1]==0];l=np.array([q[2] for q in L]);E=np.array([q[3] for q in L]);gf=10**np.array([q[4] for q in L])
    I=gf/l**3*np.exp(-(E+12398.4/l)/S.kev/5000);I/=I.max();k=np.argsort(-I)[:400];np.savez('cache/iron.npz',w=AIR(l[k]),I=I[k]);print('iron',AIR(l[k][:14]).round(1),(I>.01).sum())
def cmf(l):# Wyman et al 2013, l in nm
    g=lambda x,a,m,s1,s2:a*np.exp(-.5*((x-m)/np.where(x<m,s1,s2))**2)
    return np.stack([g(l,1.056,599.8,37.9,31.)+g(l,.362,442.,16.,26.7)+g(l,-.065,501.1,20.4,26.2),g(l,.821,568.8,46.9,40.5)+g(l,.286,530.9,16.3,31.1),g(l,1.217,437.,11.8,36.)+g(l,.681,459.,26.,13.8)],-1)
M=np.array([[3.2406,-1.5372,-.4986],[-.9689,1.8758,.0415],[.0557,-.2040,1.0570]])
def rgb(l):# linear rgb of a monochromatic line, gamut-mapped by desaturating towards grey
    x=cmf(np.asarray(l,float))@M.T;mn=np.minimum(x.min(-1,keepdims=True),0);return x-mn*.72+0*x if 0 else np.maximum(x-mn*.35,0)
_L=np.linspace(380,760,3801)
def _lut():
    from scipy.ndimage import gaussian_filter1d as G
    c_=np.clip(_L,425,645);x=cmf(c_)@M.T;lift=.80-.72*np.clip((_L-585)/45,0,1);x=x-np.minimum(x.min(-1,keepdims=True),0)*lift[:,None];x=x*(cmf(_L).sum(-1)/cmf(c_).sum(-1))[:,None];x=np.maximum(x,0);x/=x.max();x=x**.72;x=G(x,45,axis=0)
    return x/x.max()
_T=_lut()
def show(l):
    """display colour (linear sRGB) for a wavelength in nm; brightness compressed so both ends stay visible"""
    l=np.asarray(l,float);return np.stack([np.interp(l,_L,_T[:,i],0,0) for i in range(3)],-1)
if __name__=='__main__':
    main()
    out=[]
    lam=np.linspace(390,700,1920)
    def absorb(f):
        d=np.load(f);r=d['r'];w=d['w']/10;e=np.linspace(390,700,1921);c=np.concatenate([[0],np.cumsum(r)]);i=np.searchsorted(w,e);v=np.array([r[i[k]:i[k+1]].mean() for k in range(1920)]);return v
    for f in ('cache/sun.npz','cache/vega.npz'):
        c=show(lam)*absorb(f)[:,None];out.append(np.repeat(c[None],150,0))
    fe=np.load('cache/iron.npz')
    im=np.zeros((1920,3))
    for w,I in zip(fe['w']/10,fe['I']): im+=np.exp(-.5*((lam-w)/.18)**2)[:,None]*show(w)*I**.4
    out.append(np.repeat(im[None],150,0));o=np.concatenate(out)
    Image.fromarray((np.clip(o*1.1,0,1)**(1/2.2)*255).astype('u1')).save('strips.png')
