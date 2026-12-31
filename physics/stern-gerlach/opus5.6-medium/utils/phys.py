# First-principles numbers and data for the Stern-Gerlach film
import numpy as np, json
from numba import njit
muB=9.2740e-24;kB=1.380649e-23;u=1.66054e-27;m=107.868*u;hbar=1.0546e-34;me=9.1094e-31;c=2.998e8;e=1.602e-19
R={}
# --- 2-D magnetostatics between a knife edge (top) and a grooved pole (bottom); iron = equipotential. units mm
h=.05;X=np.arange(-6,6+h/2,h);Y=np.arange(-6,6+h/2,h);nx,ny=len(X),len(Y);xx,yy=np.meshgrid(X,Y)
TIP=1.0  # knife apex at y=+1 (rounded r .1); groove: walls at |x|=1.25, top y=-1, floor y=-3
top=yy>=TIP+np.maximum(0,np.abs(xx)-.05)*1.15
bot=(yy<=-1.0)&~((np.abs(xx)<1.25)&(yy>-3.0))
@njit
def sor(p,fix,n,w):
    ny,nx=p.shape
    for k in range(n):
        for i in range(ny):
            for j in range(nx):
                if fix[i,j]:continue
                a=p[i-1,j] if i else p[1,j];b=p[i+1,j] if i<ny-1 else p[ny-2,j];c=p[i,j-1] if j else p[i,1];d=p[i,j+1] if j<nx-1 else p[i,nx-2]
                p[i,j]+=w*((a+b+c+d)/4-p[i,j])
p=np.where(top,1.,np.where(bot,-1.,yy/3.));sor(p,top|bot,6000,1.97)
By,Bx=np.gradient(p,h);By,Bx=-By,-Bx;B=np.hypot(Bx,By);B[top|bot]=np.nan
Gy,Gx=np.gradient(B,h)
at=lambda F,x,y:F[int(round((y+6)/h)),int(round((x+6)/h))]
# scale: |B|=0.1 T... use gradient 10 T/cm at beam position, 0.3 mm below the edge
yb=TIP-.3; sc=1000/at(Gy,0,yb)*1e0 # T/m wanted ; B in arb/mm -> T per arb
print('B at beam if gradient=1000 T/m:',at(B,0,yb)*sc*1e-3,'T')
for x in(0,.1,.2,.4,.6,.8):print('x',x,'dB/dy rel',round(at(Gy,x,yb)/at(Gy,0,yb),3))
# --- trajectories: magnet 3.5 cm; plate right at the end. a=mu cos G/m
L=.035;T=1323.
rng=np.random.default_rng(1);N=400000
def speeds(N): # effusive beam v^3 exp(-v^2/a^2): v^2/a^2 ~ Gamma(2)
    return np.sqrt(2*kB*T/m)*np.sqrt(rng.gamma(2,1,N))
v=speeds(N);t=L/v
R['v_mean']=v.mean();a=muB*1000/m;R['accel']=a;R['accel_g']=a/9.81;R['deflect_mm_mean']=float((.5*a*t**2).mean()*1e3);R['deflect_mm_at_mean_v']=.5*a*(L/v.mean())**2*1e3
# --- plate image: horizontal line .8 mm long, .03 high, gradient varies along the line
from scipy.interpolate import RegularGridInterpolator as RI
G=RI((Y,X),np.nan_to_num(Gy),bounds_error=False,fill_value=0);Gg=RI((Y,X),np.nan_to_num(Gx),bounds_error=False,fill_value=0)
def plate(kind,N=3000000,W=(-.75,.75),H=(-.42,.42),nx=600,ny=336):
    x0=rng.uniform(-.4*1.0,.4*1.0,N);y0=rng.uniform(-.02,.02,N)+rng.normal(0,.008,N);v=speeds(N);t=L/v
    s=sc/at(Gy,0,yb)*0+1000/at(Gy,0,yb)
    gy=G(np.stack([yb+y0,x0],1))*s;gx=Gg(np.stack([yb+y0,x0],1))*s
    cs={'off':np.zeros(N),'q':rng.choice([-1.,1.],N),'cl':rng.uniform(-1,1,N)}[kind]
    k=.5*muB*cs/m*t**2*1e3
    H_,_,_=np.histogram2d(y0+k*gy,x0+k*gx,bins=(ny,nx),range=(H,W));return H_
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
import os;os.makedirs('app/d',exist_ok=True)
O={k:gf(plate(k),1.2) for k in('off','cl','q')};mx=O['q'].max()
for k,H in O.items():
    I=np.clip(H/(O['off'].max() if k=='off' else mx),0,1)[::-1];Image.fromarray((I*255).astype('uint8')).save(f'app/d/plate_{k}.png')
mid=O['q'][:,290:310].sum(1);yy_=np.linspace(-.42,.42,336);up=yy_[168+np.argmax(mid[168:])];dn=yy_[np.argmax(mid[:168])];R['split_peak_mm']=up-dn
q=O['cl'][:,290:310].sum(1);R['classical_peak_mm']=float(yy_[np.argmax(q)])
R['line_centre_dip_quantum']=mid[163:173].mean()/mid.max();R['classic_dip']=q[163:173].mean()/q.max()
# --- spinning-ball electron
re=2.8179e-15;S=hbar/2
R['surface_speed_c_solid_classical_radius']=5/4*hbar/(me*re)/c;R['shell']=3/4*hbar/(me*re)/c;R['with sqrt3']=R['surface_speed_c_solid_classical_radius']*3**.5
R['at 1e-18 m']=5/4*hbar/(me*1e-18)/c;R['radius_needed_for_c_fm']=5/4*hbar/(me*c)*1e15
# --- Einstein-de Haas, iron rod radius 1 mm
Ms=1.71e6;gp=1.92;R['EdH_deg_per_s_0.3mm_wire']=np.degrees(2*Ms*2*me/(gp*e)/(7870*(.15e-3)**2/2))
R['larmor_GHz_0.1T']=2*muB*.1/(2*np.pi*hbar)/1e9
for k,x in R.items():print(k,x)
json.dump({k:float(x) for k,x in R.items()},open('results.json','w'),indent=1)
# field data for the picture: |B| map + field lines
Bn=np.nan_to_num(B/np.nanmax(B[40:-40,40:-40]));Image.fromarray((np.clip(Bn,0,1)**.6*255).astype('uint8')[::-1]).save('app/d/bmap.png')
fx=RI((Y,X),np.nan_to_num(Bx),bounds_error=False,fill_value=0);fy=RI((Y,X),np.nan_to_num(By),bounds_error=False,fill_value=0)
# seeds evenly spaced in flux along y=0
xs=np.linspace(-4,4,801);By0=np.abs(fy(np.stack([0*xs,xs],1)));F=np.cumsum(By0);F-=F[400];step=F[-1]/9.5;lines=[]
for k in range(-9,10):
    x=np.interp(k*step,F,xs);P=[]
    for sgn in(1,-1):
        q=np.array([0.,x]);l=[]
        for _ in range(400):
            b=np.array([fy(q[None])[0],fx(q[None])[0]]);n=np.hypot(*b)
            if n<1e-3:break
            q=q-sgn*b/n*.02*np.sign(By[120,120]) if False else q+sgn*b/n*.02*(1 if at(By,0,0)>0 else -1)
            if at(top|bot,np.clip(q[1],-6,6),np.clip(q[0],-6,6)):break
            l.append([round(q[1],3),round(q[0],3)])
        P=(l[::-1]+[[round(x,3),0.]]+P) if sgn==1 else P+l
        if sgn==1:P=l[::-1]+[[round(x,3),0.]]
    lines.append(P[::4])
json.dump(lines,open('app/d/lines.json','w'))
