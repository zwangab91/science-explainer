# Repeats the checks behind the picture: time step, slit counts, and where the dark bands lie. Takes about a minute.
import sys,os,subprocess,numpy as np
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if not os.path.exists('cache/flux_u_0.002.npy'): subprocess.run([sys.executable,'src/tdse.py','u','.002','0'],check=True)
x,b=np.load('cache/flux_b_0.004.npy');u=np.load('cache/flux_u_0.004.npy')[1];f=np.load('cache/flux_u_0.002.npy')[1]
print('halving the time step changes the shape of the pattern by at most %.2f%% of its peak'%(100*abs(u/u.sum()-f/f.sum()).max()*f.sum()/f.max()))
print('two slits let through %.3f times as many electrons as one'%(b.sum()/u.sum()))
L=lambda q,s:np.hypot(q-s*4.39/2,33.5)   # from the exit side of the wall (z=0.5) to the screen (z=34)
q=[i for i in range(1,len(x)-1) if 0<x[i]<14 and b[i]<b[i-1] and b[i]<b[i+1]]
print('path differences at the dark bands, in wavelengths (theory: 0.5, 1.5, 2.5 ...):',[round(float((L(x[i],-1)-L(x[i],1))/.5),2) for i in q])
v,e,h,me,qe=0,600,6.62607015e-34,9.1093837e-31,1.602176634e-19
g=1+e*qe/(me*299792458**2);v=299792458*(1-1/g**2)**.5
print('a 600 eV electron moves at %.0f km/s, so at one a second the mean gap is that many km'%(v/1000))
