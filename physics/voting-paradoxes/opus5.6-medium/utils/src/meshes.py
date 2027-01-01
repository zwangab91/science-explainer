"""All models, sculpted as distance fields and turned into meshes. python3 meshes.py makes work/mesh/*.npz"""
import numpy as np, os, sys
from skimage.measure import marching_cubes
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=R+"/work/mesh"
# material ids (table in engine.py)
M=dict(food=0,table=1,wood=2,tint=3,gloss=4,ceramic=5,brass=6,black=7,tex=8,glow=9,stone=10,stain=11,wet=12)
rng=np.random.default_rng(7)
def L(x,y,z=None): return np.sqrt(x*x+y*y+(0 if z is None else z*z))
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def rcone(x,y,z,r1,r2,h):
    q=L(x,y); b=(r1-r2)/h; a=np.sqrt(1-b*b); k=-q*b+z*a
    return np.where(k<0,L(q,z)-r1,np.where(k>a*h,L(q,z-h)-r2,q*a+z*b-r1))
def cyl(x,y,z,r,h,rd=.02):  # centre z=0, half height h
    a=L(x,y)-r+rd; b=np.abs(z)-h+rd; return np.minimum(np.maximum(a,b),0)+L(np.maximum(a,0),np.maximum(b,0))-rd
def box(x,y,z,a,b,c,rd=.02):
    p,q,s=np.abs(x)-a+rd,np.abs(y)-b+rd,np.abs(z)-c+rd
    return L(np.maximum(p,0),np.maximum(q,0),np.maximum(s,0))+np.minimum(np.maximum(p,np.maximum(q,s)),0)-rd
def vn(x,y,z,f,seed=0):   # cheap smooth noise
    r=np.random.default_rng(seed); s=0
    for i in range(7):
        k=r.normal(size=3); k*=f*(.6+.9*r.random())/np.linalg.norm(k); s=s+np.sin(k[0]*x+k[1]*y+k[2]*z+r.random()*6.28)
    return s/3.5
def mc(f,lo,hi,h,mat,col=(1,1,1)):
    ax=[np.arange(a-2*h,b+2*h,h,dtype=np.float32) for a,b in zip(lo,hi)]
    g=f(*np.meshgrid(*ax,indexing="ij")).astype(np.float32)
    v,t,_,_=marching_cubes(g,0,spacing=(h,h,h)); v=v+np.array([a[0] for a in ax]); t=t[:,::-1]
    e=h*.6; x,y,z=v.T
    n=np.stack([f(x+e,y,z)-f(x-e,y,z),f(x,y+e,z)-f(x,y-e,z),f(x,y,z+e)-f(x,y,z-e)],1); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    c=col(x,y,z) if callable(col) else np.tile(np.array(col,float),(len(v),1))
    a=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])
    if (np.einsum("ij,ij->i",a,n[t[:,0]])).mean()<0: t=t[:,::-1]
    return v,n,c,t,np.full(len(t),M[mat])
def tube(P,r,col,mat,k=8,close=True):
    P=np.asarray(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)
    up=np.array([0,0,1.]); A=np.cross(T,up); A/=np.linalg.norm(A,axis=1,keepdims=True)+1e-9; B=np.cross(T,A)
    th=np.arange(k)/k*2*np.pi; n=(A[:,None]*np.cos(th)[None,:,None]+B[:,None]*np.sin(th)[None,:,None]); rr=np.broadcast_to(r,len(P))[:,None,None]
    v=(P[:,None]+n*rr).reshape(-1,3); n=n.reshape(-1,3); i=np.arange(len(P)-1)[:,None]*k; j=np.arange(k)[None]; a=i+j; b=i+(j+1)%k
    t=np.concatenate([np.stack([a,b,a+k],-1).reshape(-1,3),np.stack([b,b+k,a+k],-1).reshape(-1,3)])
    return v,n,np.tile(np.array(col,float),(len(v),1)),t,np.full(len(t),M[mat])
def join(ps):
    o=0; V,N,C,T,m=[],[],[],[],[]
    for v,n,c,t,q in ps: V.append(v);N.append(n);C.append(c);T.append(t+o);m.append(q);o+=len(v)
    return [np.concatenate(a) for a in (V,N,C,T,m)]
def xf(p,s=1,t=(0,0,0),rz=0,rx=0,ry=0):
    v,n,c,f,m=p; cz,sz=np.cos(rz),np.sin(rz);cx,sx=np.cos(rx),np.sin(rx);cy,sy=np.cos(ry),np.sin(ry)
    Q=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
    return (v*s)@Q.T+np.array(t),n@Q.T,c,f,m
C3=lambda *a:np.array(a,float)
def lerp(a,b,t): return a[None]*(1-t[:,None])+b[None]*t[:,None]
# ------------------------------------------------------------------ people
WOOD=(.80,.58,.36)
def doll(hair=None,crown=False,h=.012):
    body=lambda x,y,z:np.maximum(np.minimum(rcone(x,y,z-.10,.235,.135,.42),cyl(x,y,z-.05,.245,.05,.03)),-z)
    head=lambda x,y,z:L(x,y,z-.80)-.205
    P=[mc(body,(-.27,-.27,0),(.27,.27,.7),h,"tint")]
    def hc(x,y,z):
        c=np.tile(C3(*WOOD),(len(x),1)); bl=np.exp(-((np.abs(x)-.105)**2+(z-.765)**2)/.0016)*(y<0); return lerp(C3(*WOOD),C3(.85,.33,.24),bl*.6)
    P.append(mc(head,(-.21,-.21,.59),(.21,.21,1.01),h,"wood",hc))
    for s in(-1,1): P.append(mc(lambda x,y,z:L(x,(y)*1,z*.8)-.028,(-.03,-.03,-.035),(.03,.03,.035),.006,"black")); P[-1]=xf(P[-1],1,(s*.072,-.192,.82))
    if hair:
        col,kind=hair
        def hs(x,y,z):
            Z=z-.80; sh=L(x,y,Z)-.228-.004*vn(x,y,z,60,3)
            if kind=="bun": f=np.maximum(sh,-(y*.80+Z*.62+.012)); f=smin(f,L(x,y-.05,Z-.27)-.10,.03)
            elif kind=="cap": f=np.maximum(sh-.006,-(Z-.105+y*.10)); f=np.minimum(f,np.maximum(L(x,(y+.17)*.95)-.165,np.maximum(np.abs(Z-.13-.12*(y+.2))-.013,y+.10)))
            else: b=np.maximum(L(x,y-.01,np.maximum(Z,0)+np.minimum(Z+.17,0)*(Z<-.17))-.243,-(Z+.215)); f=np.maximum(b,-np.maximum(y+.03,np.maximum(np.abs(x)-.165,Z-.085)))
            return f
        P.append(mc(hs,(-.33,-.34,.55),(.33,.33,1.2),.008,"stain",col))
    if crown:
        def cr(x,y,z): q=L(x,y);a=np.arctan2(y,x);top=1.07+.05*np.cos(a*6);return np.maximum(np.abs(q-.15)-.012,np.maximum(.955-z,z-top))
        P.append(mc(cr,(-.18,-.18,.94),(.18,.18,1.14),.006,"brass"))
    return join(P)
# ------------------------------------------------------------------ dishes, all about radius 0.8
def plate(r=.95,col=(.93,.91,.87)):
    def f(x,y,z):
        q=L(x,y); s=.045+.085*np.clip((q-r*.62)/(r*.38),0,1)**1.6; d=np.maximum(np.abs(z-s)-.022,q-r); return np.minimum(d,np.maximum(np.abs(z-.025)-.025,np.abs(q-r*.5)-.04))
    return mc(f,(-r,-r,0),(r,r,.17),.014,"ceramic",col)
def pizza():
    ang=lambda x,y:np.arctan2(y,x)
    def gap(x,y): # six cuts
        a=ang(x,y); q=L(x,y); k=np.round((a)/(np.pi/3))*(np.pi/3); return np.abs(np.sin(a-k))*q
    pep=[(.42*np.cos(a)*s,.42*np.sin(a)*s) for a,s in zip(np.pi/6+np.arange(6)*np.pi/3,(1,1.15,.95,1.1,1,1.12))]+[(.2*np.cos(a),.2*np.sin(a)) for a in (.5,2.6,4.7)]
    base=lambda x,y,z:np.maximum(smin(cyl(x,y,z-.15,.74,.045,.03),L(L(x,y)-.74,z-.185)-.078-.012*vn(x,y,z,14,1),.05),.012-gap(x,y))
    def bc(x,y,z):
        t=np.clip(.5+.5*vn(x,y,z,11,2)+.3*(z>.2),0,1); c=lerp(C3(.86,.56,.24),C3(.60,.27,.09),t*.75); return c
    ch=lambda x,y,z:np.maximum(cyl(x,y,z-.195-.012*vn(x,y,z*0,17,4),.665+.02*vn(x,y,z*0,9,5),.028,.02),.016-gap(x,y))
    def cc(x,y,z):
        t=np.clip(.45+.6*vn(x,y,z,15,6),0,1); c=lerp(C3(.96,.72,.27),C3(.92,.42,.12),t); s=np.clip((vn(x,y,z,34,8)-.62)*4,0,1); c=c*(1-s[:,None])+C3(.50,.20,.07)*s[:,None]
        e=np.clip((L(x,y)-.60)/.05,0,1); return c*(1-e[:,None])+C3(.72,.12,.05)*e[:,None]
    P=[plate(),mc(base,(-.86,-.86,.1),(.86,.86,.28),.012,"food",bc),mc(ch,(-.7,-.7,.15),(.7,.7,.25),.010,"wet",cc)]
    for i,(a,b) in enumerate(pep):
        def pf(x,y,z,a=a,b=b): u,v=x-a,y-b; q=L(u,v); return np.maximum(np.maximum(np.abs(z-.222-.9*q**2*.6)-.013,q-.105),.016-gap(x,y))
        def pc(x,y,z,a=a,b=b): q=L(x-a,y-b); t=np.clip((q-.08)/.02,0,1)*.6+.4*np.clip(vn(x,y,z,60,11+i),0,1); return lerp(C3(.72,.13,.06),C3(.40,.05,.03),t)
        P.append(mc(pf,(a-.12,b-.12,.19),(a+.12,b+.12,.26),.008,"wet",pc))
    for i,(a,b,t) in enumerate([(.1,.33,.4),(-.3,-.05,2.2),(.22,-.32,4.0),(-.12,-.55,1.1),(.55,.1,3)]):
        c,s=np.cos(t),np.sin(t)
        def lf(x,y,z): u=(x-a)*c+(y-b)*s;v=-(x-a)*s+(y-b)*c; w=.052*np.sqrt(np.clip(1-(u/.11)**2,0,1)); return np.maximum(np.maximum(np.abs(z-.245-.9*v*v*4+.5*u*u)-.006,np.abs(v)-w),np.abs(u)-.11)
        P.append(mc(lf,(a-.12,b-.12,.21),(a+.12,b+.12,.29),.006,"wet",lambda x,y,z:np.tile(C3(.10,.30,.06),(len(x),1))))
    return join(P)
def sushi():
    P=[]; W=lambda x,y,z:lerp(C3(.33,.17,.08),C3(.24,.11,.05),np.clip(.5+.5*np.sin(y*60+vn(x,y,z,3,1)*6),0,1))
    P.append(mc(lambda x,y,z:np.minimum(box(x,y,z-.14,.95,.62,.035,.02),np.minimum(box(x-.6,y,z-.055,.06,.5,.055),box(x+.6,y,z-.055,.06,.5,.055))),(-.96,-.63,0),(.96,.63,.18),.014,"stain",W))
    g=np.random.default_rng(3)
    def rice(cx,cy,a,b,c,z0):
        def f(x,y,z): X,Y,Z=x-cx,y-cy,z-z0; d=box(X,Y,Z,a,b,c,.085); return d-.013*np.abs(np.sin(X*47+1.3*np.sin(Z*31))*np.sin(Y*43+1.1*np.sin(X*29))*np.sin(Z*45+1.7*np.sin(Y*37)))**.7
        return mc(f,(cx-a-.03,cy-b-.03,z0-c-.03),(cx+a+.03,cy+b+.03,z0+c+.03),.008,"food",(.93,.90,.84))
    for i,(cx,col1,col2,sp) in enumerate([(-.60,(.98,.36,.14),(1.,.72,.52),1),(-.20,(.80,.06,.06),(.62,.03,.04),0),(.20,(.98,.36,.14),(1.,.72,.52),1)]):
        P.append(rice(cx,-.02,.135,.34,.10,.275))
        def f(x,y,z,cx=cx): X=x-cx;Y=y+.02; zz=.398-.9*X*X*1.6-.55*np.maximum(np.abs(Y)-.2,0)**1.5*1.9; return np.maximum(np.maximum(np.abs(z-zz)-.034,np.abs(X)-.165),np.abs(Y)-.425)*.8
        def c(x,y,z,cx=cx): s=np.sin(((x-cx)*.55+(y))*44+.8*np.sin((x-cx)*14)); t=np.clip((s-.55)*4,0,1)*(1 if sp else .35); return lerp(C3(*col1),C3(*col2),t)
        P.append(mc(f,(cx-.18,-.46,.2),(cx+.18,.42,.45),.009,"wet",c))
    for (cx,cy,co) in [(.63,-.29,(.95,.40,.14)),(.63,.05,(.30,.52,.14)),(.63,.39,(.95,.40,.14))]:
        P.append(mc(lambda x,y,z:np.maximum(np.abs(L(x-cx,y-cy)-.158)-.010,np.abs(z-.275)-.105),(cx-.18,cy-.18,.16),(cx+.18,cy+.18,.39),.008,"stain",(.025,.045,.03)))
        P.append(rice(cx,cy,.150,.150,.098,.275))
        P[-1]=mc(lambda x,y,z:cyl(x-cx,y-cy,z-.275,.149,.108,.02)-.012*np.abs(np.sin(x*47+1.3*np.sin(z*31))*np.sin(y*43+1.1*np.sin(x*29)))**.7,(cx-.17,cy-.17,.16),(cx+.17,cy+.17,.41),.008,"food",(.93,.90,.84))
        P.append(mc(lambda x,y,z:box(x-cx,y-cy,z-.33,.055,.055,.07,.02),(cx-.07,cy-.07,.25),(cx+.07,cy+.07,.41),.008,"wet",co))
    return join(P)
def taco():
    P=[plate(col=(.24,.42,.42))]
    def shell(x,Y,Z): # half disc folded along x: Y across, Z up
        q=np.sqrt(Y*Y+(np.minimum(Z-.16,0))**2); prof=np.where(Z<.16,L(Y,Z-.16)-.16,(np.abs(Y)-.16-.16*(Z-.16))*.98); r=L(x,(Z-.02)*1.02)-.60-.012*vn(x,Y,Z,14,2)
        return np.maximum(np.maximum(np.abs(prof)-.016,r),-Z-.02)
    g=np.random.default_rng(5)
    one=[mc(shell,(-.62,-.32,0),(.62,.32,.62),.011,"food",lambda x,y,z:lerp(C3(.93,.62,.20),C3(.66,.32,.08),np.clip(.35+.55*vn(x,y,z,20,3)+.4*vn(x,y,z,55,4),0,1)))]
    def lumps(n,col,z0,r,mat,sq=1.,seed=0,amp=.03):
        g=np.random.default_rng(seed); c=[]
        while len(c)<n:
            x=g.uniform(-.5,.5); zt=z0+g.uniform(-.03,.05); lim=np.sqrt(max(0,.60**2-x*x))
            c.append((x,g.uniform(-.13,.13),min(zt,lim+.02) if lim>.15 else .2,r*g.uniform(.7,1.2)))
        def f(x,y,z):
            d=np.full(x.shape,9.,np.float32)
            for a,b,e,q in c: d=np.minimum(d,np.sqrt((x-a)**2+(y-b)**2+((z-e)*sq)**2)-q)
            return d+amp*vn(x,y,z,35,seed+1)*r*4
        return mc(f,(-.62,-.27,.05),(.62,.27,.80),.011,mat,lambda x,y,z:lerp(C3(*col[0]),C3(*col[1]),np.clip(.5+.6*vn(x,y,z,25,seed),0,1)))
    one+=[lumps(34,((.30,.12,.05),(.18,.07,.03)),.38,.085,"wet",1,1),lumps(30,((.36,.60,.12),(.18,.42,.06)),.53,.072,"wet",1.7,2,.12),lumps(15,((.85,.10,.05),(.70,.05,.03)),.60,.052,"wet",1,3,.0),lumps(16,((1.,.70,.12),(.95,.58,.08)),.61,.034,"food",1,4,0)]
    one=join(one); P.append(xf(one,1,(.04,-.29,.06),rz=.10,rx=.16)); P.append(xf(one,1,(-.04,.30,.06),rz=np.pi+.06,rx=-.10))
    P.append(mc(lambda x,y,z:np.maximum(L(x-.66,y+.52,z-.17)-.13,-(x-.66)*.5-(z-.2)*.0-.03),(.5,-.66,.04),(.8,-.38,.31),.008,"wet",lambda x,y,z:lerp(C3(.28,.55,.08),C3(.72,.85,.35),(x<.605).astype(float))))
    return join(P)
def burger():
    P=[plate(col=(.86,.84,.80))]
    bun=lambda a,b:(lambda x,y,z:lerp(C3(*a),C3(*b),np.clip(.4+.5*vn(x,y,z,7,2),0,1)))
    P.append(mc(lambda x,y,z:cyl(x,y,z-.17,.60,.085,.07),(-.62,-.62,.07),(.62,.62,.27),.012,"food",bun((.80,.46,.16),(.70,.36,.11))))
    P.append(mc(lambda x,y,z:cyl(x,y,z-.33,.63,.075,.06)+.014*vn(x,y,z,28,5),(-.67,-.67,.23),(.67,.67,.43),.012,"wet",bun((.22,.09,.04),(.13,.05,.025))))
    P.append(mc(lambda x,y,z:np.maximum(np.maximum(np.abs(z-(.422-.28*np.maximum(L(x,y)-.60,0)*3.0))-.014,np.maximum(np.abs(x),np.abs(y))-.60),L(x,y)-.80)*.6,(-.62,-.62,.2),(.62,.62,.45),.010,"wet",(.99,.62,.07)))
    P.append(mc(lambda x,y,z:np.maximum(np.abs(z-.47-.040*np.sin(np.arctan2(y,x)*13)*np.clip((L(x,y)-.42)*4,0,1)-.02*np.sin(np.arctan2(y,x)*5))-.012,L(x,y)-.70-.03*np.sin(np.arctan2(y,x)*9))*.55,(-.75,-.75,.38),(.75,.75,.56),.010,"wet",bun((.36,.62,.12),(.22,.46,.06))))
    for a,b in((.28,.1),(-.27,.14),(.02,-.29)): P.append(mc(lambda x,y,z:cyl(x-a,y-b,z-.525,.30,.032,.02),(a-.31,b-.31,.48),(a+.31,b+.31,.57),.012,"wet",(.80,.09,.045)))
    top=lambda x,y,z:np.maximum(L(x,y,(z-.56)*1.42)-.62,-(z-.56))-.02
    P.append(mc(top,(-.66,-.66,.52),(.66,.66,1.03),.012,"gloss",lambda x,y,z:lerp(C3(.86,.52,.19),C3(.62,.25,.06),np.clip((z-.6)*2.6+.18*vn(x,y,z,6,3),0,1))))
    g=np.random.default_rng(2); see=mc(lambda x,y,z:L(x*1.0,y*1.7,z*2.4)-.034,(-.035,-.022,-.015),(.035,.022,.015),.006,"food",(.95,.86,.66))
    for i in range(75):
        u=g.uniform(.45,1); a=g.uniform(0,6.283); q=np.sqrt(1-u*u); n=np.array([q*np.cos(a),q*np.sin(a),u]); p=np.array([n[0]*.64,n[1]*.64,.56+n[2]*.64/1.42+.012]); 
        P.append(xf(see,1,p,rz=a,ry=np.arctan2(q*1.0,u*1.42)))
    return join(P)
def noodles():
    P=[]
    def bowl(x,y,z): q=L(x,y); s=L(q,z-.80)-.80; return np.maximum(np.minimum(np.maximum(np.abs(s)-.025,z-.50),np.maximum(np.abs(q-.36)-.03,np.abs(z-.05)-.05)),-z)
    P.append(mc(bowl,(-.8,-.8,0),(.8,.8,.52),.012,"ceramic",lambda x,y,z:np.where(((z>.40)&(z<.445)&(L(x,y,z-.8)>.80))[:,None],C3(.75,.12,.06),C3(.10,.13,.20))))
    P.append(mc(lambda x,y,z:cyl(x,y,z-.35,.655,.02,.005),(-.68,-.68,.32),(.68,.68,.38),.014,"gloss",lambda x,y,z:lerp(C3(.55,.25,.06),C3(.72,.36,.09),np.clip(.5+.7*vn(x,y,z,12,2),0,1))))
    g=np.random.default_rng(4)
    for i in range(46):
        t=np.linspace(0,1,60); a0=g.uniform(0,6.28); r0=g.uniform(.12,.5); w=g.uniform(1.5,3.6)*g.choice([-1,1]); cx,cy=g.uniform(-.1,.1,2)
        a=a0+w*t; r=r0+.06*np.sin(t*9+a0); z=.375+.035*np.sin(t*11+i)+.05*g.random()*(1-r0)
        P.append(tube(np.stack([cx+r*np.cos(a),cy+r*np.sin(a),z+.0*t],1),.021,(.96,.78,.40),"wet"))
    for ex,ey,rz in((-.27,.20,.4),(-.06,.40,1.2)):
        eg=mc(lambda x,y,z:np.maximum(L(x,y*1.25,z)-.17,z),(-.17,-.15,-.17),(.17,.15,.01),.008,"wet",lambda x,y,z:np.where((L(x+.0,y*1.1)<.088)[:,None],C3(1.,.48,.06),C3(.97,.94,.88))); P.append(xf(eg,1,(ex,ey,.45),rz=rz,rx=.22,ry=.1))
    for i in range(3): P.append(mc(lambda x,y,z:box(x-.36+.03*i,(y-.38-.05*i)*.95+(z-.5)*.28,z-.56,.19,.010,.20,.006),(.05,.2,.33),(.62,.65,.80),.010,"stain",(.03,.06,.035)))
    on=mc(lambda x,y,z:np.maximum(np.abs(L(x,y)-.034)-.010,np.abs(z)-.014),(-.045,-.045,-.015),(.045,.045,.015),.006,"wet",(.36,.66,.16))
    for i in range(26): a,q=g.uniform(3.6,5.9),g.uniform(.1,.42); P.append(xf(on,1,(q*np.cos(a),q*np.sin(a),.455+.02*g.random()),rx=g.uniform(-.5,.5),ry=g.uniform(-.5,.5)))
    for s in(-1,1): P.append(tube([(-.95,-.55+s*.035,.62),(-.2,-.42+s*.03,.535),(.95,-.22+s*.045,.50)],np.array([.026,.022,.016]),(.42,.10,.05),"stain",10))
    return join(P)
# ------------------------------------------------------------------ furniture
def rbox(a,b,c,rd,mat,h=None):  # half sizes, centred
    h=h or max(rd/2.2,.012); return mc(lambda x,y,z:box(x,y,z,a,b,c,rd),(-a,-b,-c),(a,b,c),h,mat)
def quad(a,b,mat):
    v=np.array([[-a,-b,0],[a,-b,0],[a,b,0],[-a,b,0]],float); return v,np.tile([0,0,1.],(4,1)),np.ones((4,3)),np.array([[0,1,2],[0,2,3]]),np.full(2,M[mat])
def tile():   # 1.5 x 1.0 x .3 block with a printed top
    b=rbox(.75,.5,.17,.045,"stain",.02); b[2][:]=(.70,.40,.155); q=quad(.72,.47,"tex"); return join([b,xf(q,1,(0,0,.1705))])
def tray():
    f=lambda x,y,z:np.maximum(box(x,y,z-.16,3.42,.80,.16,.05),-np.maximum(box(x,y,z-.26,3.14,.545,.19,.02),.05-z)); return mc(f,(-3.45,-.82,0),(3.45,.82,.34),.025,"stain",(.30,.15,.075))
def ped(): return mc(lambda x,y,z:np.minimum(cyl(x,y,z+.5,.98,.5,.04),cyl(x,y,z+.07,1.03,.05,.03)),(-1.05,-1.05,-1),(1.05,1.05,0),.022,"wood")
def ballotbox():
    f=lambda x,y,z:np.maximum(np.minimum(box(x,y,z-.25,.30,.24,.25,.025),box(x,y,z-.515,.33,.27,.025,.015)),-box(x,y,z-.54,.13,.022,.06,.005)); a=mc(f,(-.34,-.28,0),(.34,.28,.55),.011,"tint")
    p=mc(lambda x,y,z:box(x,y,z-.56,.105,.006,.10,.004),(-.11,-.01,.45),(.11,.01,.67),.006,"ceramic",(.95,.93,.88)); return join([a,p])
def ring(): return mc(lambda x,y,z:np.maximum(np.abs(L(x,y)-1)-.045,np.abs(z-.006)-.006),(-1.05,-1.05,0),(1.05,1.05,.013),.012,"glow")
def disc():
    a=np.arange(96)/96*2*np.pi; v=np.concatenate([[[0,0,0]],np.stack([np.cos(a),np.sin(a),a*0],1)]); i=np.arange(96); t=np.stack([0*i,1+i,1+(i+1)%96],1); return v,np.tile([0,0,1.],(97,1)),np.ones((97,3)),t,np.full(96,M["glow"])
def bulb(): return mc(lambda x,y,z:L(x,y,z)-1,(-1,-1,-1),(1,1,1),.12,"glow")
ALL=dict(ana=lambda:doll(((.16,.075,.035),"bun")),ben=lambda:doll(((.10,.18,.32),"cap")),cleo=lambda:doll(((.62,.25,.07),"bob")),doll=lambda:doll(h=.02),king=lambda:doll(crown=True),
 pizza=pizza,sushi=sushi,taco=taco,burger=burger,noodles=noodles,tile=tile,tray=tray,ped=ped,ballotbox=ballotbox,ring=ring,disc=disc,bulb=bulb,
 floor=lambda:quad(400,400,"table"),plain=lambda:quad(400,400,"stone"),step=lambda:rbox(.5,.5,.25,.022,"stone",.02),block=lambda:rbox(.5,.5,.5,.03,"wood",.02),glowbox=lambda:quad(.5,.5,"glow"))
if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True)
    from multiprocessing import Pool
    def go(k):
        v,n,c,f,m=ALL[k](); np.savez(f"{OUT}/{k}.npz",v=v.astype("f4"),n=n.astype("f4"),c=c.astype("f4"),f=f.astype("u4"),m=m.astype("i4")); return k,len(f)
    with Pool(4) as p:
        for r in p.imap_unordered(go,sys.argv[1:] or list(ALL)): print(*r,flush=True)
