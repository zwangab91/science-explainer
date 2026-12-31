import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src')); from paths import ROOT,WORK
# first-principles checks used by the film
import numpy as np, math
from scipy.integrate import quad
G,c,Ms=6.674e-11,2.998e8,1.989e30; Mt=65*Ms; M=G*Mt/c**3; eta=36*29/65**2
print('M in s',M,'eta',eta,'detector-frame M',M*1.088)
f=lambda s:s**-1.5/(math.pi*M)   # GW frequency, source frame
print('sep at f_gw(det)=35,150,250 Hz [M, km]:',[(round((math.pi*M*F*1.088)**(-2/3),2),round((math.pi*M*F*1.088)**(-2/3)*M*c/1e3)) for F in(35,150,250)])
E_=3*Ms*c*c; print('E rad',E_,'J')
h=1e-21; ly4=4.2465*9.4607e15; print('Proxima km',ly4/1e3,'dL um',h*ly4*1e6)
H0=67.9*1e3/3.0857e22; Om=.306
lb=lambda z:quad(lambda x:1/((1+x)*math.sqrt(Om*(1+x)**3+1-Om)),0,z)[0]/H0/3.156e16
print('lookback Gyr z=.05,.09,.12',[round(lb(z),2) for z in(.05,.09,.12)])
Dc=lambda z:quad(lambda x:1/math.sqrt(Om*(1+x)**3+1-Om),0,z)[0]*c/H0/3.0857e25
R=lambda z:35*((1+z)/1.2)**2.5
rate=quad(lambda z:R(z)/(1+z)*4*math.pi*Dc(z)**2*c/H0/3.0857e25/math.sqrt(Om*(1+z)**3+1-Om),0,1.5)[0]
print('BBH mergers per yr out to z=1.5',rate,'-> one per min',525600/rate)
print('peak L W 3.6e49; starlight: j~2e8 Lsun/Mpc3 x V',2e8*4/3*math.pi*(Dc(1100)*1e3)**3*3.8e26,'W')
# arrival delay geometry
def ecef(la,lo): la,lo=map(math.radians,(la,lo)); return 6.371e6*np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)])
Hh,L=ecef(46.455,-119.408),ecef(30.563,-90.774); b=Hh-L; print('baseline km',np.linalg.norm(b)/1e3,'max ms',np.linalg.norm(b)/c*1e3)
jd=2457279.5+(9*3600+50*60+45)/86400; g=math.radians((280.46061837+360.98564736629*(jd-2451545))%360); print('gmst h',math.degrees(g)/15)
for ra,de in((1.95,-1.27),(2.2,-1.2),(1.4,-1.2)):
    n=np.array([math.cos(de)*math.cos(ra-g),math.cos(de)*math.sin(ra-g),math.sin(de)]) ; print(ra,de,'delay H-L ms',-(b@n)/c*1e3,'src dir ecef',n.round(3))
# waveform
from scipy.signal import hilbert
MT,MV=np.loadtxt(ROOT+'data/fig1-waveform-H.txt').T; a=np.abs(hilbert(MV)); print('peak t',MT[a.argmax()],MT[0],MT[-1])
p=np.unwrap(np.angle(hilbert(MV))); fr=np.gradient(p,MT)/2/np.pi
for t in(.27,.3,.33,.36,.39,.41,.42,.43): print(t,round(float(np.interp(t,MT,fr)),1),round(float(np.interp(t,MT,a)),2))
