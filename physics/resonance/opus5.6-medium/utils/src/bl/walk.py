# side-to-side balance model of walking (inverted pendulum, Hof foot placement; as in Macdonald 2009, Belykh 2021)
# returns mean force coefficient sigma: force on the bridge in phase with its velocity, N s/m per person (positive = feeds the sway)
import numpy as np
m=76.9;L=1.17;g=9.81;w0=np.sqrt(g/L);b=.0157
def run(fb,X,fp,rel,T=600,dt=.002,ph=0):
    Om=2*np.pi*fb;y=0.;v=0.;side=1;p=.05;tn=.5/fp;F=0;V=0
    P=p  # foot fixed to the deck: absolute foot = p + deck
    n=int(T/dt)
    for i in range(n):
        t=i*dt;x=X*np.sin(Om*t+ph);xd=X*Om*np.cos(Om*t+ph)
        if t>=tn:
            side*=-1;P=(y-x)+(v-(xd if rel else 0))/w0+side*b;tn+=.5/fp
        a=w0**2*(y-x-P);f=-m*a      # force on deck
        v+=a*dt;y+=v*dt
        F+=f*xd*dt;V+=xd*xd*dt
    return F/V
def cycle(X,fb=.5,fp=1.,n=96,T0=40,dt=1/960):
    """force on the deck over one 2 s loop (steps locked to the clock), film-loop arrows"""
    Om=2*np.pi*fb;y=0.;v=0.;side=1;P=b;tn=.5/fp;out=[]
    for i in range(int((T0+2)/dt)):
        t=i*dt;x=X*np.sin(Om*t);xd=X*Om*np.cos(Om*t)
        if t>=tn-1e-9:side*=-1;P=(y-x)+v/w0+side*b;tn+=.5/fp
        a=w0**2*(y-x-P);v+=a*dt;y+=v*dt
        if t>=T0-1e-9 and (i%int(2/n/dt))==0:out.append((t-T0,side,-m*a,xd))
    return out[:n]
if __name__=='__main__':
    for X in(0,.07):
        c=np.array(cycle(X));print(X,'per step force',[(int(c[k,1]),round(c[k:k+24,2].mean())) for k in range(0,96,24)],'F.v mean',(c[:,2]*c[:,3]).mean())
    for fb in(.48,1.03):
        for rel in(0,1):
            print('bridge',fb,'Hz','relative' if rel else 'absolute','velocity rule:',[round(np.mean([run(fb,.01,fp,rel,ph=q) for q in(0,1.6,3.1)])) for fp in(.8,.87,.93,1.0)])
