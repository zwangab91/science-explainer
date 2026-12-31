"""Exact ray geometry of a dispersing prism (Snell, Schott SF10 Sellmeier). Units cm, table plane z=0, light travels in the x-y plane."""
import numpy as np
def n(l):# l in nm
    x=(l/1000)**2;return np.sqrt(1+1.62153902*x/(x-.0122241457)+.256287842*x/(x-.0595736775)+1.64447552*x/(x-147.468793))
S=5.0;R=S/np.sqrt(3)
def verts(rot): a=np.radians(np.array([90,210,330])+rot);return np.stack([R*np.cos(a),R*np.sin(a)],1)
def refr(d,N,r):# unit d, normal against d
    c=-d@N;k=1-r*r*(1-c*c);return r*d+(r*c-np.sqrt(k))*N if k>0 else None
def trace(l,p0,d0,V):
    p=np.array(p0,float);d=np.array(d0,float)/np.linalg.norm(d0);P=[p];ins=False;last=-1
    for _ in range(2):
        best=None
        for i in range(3):
            if i==last: continue
            a,b=V[i],V[(i+1)%3];e=b-a;M=np.array([d,-e]).T
            t,u=np.linalg.solve(M,a-p)
            if t>1e-6 and 0<u<1 and (best is None or t<best[0]): best=(t,i,e)
        if best is None: return None
        t,last,e=best;p=p+d*t;N=np.array([e[1],-e[0]])/np.linalg.norm(e)
        if N@d>0:N=-N
        d=refr(d,N,1/n(l) if not ins else n(l));ins=True;P.append(p)
        if d is None: return None
    return P,d
def setup(dist=30):
    # find prism rotation giving minimum deviation for green, beam along +x
    best=None
    for rot in np.arange(0,120,.25):
        V=verts(rot)
        r=trace(545,(-30,0.),(1,0),V)
        if r is None or trace(395,(-30,0.),(1,0),V) is None: continue
        dv=np.degrees(np.arctan2(r[1][1],r[1][0]))
        if dv>0 and (best is None or abs(dv)<abs(best[0])): best=(dv,rot)
    dv,rot=best;V=verts(rot);P,d=trace(545,(-30,0.),(1,0),V);c=P[-1]+d*dist   # screen centre
    return V,d,c
def fan(lams,V,d,c):
    out=[]
    for l in lams:
        P,e=trace(l,(-30,0.),(1,0),V);t=((c-P[-1])@d)/(e@d);out.append(P+[P[-1]+e*t])
    return np.array(out)# (L,4,2)
if __name__=='__main__':
    V,d,c=setup();print(n(np.array([486.1,587.6,656.3])),V,d,c);F=fan([390,486,587,656,700],V,d,c);s=np.array([-d[1],d[0]]);print((F[:,3]-c)@s)
