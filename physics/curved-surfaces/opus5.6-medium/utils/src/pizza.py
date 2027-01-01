from eng import *
from pizza_sim import R as RR,TH,N,mesh as smesh
from scipy.interpolate import CubicSpline,RectBivariateSpline
from scipy.ndimage import map_coordinates
import json,eng
_tex=eng._tex
NX,NS=460,300;X0,Z0=.23,.2
rest,stri,row=smesh();col=np.concatenate([np.arange(i+1) for i in range(N+1)])
def smooth(q,cols=33):
    # q: values at shell nodes (703 x k) -> regular grid rows x cols
    s=np.linspace(0,1,cols);o=np.zeros((N+1,cols,q.shape[1]))
    for i in range(N+1):
        v=q[row==i]
        if i==0:o[i]=v[0]
        elif i<3:
            for k in range(q.shape[1]):o[i,:,k]=np.interp(s,np.linspace(0,1,i+1),v[:,k])
        else:o[i]=CubicSpline(np.linspace(0,1,i+1),v)(s)
    return o
def fields(px=4.0):
    # height (m) and colour of the slice in its own flat coordinates; image spans x 0..X0 (crust to tip), z -Z0/2..Z0/2
    f=HERE+'/../cache/pizza_tex.npz'
    if os.path.exists(f):z=np.load(f);return z['h'],z['c'],z['top']
    h=2000;w=2300;x=(np.arange(w)+.5)/w*X0;z=((np.arange(h)+.5)/h-.5)*Z0;X,Z=np.meshgrid(x,z);r=np.hypot(X0-X,Z)
    n1=fnoise(h,w,1.6,1,lo=6);n2=fnoise(h,w,1.2,2,lo=14);n3=fnoise(h,w,.8,3,lo=40);n4=fnoise(h,w,1.9,4,lo=4)
    H=.0048+.0007*n1+.00028*n2+.00007*n3
    cheese=lin('#e6a647');cream=lin('#f4dcab');brown=lin('#a5501a');sauce=lin('#a02a0c');char=lin('#3a1607')
    v=np.clip(.5+.33*n1+.15*n2,0,1)[...,None];C=cheese*(1-v)+cream*v
    m=np.clip((-n1*.7-n2*.5-1.05)*2.2,0,1)[...,None];C=C*(1-m*.9)+sauce*m*.9;H-=.0009*m[...,0]
    b=np.clip((n2*.8+n4*.8-1.25)*1.5,0,1)[...,None];C=C*(1-b*.75)+brown*b*.75;H+=.0006*b[...,0]
    sp=np.clip((n3-2.1)*2,0,1)[...,None];C=C*(1-sp*.5)+brown*sp*.5
    # pepperoni, slightly cupped
    pep=[(.066,-.045),(.064,.043),(.103,-.004),(.139,-.027),(.136,.029),(.177,.002),(.045,.0)];rg=np.random.default_rng(5);pm=np.zeros((h,w),np.float32)
    for k,(a,c) in enumerate(pep):
        dx,dz=X-a,Z-c;an=np.arctan2(dz,dx);rad=.0165*(1+.03*np.sin(2*an+k)+.02*np.sin(3*an+2*k));u=np.hypot(dx,dz)/rad
        mask=np.clip((1-u)/.03,0,1);sh=np.clip((1.14-u)/.14,0,1)*(1-mask)
        C=C*(1-.5*sh[...,None]*.9)+sauce*.45*sh[...,None]
        base=lin('#93301a')*(1+.30*n3+.22*n2+.12*n1)[...,None];fat=np.clip((fnoise(h,w,1.0,20+k,lo=45)-.75)*1.6,0,1)[...,None];base=base*(1-fat*.6)+lin('#d99a72')*fat*.6
        ed=np.clip((u-.80)/.2,0,1)[...,None]**1.5;base=base*(1-ed*.72)+lin('#4a0f06')*ed*.72
        C=C*(1-mask[...,None])+np.clip(base,0,1)*mask[...,None];Hp=.0054+.0022*np.clip(u,0,1)**2.6*(1+.35*np.sin(2*an+k*1.3))+.00016*n2+.00010*n3;H=H*(1-mask)+Hp*mask;pm=np.maximum(pm,mask)
    # basil flecks
    for k in range(26):
        a,c=rg.uniform(.035,.21),rg.uniform(-.09,.09);th=rg.uniform(0,3.1);dx,dz=X-a,Z-c;p=dx*np.cos(th)+dz*np.sin(th);q=-dx*np.sin(th)+dz*np.cos(th);L=rg.uniform(.0018,.0042);u=np.hypot(p/L,q/(L*.42));mk=np.clip((1-u)/.2,0,1)[...,None];C=C*(1-mk)+lin('#2f5a1c')*(.7+.3*n2[...,None].clip(-1,1))*mk;H+=.0006*mk[...,0]
    # crust
    k=(r-.902*X0)/(.098*X0);cr=np.clip((k+.05+.05*n4)/.10,0,1);hump=np.sqrt(np.clip(1-((k-.47)/.60)**2,0,1))*.0165+.0012*n4+.0003*n2
    cc=lin('#c9822f')*(1-np.clip(.45+.3*n4+.25*(hump/.0165),0,1))[...,None]+lin('#8a4a17')*np.clip(.45+.3*n4+.25*(hump/.0165),0,1)[...,None];bl=np.clip((fnoise(h,w,1.7,9,lo=9)-1.15)*2,0,1)[...,None];cc=cc*(1-bl*.8)+char*bl*.8;fl=np.clip(n3-1.3,0,1)[...,None]*.35;cc=cc*(1-fl)+lin('#f3e2c4')*fl
    C=C*(1-cr[...,None])+cc*cr[...,None];H=H*(1-cr)+np.maximum(hump,.003)*cr
    c=u8(np.clip(C,0,1))[::-1];np.savez(f,h=H.astype(np.float32),c=c,top=pm.astype(np.float32));return H,c,pm
_g=None
def geo():
    global _g
    if _g is None:
        H,c,_=fields();r=np.linspace(.0035,RR,NX);r[-40:]=np.linspace(r[-40],RR,40);s=np.linspace(-1,1,NS);rg=np.random.default_rng(3)
        w=np.interp(r,np.linspace(0,RR,60),gaussian_filter(rg.standard_normal(60),1.5))*.0022;w2=np.interp(r,np.linspace(0,RR,60),gaussian_filter(rg.standard_normal(60),1.5))*.0022
        sr=(1+np.where(s[None]>0,w[:,None],w2[:,None])*np.abs(s[None])**6/np.maximum(r[:,None]*TH,.01))*s[None]
        x=RR-r[:,None]*np.cos(sr*TH);z=r[:,None]*np.sin(sr*TH);fx=x/X0*H.shape[1]-.5;fz=(z/Z0+.5)*H.shape[0]-.5;hh=map_coordinates(gaussian_filter(H,1.2),[fz,fx],order=1,mode='nearest')
        e=np.clip((1-np.abs(s))*r[:,None]*TH/.0022,0,1);hh=hh*(.72+.28*np.sqrt(e*(2-e)));rim=np.clip((RR-r)/.010,0,1)[:,None];hh=hh*np.sqrt(np.clip(rim*(2-rim),0,1))
        und=-.0012-.0020*np.sqrt(np.clip(rim*(2-rim),0,1))*np.ones_like(hh)
        _g=dict(r=r,s=s,sr=sr,h=hh,und=und,uv=np.stack([x/X0,z/Z0+.5],-1))
    return _g
def deform(X):
    g=geo();q=smooth(X);u=np.arange(N+1)/N*RR;v=np.linspace(-1,1,q.shape[1]);S=[RectBivariateSpline(u,v,q[...,k],s=0) for k in range(3)];sr=np.clip(g['sr'],-1.03,1.03)
    rr=np.broadcast_to(g['r'][:,None],sr.shape);ev=lambda dx,dy:np.stack([a.ev(rr,np.clip(sr,-1,1),dx=dx,dy=dy) for a in S],-1)
    P0=ev(0,0);dv=ev(0,1);P0=P0+dv*(sr-np.clip(sr,-1,1))[...,None];n=norm(np.cross(ev(1,0),dv));
    if n[...,1].mean()<0:n=-n
    return P0,n
def slice_mesh(X,strain=None):
    g=geo();P0,n=deform(X);T=P0+n*g['h'][...,None];B=P0+n*g['und'][...,None];c=None
    if strain is not None:c=strain
    top=grid(T,g['uv'],c=c);
    if (top['n']*n.reshape(-1,3)).sum(1).mean()<0:top['n']=-top['n']
    bot=grid(B[::4,::4],np.stack(np.broadcast_arrays(g['r'][::4,None]*4,g['sr'][::4,::4]),-1));sd=[]
    for k in(0,-1):
        w=np.linspace(0,1,7)[None,:,None];a=T[:,k][:,None];b=B[:,k][:,None];p=a*(1-w)+b*w;out=norm(P0[:,k]-P0[:,NS//2])[:,None]*np.sin(np.pi*w)*.0009*np.clip(np.arange(len(P0))/10,0,1)[:,None,None];m=grid(p+out);
        lay=np.array([lin('#d9973c'),lin('#b5431a'),lin('#e2b777'),lin('#ecc98f'),lin('#e8c184'),lin('#d39a55'),lin('#a5682c')]);rg=np.random.default_rng(k+5);m['c']=(np.broadcast_to(lay[None],p.shape)*(1+.10*gaussian_filter(rg.standard_normal(p.shape[:2]),(2,.6))[...,None]*2)).reshape(-1,3)
        if (m['n']*np.repeat(norm(P0[:,k]-P0[:,NS//2]),7,0)).sum(1).mean()<0:m['n']=-m['n']
        sd.append(m)
    p=np.stack([T[-1]*(1-w)+B[-1]*w for w in np.linspace(0,1,4)],1);m=grid(p);m['c']=np.broadcast_to(lin('#b06a28'),(len(m['p']),3)).copy();sd.append(m)
    p=np.stack([T[0]*(1-w)+B[0]*w for w in np.linspace(0,1,7)],1);m=grid(p);m['c']=np.broadcast_to(lay[None],p.shape).reshape(-1,3).copy();sd.append(m)
    return top,bot,join(sd),P0,n
_bk=None
def bokeh_env(seed=2,warm=1.):
    h,w=512,1024;im=Image.new('RGB',(w*2,h*2),(0,0,0));a=np.zeros((h*2,w*2,3),np.float32);y=np.linspace(1,-1,h*2)[:,None];x=np.linspace(-1,1,w*2)[None]
    a+=(lin('#1b1613')*(.55+.45*np.clip(1-np.abs(y),0,1))[...,None])*.9;a+=lin('#3a2413')*np.exp(-((y-.12)/.25)**2)[...,None]*(.5+.5*np.cos(x*3.1+1))[...,None]
    r=np.random.default_rng(seed);Y,X=np.mgrid[:h*2,:w*2]
    for k in range(420):
        cx,cy=r.uniform(0,w*2),h+r.normal(-70,95);rad=r.uniform(4,10.5);c=lin(['#ffb35c','#ff8a3c','#ffd9a0','#ffcf87','#7fc4d8'][r.integers(5)])*r.uniform(.12,.75);y0,y1,x0,x1=int(max(cy-40,0)),int(cy+40),int(max(cx-40,0)),int(min(cx+40,w*2))
        d=np.hypot(X[y0:y1,x0:x1]-cx,Y[y0:y1,x0:x1]-cy);a[y0:y1,x0:x1]+=(np.clip((rad-d)/1.5,0,1)*(.75+.25*(d/rad)**2))[...,None]*c
    return u8(np.clip(gaussian_filter(a,(1.5,1.5,0)),0,1))
OFF=np.array([-.10,.225,0])
def build(s,X,strain=None,push=None,plate=True):
    for k,f in(('wood',lambda:wood(seed=3)),('piz',lambda:fields()[1])):
        if k not in _tex:tex(k,f())
    if 'bk' not in _tex:_tex['bk']=bokeh_env()
    s.envtex(_tex['bk'],1.);s.light((-.55,1.05,.75),(0,.2,0),.55,.55,(21,17.5,13));s.light((.75,.65,-.75),(0,.2,0),.7,.5,(10,7.2,4.6));s.light((.5,.45,1.3),(0,.2,0),.8,.5,(1.6,1.9,2.4))
    s.mesh(plane(0,1.6,1.2,rep=1.2),s.mat((.75,.75,.75),.32,.04,tex=tex('wood')))
    if plate:
        q=np.array([(0,.004),(.09,.004),(.098,.006),(.128,.016),(.131,.0165),(.132,.0155),(.128,.013),(.098,.002),(.08,0)]);rr=np.interp(np.linspace(0,8,60),range(9),q[:,0]);yy=gaussian_filter(np.interp(np.linspace(0,8,60),range(9),q[:,1]),1.);ph=np.linspace(0,2*np.pi,97);p=np.stack([rr[:,None]*np.sin(ph),np.broadcast_to(yy[:,None],(60,97)),rr[:,None]*np.cos(ph)],-1)
        m=grid(p+[.10,0,0]);m['n']*=np.where(m['n'][:,1:2]*np.where(np.arange(60)<42,1,-1).repeat(97)[:,None]<0,-1,1);s.mesh(m,s.mat((.80,.79,.76),.18,.05))
    top,bot,sd,P0,n=slice_mesh(X,strain);tr=lambda m:dict(m,p=m['p']+OFF)
    s.mesh(tr(top),s.mat((1,1,1),.30,.05,tex=tex('piz')));s.mesh(tr(bot),s.mat(lin('#b57a3a'),.8,.02));s.mesh(tr(sd),s.mat((1,1,1),.75,.02))
    br=s.mat((.93,.66,.33),.2,metal=1);st=s.mat((.62,.63,.66),.25,metal=1);wd=[];post=np.array([-.085,0,0]);cl=[]
    g=geo();ir=np.argmin(abs(g['r']-RR*.965))
    for sv in(-.82,0,.82):
        j=np.argmin(abs(g['s']-sv));nn=n[ir,j];c=P0[ir,j]+OFF;tx=np.array([-1,0,0.]);out=c+tx*.030
        for hh,q in((g['h'][ir,j]+.0016,1),(g['und'][ir,j]-.0016,-1)):
            a=c+nn*hh+(-tx)*.004;wd.append(tube([a,c+nn*hh+tx*.012,out+nn*.0035*q],.0021,12))
        cl.append(xf(sphere((0,0,0),(.0075,.0065,.0065),16,24),t=out))
        hub=np.array([post[0]+OFF[0]+.0,OFF[1]+.0,0]);wd.append(tube([out,lerp(out,hub,.5)+np.array([-.008,0,0]),hub+[0,0,sv*.012]],.0026,12))
    s.mesh(join(wd),st);s.mesh(join(cl),br);hp=[post[0]+OFF[0],OFF[1],0];s.mesh(join([sphere(hp,.012,20,30),tube([[hp[0],.012,0],[hp[0],hp[1]+.05,0]],.0048,20)]),br);ph=np.linspace(0,2*np.pi,65);pr=np.array([(0,.016),(.045,.016),(.05,.013),(.052,.007),(.052,0)]);p=np.stack([pr[:,:1]*np.sin(ph),np.broadcast_to(pr[:,1:],(5,65)),pr[:,:1]*np.cos(ph)],-1);m=grid(p+[hp[0],0,0],flip=False);m['n']*=np.sign(m['n'][:,1:2]+1e-9+ .0);s.mesh(m,br)
    if push is not None:
        a=np.array(push);s.mesh(join([tube([a+[0,.004,0],a+[.02,.35,0]],np.array([.0035,.0050]),16)]),s.mat(lin('#d9b27a'),.5))
    return P0+OFF,n
if __name__=='__main__':
    import sys
    from pizza_sim import *
    r,t,rw=mesh();fix=rw>=N-2;k=8
    f=HERE+'/../cache/tst.npz'
    if not os.path.exists(f):
        A=[]
        for K in(0,8):
            s=Sheet(r,t,Eh,nu,B,rho)
            for u in np.linspace(0,1,11)[1:]:s.run(fix,np.where(fix[:,None],curl(r,K*u),s.X),0,.05,2.5e-5,damp=6)
            s.run(fix,s.X.copy(),9.81,1.2,2.5e-5,damp=8);A.append(s.X.copy())
        np.savez(f,a=np.array(A))
    A=np.load(f)['a']
    import time
    for i,cam in((0,dict(eye=(.40,.24,.58),at=(-.0,.165,0),fov=26,ap=.005)),(1,dict(eye=(.62,.33,.24),at=(.0,.20,0),fov=24,ap=.005))):
        t0=time.time();s=Scene();build(s,A[i]);t1=time.time();a=s.render(cam,4,.75);print(t1-t0,time.time()-t1);finish(a).save(f'/tmp/p{i}.png')
