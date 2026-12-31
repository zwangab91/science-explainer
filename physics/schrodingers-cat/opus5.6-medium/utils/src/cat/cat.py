# Builds the cat: signed-distance sculpt -> mesh -> groomed fur blades. Two poses share one head.
import numpy as np,sys,json
from skimage.measure import marching_cubes
A=lambda *p:np.array(p,float)
def L(v):return np.sqrt((v**2).sum(-1))
def ell(p,c,r):
    q=p-A(*c);r=A(*r);k0=L(q/r);k1=L(q/r**2);return k0*(k0-1)/np.maximum(k1,1e-9)
def cone(p,a,b,ra,rb):
    a=A(*a);b=A(*b);ab=b-a;t=np.clip(((p-a)@ab)/(ab@ab),0,1);return L(p-a-t[...,None]*ab)-(ra+(rb-ra)*t)
def su(a,b,k=.04):
    h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*h*k/6
def ss(a,b,k):return -su(-a,b,k)
def chain(p,pts,rs):
    d=None
    for i in range(len(pts)-1):
        e=cone(p,pts[i],pts[i+1],rs[i],rs[i+1]);d=e if d is None else su(d,e,.015)
    return d
def curve(ctrl,n):
    from scipy.interpolate import CubicSpline
    c=np.array(ctrl);t=np.r_[0,np.cumsum(np.sqrt((np.diff(c,axis=0)**2).sum(1)))];return CubicSpline(t,c)(np.linspace(0,t[-1],n))
TAILS=curve([(0,.09,-.34),(.13,.055,-.42),(.29,.045,-.30),(.345,.042,-.08),(.30,.04,.12),(.19,.04,.27),(.06,.04,.34)],26)
def sit(p):
    d=ell(p,(0,.21,-.17),(.185,.21,.225))
    d=su(d,cone(p,(0,.27,-.13),(0,.55,.02),.175,.125),.10)
    d=su(d,ell(p,(0,.47,.06),(.118,.17,.105)),.07)
    d=su(d,cone(p,(0,.56,.04),(0,.73,.085),.108,.088),.07)
    for s in(1,-1):
        d=su(d,ell(p,(s*.145,.155,-.06),(.08,.15,.175)),.045)
        d=su(d,cone(p,(s*.15,.036,.0),(s*.158,.034,.145),.036,.034),.03)
        d=su(d,ell(p,(s*.16,.032,.165),(.043,.032,.05)),.02)
        d=su(d,cone(p,(s*.072,.44,.07),(s*.062,.2,.125),.062,.043),.05)
        d=su(d,cone(p,(s*.062,.2,.125),(s*.06,.05,.13),.043,.034),.02)
        d=su(d,ell(p,(s*.06,.032,.158),(.042,.032,.056)),.02)
        for o in(-.02,0,.02):
            for cx,cz in((s*.06,.213),(s*.16,.215)):d=ss(d,cone(p,(cx+o*.7+.0*s,.03,cz-.02),(cx+o*.7,.045,cz+.02),.0035,.0035),.006) if o else d
    d=su(d,chain(p,TAILS,np.linspace(.042,.03,26)),.03);return d
TAILL=curve([(.40,.075,-.05),(.50,.045,-.04),(.585,.036,.05),(.60,.035,.17),(.53,.034,.27)],20)
def lie(p):
    # lying on its left flank: spine toward -z, legs toward +z, head at -x
    d=cone(p,(-.17,.115,0),(.13,.12,-.01),.115,.118)
    d=su(d,ell(p,(.25,.125,-.01),(.17,.122,.125)),.08)
    d=su(d,ell(p,(-.2,.115,.02),(.15,.112,.11)),.07)
    d=su(d,cone(p,(-.26,.11,.01),(-.42,.10,.035),.095,.085),.07)
    for s,y0,y1,dx in((1,.15,.10,0),(-1,.06,.036,.05)):
        d=su(d,cone(p,(-.24,y0,.06),(-.27+dx,y1,.2),.055,.04),.05)
        d=su(d,cone(p,(-.27+dx,y1,.2),(-.30+dx*1.6,max(.034,y1-.045),.37),.04,.031),.02)
        d=su(d,ell(p,(-.302+dx*1.6,max(.032,y1-.048),.40),(.036,.031,.052)),.02)
        d=su(d,ell(p,(.28-dx,y0*.95,.08),(.10,.06,.13)),.05)
        d=su(d,cone(p,(.25-dx,y1,.2),(.36-dx,max(.036,y1-.03),.30),.05,.034),.03)
        d=su(d,cone(p,(.36-dx,max(.036,y1-.03),.30),(.33-dx,max(.034,y1-.05),.42),.034,.031),.02)
        d=su(d,ell(p,(.326-dx,max(.032,y1-.052),.45),(.036,.031,.055)),.02)
    d=su(d,chain(p,TAILL,np.linspace(.042,.028,20)),.03);return np.maximum(d,-(p[...,1]-.001))
EYE=(.0535,.012,.0905);ER=.0315
def head(p):
    q=p.copy();q[...,0]=np.abs(q[...,0])
    d=ell(q,(0,.012,-.01),(.118,.104,.112))
    d=su(d,ell(q,(.064,-.036,.035),(.066,.054,.064)),.045)
    d=su(d,cone(q,(0,.03,.075),(0,-.022,.122),.036,.018),.035)
    d=su(d,ell(q,(.024,-.047,.108),(.032,.026,.03)),.018)
    d=su(d,ell(q,(0,-.076,.088),(.03,.02,.03)),.02)
    d=ss(d,cone(q,(0,-.043,.142),(0,-.056,.140),.0025,.0025),.006)
    d=ss(d,chain(q,[(0,-.057,.141),(.02,-.067,.128),(.043,-.062,.108)],[.0028,.0028,.002]),.007)
    d=ss(d,ell(q,(EYE[0],EYE[1],EYE[2]+.022),(.031,.025,.03)),.016)
    # ears
    e=q-A(.066,.078,-.012);c,s_=np.cos(.33),np.sin(.33);e=np.stack([c*e[...,0]-s_*e[...,1],s_*e[...,0]+c*e[...,1],e[...,2]],-1)
    e2=e*A(1,1,2.0);o=cone(e2,(0,-.01,0),(.004,.110,-.012),.049,.007)/1.6
    i=cone(e2-A(0,0,.034),(0,.0,0),(.004,.094,-.008),.040,.003)/1.6
    d=su(d,ss(o,i,.008),.022);return d
def mesh(f,lo,hi,h):
    ax=[np.arange(a,b+h,h) for a,b in zip(lo,hi)];P=np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype(np.float32);D=np.concatenate([f(P[i:i+16].astype(float)) for i in range(0,len(P),16)])
    v,fc,_,_=marching_cubes(D,0,spacing=(h,)*3);v+=np.array(lo);e=.0015
    n=np.stack([f(v+A(*(e*np.eye(3)[i])))-f(v-A(*(e*np.eye(3)[i]))) for i in range(3)],-1);n/=L(n)[:,None]+1e-9
    a,b,c=v[fc[:,0]],v[fc[:,1]],v[fc[:,2]]
    if (np.cross(b-a,c-a)*n[fc[:,0]]).sum()<0:fc=fc[:,::-1]
    return v,n,fc
def ns(p,s=0):
    i=np.floor(p).astype(int);f=p-i;f=f*f*(3-2*f);r=0
    for dx in(0,1):
        for dy in(0,1):
            for dz in(0,1):
                q=np.sin((i[...,0]+dx)*127.1+(i[...,1]+dy)*311.7+(i[...,2]+dz)*74.7+s)*43758.5453;q-=np.floor(q)
                r=r+q*np.where(dx,f[...,0],1-f[...,0])*np.where(dy,f[...,1],1-f[...,1])*np.where(dz,f[...,2],1-f[...,2])
    return r
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mix=lambda a,b,t:a*(1-t[...,None])+b*t[...,None]
OR=A(.60,.235,.062);DK=A(.33,.095,.022);WH=A(.62,.56,.47);PK=A(.62,.27,.22)
def color(part,p,n):
    N=ns(p*9,1)-.5
    if part=='head':
        x=np.abs(p[...,0]);y,z=p[...,1],p[...,2];s=.5+.5*np.sin(x*150+N*3+1.2);t=sm(.55,.8,s)*sm(.045,.075,y)*sm(-.1,.02,z)
        c=.5+.5*np.sin((y+x*.35)*120+N*3);t=np.maximum(t,sm(.6,.85,c)*sm(.07,.095,x)*(1-sm(.03,.06,y)))
        col=mix(OR,DK,t*.85);w=np.maximum(sm(-.028,-.05,y),sm(.032,.014,x)*sm(.05,.0,y)*sm(.05,.1,z)*.8)*sm(.0,.05,z);w=np.maximum(w,sm(-.05,-.075,y)*.9);col=mix(col,WH,w)
        ey=L((np.stack([x,y,z],-1)-A(EYE[0],EYE[1],EYE[2]+.012))/A(1.12,1,1));col=mix(col,WH*.95,sm(.047,.036,ey)*.55);col=mix(col,A(.05,.025,.015),sm(.0335,.0285,ey))
        ear=sm(.115,.13,y)*0;fr=(n[...,2]>.25)&(y>.112)&(x>.06);col=np.where(fr[...,None],PK*.9+N[...,None]*.1,col);return col
    if part=='sit':
        x,y,z=p[...,0],p[...,1],p[...,2];s=.5+.5*np.sin((y*.75-z*.65)*62+N*5+np.abs(x)*8);t=sm(.52,.8,s)
        w=sm(.075,.03,np.abs(x)+N*.03)*sm(.0,.5,n[...,2])*sm(.22,.3,y)*sm(-.02,.06,z);w=np.maximum(w,sm(.10,.06,y+N*.03)*sm(.03,.07,z)*(np.abs(x)<.21))
        tl=np.min(L(p[:,None]-TAILS[None]),1)<.07;ti=np.argmin(L(p[:,None]-TAILS[None]),1)/25
        tt=sm(.5,.75,.5+.5*np.sin(ti*42));tail=tl&(ti>.12)&(y<.12)
        t=np.where(tail,tt,t);w=np.where(tail,0,w)
        return mix(mix(OR,DK,t*.85),WH,w)
    x,y,z=p[...,0],p[...,1],p[...,2];s=.5+.5*np.sin((x+z*.25)*62+N*5);t=sm(.52,.8,s)*sm(.3,.12,z+0*x)
    ti=np.argmin(L(p[:,None]-TAILL[None]),1)/19;tail=(np.min(L(p[:,None]-TAILL[None]),1)<.07)&(x>.45);t=np.where(tail,sm(.5,.75,.5+.5*np.sin(ti*32)),t)
    w=np.maximum(sm(.36,.40,z),sm(.07,.12,z)*sm(-.16,-.24,x)*sm(.2,.16,z)*.9);return mix(mix(OR,DK,t*.85),WH,np.where(tail,0,w))
def groom(part,p,n):
    if part=='head':
        x=np.abs(p[...,0]);d=p-A(0,-.02,.15);l=.021+.016*sm(.04,-.06,p[...,2])+.010*sm(-.03,-.07,p[...,1]);l*=sm(.02,.10,L((p-A(0,-.035,.13))))*.8+.22
        ear=p[...,1]>.112;d=np.where(ear[...,None],A(0,1,-.2)+np.sign(p[...,:1])*A(.35,0,0),d);l=np.where(ear,.011,l)
        ey=L(np.stack([x,p[...,1],p[...,2]],-1)-A(EYE[0],EYE[1],EYE[2]+.012));l*=sm(.026,.05,ey)
        ns_=L(p-A(0,-.024,.137));l*=sm(.012,.026,ns_);return d,l
    if part=='sit':
        d=np.broadcast_to(A(0,-1,-.25),p.shape).copy();l=.038+.022*sm(.3,.55,p[...,1])*sm(0,.6,n[...,2])
        ti=np.argmin(L(p[:,None]-TAILS[None]),1);tl=(np.min(L(p[:,None]-TAILS[None]),1)<.055)&(p[...,1]<.12)&(ti>3);tan=np.gradient(TAILS,axis=0);d=np.where(tl[:,None],tan[ti]/L(tan[ti])[:,None],d)
        l*=.32+.68*sm(.05,.16,p[...,1]);l=np.where(tl,.036,l);return d,l
    d=np.broadcast_to(A(1,-.15,.25),p.shape).copy();l=np.full(len(p),.04);ti=np.argmin(L(p[:,None]-TAILL[None]),1);tl=(np.min(L(p[:,None]-TAILL[None]),1)<.055)&(p[...,0]>.45);tan=np.gradient(TAILL,axis=0);d=np.where(tl[:,None],tan[ti]/L(tan[ti])[:,None],d)
    leg=sm(.14,.3,p[...,2]);d=mix(d,A(0,-.1,1),np.where(tl,0,leg));l*=1-.68*np.where(tl,.1,leg);return d,l
rng=np.random.default_rng(2);meta={}
def out(part,f,lo,hi,h,N):
    v,n,fc=mesh(f,lo,hi,h);c=np.concatenate([color(part,v[i:i+20000],n[i:i+20000]) for i in range(0,len(v),20000)])
    a,b,d=v[fc[:,0]],v[fc[:,1]],v[fc[:,2]];ar=L(np.cross(b-a,d-a));fi=rng.choice(len(fc),N,p=ar/ar.sum());r1=np.sqrt(rng.random(N))[:,None];r2=rng.random(N)[:,None]
    P=(1-r1)*a[fi]+r1*(1-r2)*b[fi]+r1*r2*d[fi];nn=(1-r1)*n[fc[fi,0]]+r1*(1-r2)*n[fc[fi,1]]+r1*r2*n[fc[fi,2]];nn/=L(nn)[:,None]
    C=np.concatenate([color(part,P[i:i+20000],nn[i:i+20000]) for i in range(0,N,20000)]);G,l=groom(part,P,nn);k=l>.003;P,nn,C,G,l=P[k],nn[k],C[k],G[k],l[k]
    M=len(P);G=G-(G*nn).sum(1,keepdims=True)*nn;G/=L(G)[:,None]+1e-6;cl=np.stack([ns(P*28,i*3.3) for i in range(3)],-1)-.5
    G=G+cl*.9+rng.normal(0,.13,(M,3));G-=(G*nn).sum(1,keepdims=True)*nn;G/=L(G)[:,None]+1e-6;l=l*rng.uniform(.65,1.15,M);C=C*rng.uniform(.75,1.25,(M,1))
    side=np.cross(nn,G);w=.0017*(.6+.4*(l/.04))[:,None]
    rt=P-nn*.002;md=P+(nn*.42+G*.5)*l[:,None]*.6;tp=P+(nn*.42*.9+G*1.0-A(0,1,0)*.12)*l[:,None]
    V=np.stack([rt-side*w,rt+side*w,md-side*w*.8,md+side*w*.8,tp],1);NN=nn[:,None]*.85+G[:,None]*np.array([-.1,-.1,.15,.15,.4])[None,:,None];NN/=L(NN)[...,None]
    CC=C[:,None]*np.array([.38,.38,.85,.85,1.25])[None,:,None]
    if part=='lie':V[...,1]=np.maximum(V[...,1],.002)
    np.concatenate([V.reshape(-1,3).astype('<f4').ravel()]).tofile(f'../web/a/{part}_fp.bin');(np.clip(NN.reshape(-1,3),-1,1)*127).astype('i1').tofile(f'../web/a/{part}_fn.bin');(np.sqrt(np.clip(CC.reshape(-1,3),0,1))*255).astype('u1').tofile(f'../web/a/{part}_fc.bin')
    v.astype('<f4').tofile(f'../web/a/{part}_p.bin');n.astype('<f4').tofile(f'../web/a/{part}_n.bin');(c*.55).astype('<f4').tofile(f'../web/a/{part}_c.bin');fc.astype('<u4').tofile(f'../web/a/{part}_i.bin')
    print(part,len(v),len(fc),M,v.min(0),v.max(0))
J={'sit':(sit,(-.27,-.01,-.5),(.42,.86,.42),.0075,90000),'lie':(lie,(-.56,-.01,-.2),(.88,.3,.54),.0075,80000),'head':(head,(-.16,-.12,-.14),(.16,.23,.17),.0032,60000)}
out(sys.argv[1],*J[sys.argv[1]])
