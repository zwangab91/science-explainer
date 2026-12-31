# Wiping one bit: overdamped bead (2 um glass in water, 20 C) in a two-well laser trap; barrier down, push left, barrier up. Average heat = average work over the cycle.
import numpy as np
rng=np.random.default_rng(1);D=.215/.45**2 # in well-half-distances^2 per s
def U(x,b,f):return b*(x*x-1)**2/1.0+f*x
def run(tau,n=3000,B=8.,rec=0):
    x=np.where(rng.random(n)<.5,-1.,1.)+rng.normal(0,1/np.sqrt(8*B),n)
    ph=[('lower',tau*.25),('push',tau*.35),('raise',tau*.3),('release',tau*.1)];b0=1.2;F=5.;W=np.zeros(n);b,f=B,0.;dt=4e-4;tr=[]
    for nm,T in ph:
        N=int(T/dt)
        for i in range(N):
            s=(i+1)/N;b1,f1=(B+(b0-B)*s,0) if nm=='lower' else (b0,F*s) if nm=='push' else (b0+(B-b0)*s,F) if nm=='raise' else (B,F*(1-s))
            W+=U(x,b1,f1)-U(x,b,f);b,f=b1,f1;x=x-D*dt*(4*b*x*(x*x-1)+f)+np.sqrt(2*D*dt)*rng.normal(size=n)
            if rec and i%16==0:tr.append((x[0],b,f))
    return W.mean()/np.log(2),W.std()/np.sqrt(n)/np.log(2),(x<0).mean(),tr
if __name__=='__main__':
    for t in(5,10,25,100):print(t,*[round(float(v),3) for v in run(t)[:3]],flush=True)
