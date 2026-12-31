# Run from src/ after build.sh has made the simulations: PYTHONPATH=. ../venv/bin/python ../checks/verify.py
from sims import *
nb.set_num_threads(1);t0=time.time()
print('2D m vs Onsager-Yang');L=256
for T in(1.5,2.0,2.2,2.4,3.0):
    s=np.ones((L,L),np.int8);sd=S(L,3);sweep(s,P(T),1500,sd);m=[];e=[]
    for k in range(400):
        sweep(s,P(T),5,sd);m.append(abs(s.mean()));e.append(-(s*np.roll(s,1,0)+s*np.roll(s,1,1)).mean())
    ex=(1-np.sinh(2/T)**-4)**.125 if T<TC else 0
    from numpy import cosh,sinh,tanh,pi
    k_=2*sinh(2/T)/cosh(2/T)**2;th=(np.arange(20000)+.5)/20000*pi/2;K=(1/np.sqrt(1-(k_*np.sin(th))**2)).mean()*pi/2
    ee=-1/tanh(2/T)*(1+2/pi*(2*tanh(2/T)**2-1)*K)
    print(T,'m',round(np.mean(m),4),'exact',round(ex,4),'| E',round(np.mean(e),4),'exact',round(ee,4))
s=np.load('sim/crit_b.npy').astype('f4');print('crit E',-(s*np.roll(s,1,0)).mean()-(s*np.roll(s,1,1)).mean(),'exact',-2**.5)
r=[2,4,8,16,32,64,128];g=[((s*np.roll(s,q,1)).mean()+(s*np.roll(s,q,0)).mean())/2 for q in r];print('G(r)',np.round(g,4),'G r^.25',np.round(np.array(g)*np.array(r)**.25,4),'exact amplitude 0.70338','slope',np.polyfit(np.log(r),np.log(g),1)[0],'exact -0.25')
d=np.load('sim/d3.npy').astype('f4');print('3D E',-sum((d*np.roll(d,1,a)).mean() for a in range(3)),'lit -0.9906')
h=np.load('sim/heat.npz')
for T in(1.5,1.95,2.1,2.2,2.25):
    i=np.argmin(abs(h['T']-T));print('film curve T',round(float(h['T'][i]),3),round(float(h['m'][i]),3),'exact',round((1-np.sinh(2/h['T'][i])**-4.)**.125,3))
i=np.argmax(h['m']<.05);print('film curve below 5% at T/Tc',h['T'][i]/TC,time.time()-t0)
