from sims import *
import sys
def st(F,t0,t1=None,x=2.):
    t1=t1 or F.n*F.dt-.3;ts=np.arange(t0,t1,.1);yy,xx=np.mgrid[-.3:.31:.1,x-.2:x+.21:.1];P=np.stack([xx.ravel(),yy.ravel()],1);v=np.array([F.samp(F.vel(t),P)[:,1].mean() for t in ts])
    # fit one sine
    b=(1e9,0)
    for f in np.arange(.1,.3,.001):
        A=np.stack([np.sin(2*np.pi*f*ts),np.cos(2*np.pi*f*ts),np.ones(len(ts))],1);c,r,*_=np.linalg.lstsq(A,v,rcond=None);e=((v-A@c)**2).sum();b=min(b,(e,f,np.hypot(*c[:2])))
    return round(b[1],3),round(float(b[2]),3),round(1-b[0]/((v-v.mean())**2).sum(),3)
if __name__=='__main__':
    print('ns',st(Field('sim/ns.bin',.08),45),'fhp',st(Field('sim/fhp.bin',.22,.3451),20),'st',st(Field('sim/st.bin',.08),45))
