import ctypes as ct,numpy as np
_l=ct.CDLL('./libdp.so');_p=np.ctypeslib.ndpointer('f8',flags='C');_l.run.argtypes=[_p]+[ct.c_double]*3+[ct.c_int,ct.c_double,ct.c_int,_p];_l.energy.argtypes=[_p,_p];_l.energy.restype=ct.c_double;_l.run.restype=None
G=9.81;L1=L2=.30          # metres, pivot to pivot, pivot to weight centre
MB=.25;MR=.06             # end weights and rods, kg (elbow weight and tip weight equal)
def params(c1=0.,c2=0.):
    I1=MR*L1**2/3+(MB+MR+MB)*L1**2;I2=MR*L2**2/3+MB*L2**2;C=(MR/2+MB)*L1*L2;return np.array([I1,I2,C,(MR/2+MB+MR+MB)*G*L1,(MR/2+MB)*G*L2,c1,c2])
PM=params()
def run(a,b,da=0.,T=60.,fps=240,sub=40,pm=PM):
    n=int(T*fps);o=np.zeros((n,4));_l.run(pm,a,b,da,n,1/fps,sub,o);return o
def tip(s): return np.stack([L1*np.sin(s[...,0])+L2*np.sin(s[...,1]),-L1*np.cos(s[...,0])-L2*np.cos(s[...,1])],-1)
def en(s): return _l.energy(PM,np.ascontiguousarray(s,'f8'))
if __name__=='__main__':
    # scan starts; divergence time (tip gap >10cm) for hair 0.07 mm, and 1000x smaller steps
    for a,b in [(1.6,1.6),(1.9,1.9),(2.1,2.1),(2.4,2.4),(2.0,2.6),(2.6,2.0),(2.2,3.0),(2.9,2.9),(1.5,2.5),(2.3,1.2)]:
        s0=run(a,b,T=60);E=[en(s0[i]) for i in(0,7000,14000)];r=[]
        for gap in(1e-1,1e-2,7e-5,7e-6,7e-7,7e-8,7e-9,7e-10,7e-11):
            s=run(a,b,gap/L1,T=60);g=np.linalg.norm(tip(s)-tip(s0),axis=1);k=np.argmax(g>.1);r.append(round(k/240,1) if g.max()>.1 else None)
        print(a,b,'E drift %.1e'%(np.ptp(E)/abs(PM[3])),r)
