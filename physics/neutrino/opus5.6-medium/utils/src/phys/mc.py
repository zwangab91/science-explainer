import numpy as np,json
r=np.random.default_rng(4)
# electrons, 0.27 MeV, straight into rock (SiO2, 2.65 g/cc): CSDA loss + Highland multiple scattering
me=.511;X0=27.05
def rng_(E):return .412*E**(1.265-.0954*np.log(E)) # g/cm2
Eg=np.linspace(.002,.5,4000);Rg=np.where(Eg>.01,rng_(np.maximum(Eg,.01)),rng_(.01)*(Eg/.01)**1.7)
T=[];dep=[]
for i in range(400):
    E=.27;p=np.zeros(3);d=np.array([0,-1.,0]);P=[p[:2].copy()];ds=.0006
    R=np.interp(E,Eg,Rg)
    while R>ds:
        R-=ds;E=np.interp(R,Rg,Eg);pc=np.sqrt(E*(E+2*me));b=pc/(E+me);th0=13.6/(b*pc)*np.sqrt(ds/X0)*(1+.038*np.log(ds/X0/b/b));th0=min(max(th0,0),1.2)
        a=r.normal(0,th0,2);u=np.cross(d,[.3,.2,.93]);u/=np.linalg.norm(u);v=np.cross(d,u);d=d+u*np.tan(np.clip(a[0],-1.3,1.3))+v*np.tan(np.clip(a[1],-1.3,1.3));d/=np.linalg.norm(d)
        p=p+d*ds/2.65*10;P.append(p[:2].copy())
        if p[1]>0:break
    P=np.array(P)
    if p[1]<=0:dep.append(-P[:,1].min())
    if len(T)<14 and p[1]<=0:T.append(np.round(P,4).tolist())
print('electron max depth mm: mean %.3f max %.3f'%(np.mean(dep),max(dep)),'path pts',[len(t) for t in T])
# Sun map: nu-e events, 8B electron spectrum, Super-K resolution (1 sigma cone 35.5 deg@3.49 .. 18.5@14.49), flat background
Ek=np.array([3.49,6.49,9.49,14.49]);S=np.array([35.5,27.4,23.0,18.5])
Ev=np.linspace(4,14.6,2000);Q=14.6;f=Ev**2*(Q-Ev+me)*np.sqrt((Q-Ev+me)**2-me*me)
f=f/f.sum();n=60000;E=r.choice(Ev,n*3,p=f)
Tm=2*E*E/(2*E+me);keep=r.random(len(E))<Tm/Tm.max();E=E[keep];Tm=Tm[keep]
gl,gr=.7386,.2386;Te=r.random(len(E))*Tm;w=(gl**2+gr**2*(1-Te/E)**2);ok=(r.random(len(E))<w/(gl**2+gr**2))&(Te>3.49);E=E[ok];Te=Te[ok]
ct=(1+me/E)*np.sqrt(Te/(Te+2*me));th=np.degrees(np.arccos(np.clip(ct,-1,1)))
s68=np.interp(Te,Ek,S);sg=s68/1.515 # 68% cone -> 2D gaussian sigma per axis
ph=r.random(len(E))*6.283;x=th*np.cos(ph)+r.normal(0,1,len(E))*sg;y=th*np.sin(ph)+r.normal(0,1,len(E))*sg
print('events',len(x),'median scatter angle %.1f deg, median offset %.1f deg'%(np.median(th),np.median(np.hypot(x,y))))
m=min(len(x),24000);np.stack([x,y],1)[:m].astype('<f4').tofile('../app/tex/sun.bin')
json.dump(T,open('../app/tex/el.json','w'))
