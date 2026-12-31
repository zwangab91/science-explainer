import numpy as np
from scipy.integrate import solve_ivp,quad
ke2=1.43996 # MeV fm
Z=79;E=7.687;D=ke2*2*Z/E;Ra=144e3 # fm metallic radius
Rn=1.2*197**(1/3)
print('alpha speed km/s',299792*np.sqrt(1-1/(1+E/3727.4)**2))
print('D fm',D,'gold nucleus R',Rn,'atom/nucleus',Ra/Rn,'atom R / D',Ra/D)
def acc(r,R): # accel in units where E=1/2 v^2=1/2 (v=1): a = D/2 * f
    d=np.hypot(*r);return D/2*np.array(r)/max(d,R)**3 if d<R else D/2*np.array(r)/d**3
def defl(b,R):
    L=max(R,D)*400
    f=lambda t,y:np.r_[y[2:],acc(y[:2],R)]
    s=solve_ivp(f,(0,2.2*L),[-L,b,1,0],rtol=1e-9,atol=1e-12*L,max_step=L/50)
    # fine region
    return np.degrees(np.arctan2(s.y[3,-1],s.y[2,-1])),s
def defl2(b,R): # stop steps small near the ball
    L=max(R,D)*60
    f=lambda t,y:np.r_[y[2:],acc(y[:2],R)]
    s=solve_ivp(f,(0,2.1*L),[-L,b,1,0],rtol=1e-10,atol=1e-10*R,max_step=max(R,D)/10)
    return np.degrees(np.arctan2(s.y[3,-1],s.y[2,-1])),s
m=max(defl2(x*Ra,Ra)[0] for x in np.linspace(.3,1.2,10));print('pudding max single deflection deg (positive ball only)',m)
b=20.;t,s=defl2(b,Rn);print('check Rutherford b=20fm',t,np.degrees(2*np.arctan(D/2/b)))
print('head-on turns back when R <1.5D =',1.5*D,'fm; squeeze factor',Ra/(1.5*D))
for q in(10,100,1000,3000,3300,1e4):
    R=Ra/q;print('squeeze',q,'max defl',max(defl2(x*R,R)[0] for x in(.02,.2,.4,.6,.8,1,1.3)),'near head-on b=.02R',defl2(.02*R,R)[0], 'E kin at centre/E',1-1.5*D/R)
n=19.3/196.97*6.022e23*1e6;t=4e-7;sig=np.pi*(D*1e-15/2)**2
print('foil .4um: layers',t/2.355e-10,'fraction>90',n*t*sig,'1 in',1/(n*t*sig),'per atom of layer 1 in',1/(sig*n*2.355e-10))
lay=t/2.355e-10;print('Rutherford 1/20000 -> per atom 1 in',20000*lay,'width ratio',np.sqrt(20000*lay))
print('mean multiple scattering ~0.87deg; P(>90) gaussian exponent log10',-(90/.87)**2*np.pi/4/np.log(10))
# thick platinum: E(x) from R~E^1.5 with 16.5um range, 45deg in, 45deg out must still escape
Zp=78;nP=21.45/195.08*6.022e23*1e6;RP=15e-6
def frac(E0):
    R0=RP*(E0/7.687)**1.5
    f=lambda x:nP*np.pi*(ke2*2*Zp*1e-15/(E0*(1-x/R0)**(2/3))/2)**2
    return quad(f,0,R0/2)[0]
print('thick Pt: 1 in',1/frac(7.687),'(order of magnitude; measured 1 in 8000)')
print('electron mass share %',79*5.48580e-4/196.9666*100,'alpha/electron',4.0015/5.4858e-4)
print('marble in 260 m stadium mm',260e3/(Ra/Rn))
A=np.array([150,135,120,105,75,60,45,37.5,30,22.5,15]);N=np.array([33.1,43,51.9,69.5,211,477,1435,3300,7800,27300,132000])
r=N*np.sin(np.radians(A/2))**4;print(r.round(1),'scale',np.exp(np.log(r).mean()),'max dev',np.exp(np.abs(np.log(r)-np.log(r).mean()).max()))
