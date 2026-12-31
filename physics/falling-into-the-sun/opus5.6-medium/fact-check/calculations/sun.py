import sys, numpy as np
z=np.load(sys.argv[1],allow_pickle=False)
r,T,rho,l,q,L,eps=[z[k] for k in('r','T','rho','l','q','L','eps')]
R=6.9599e10;G=6.674e-8;M=1.989e33;c=2.998e10
d=(1-r)*R/1e5
f=lambda dk,y:np.interp(dk,d[::-1],y[::-1])
print('depth km: T(C) rho(kg/m3) mfp(m)')
for D in(0,100,306,1016,1400,1430,1971,2300,3600,19000,160000):
    print(D,round(f(D,T)-273), '%.3g'%(f(D,rho)*1000),'%.3g'%(f(D,l)/100))
for n,w in(('person .985',.985),('iron 7.87',7.87),('gold 19.3',19.3)):print(n,'%% down %.1f'%(100*(1-np.interp(-w,-rho,r))))
print('centre T',T[0],'rho',rho[0],'mfp mm',l[0]*10,'W/m3',eps[0]*rho[0]*.1,'x.07',eps[0]*rho[0]*.007)
AU=1.496e13;GM=G*M
def tt(x): x=x/AU; return np.sqrt(AU**3/(2*GM))*(np.sqrt(x*(1-x))+np.arccos(np.sqrt(x)))/86400
print('fall days to surface',tt(R),'v km/s',np.sqrt(2*GM*(1/R-1/AU))/1e5)
xs=np.geomspace(R,AU*.99999,20000);ts=np.array([tt(x) for x in xs])
for day in(53.2,63.3,64.4):
    x=np.interp(-day,-ts,xs);print('day',day,'dist centre Mkm',x/1e11,'surface',(x-R)/1e11)
j=r<=.713
print('walk yr',np.trapezoid(r[j]*R/(l[j]*c),r[j]*R)/3.156e7)
# --- drag on real fall: m dv/dt = mg - 0.5 Cd rho A v^2  (Cd~2 free-molecular/hypersonic)
for name,m,A,Cd in(('spread-eagle, 150 kg with suit, 0.7 m2',150,.7,1.5),('head-first dive, 150 kg, 0.15 m2',150,.15,1.0)):
    v=6.16e5;h=2500e3 # start above; density above r=1 from model where available
    x=-500e3;t=0;dt=2e-4;pk=0;out=[]
    # density above the photosphere from the model; extrapolate with 150 km scale height
    dm=d*1e3
    lr=np.log(rho*1000)
    def rh(x):
        if x<dm[-1]: return np.exp(lr[-1])*np.exp((x-dm[-1])/1.5e5)
        return np.exp(np.interp(x,dm[::-1],lr[::-1]))
    t0=None
    while t<20 and v>3.08e5/3:
        rr=rh(x);a=274-.5*Cd*rr*A*v*v/m;pk=max(pk,-a);v+=a*dt;x+=v*dt;t+=dt
        if t0 is None and x>=0:t0=t;out.append(('at tau=2/3: speed frac %.2f, decel g %.3g, ram pressure bar %.3g'%(v/6.16e5,-a/9.81,rr*v*v/1e5)))
        if v<3.08e5 and len(out)<2:out.append('half speed at depth km %.0f after %.2f s'%(x/1e3,t-(t0 or t)))
    print(name,out,'peak decel g %.3g'%(pk/9.81),'1/6 speed at depth km %.0f'%(x/1e3))
