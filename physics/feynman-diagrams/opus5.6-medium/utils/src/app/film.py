import sys
from sheets import *
from pro import proton,cu
from layout import draw,wig
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt, itertools
q0=lambda i:q(i,0)
INK=np.array([.010,.013,.036]);tR=(1.,.45,.38);tP=(1.,.80,.42);tE=(.50,.86,1.);GOLD=(1.,.80,.36)
cE=np.array([.16,.72,1.]);cP=np.array([1.,.50,.10]);cW=np.array([1.,1.,1.]);cO=np.array([1.,.30,.12])
D_=pickle.load(open('cache/diag5.pkl','rb'))
def cap(s,a,t,t0,t1,y=1026,sz=24,col=tG,x=960,anc='m'): text(s,x,y,sz,'i',col,a*win(t,t0,t1,.5,.4),anc)
# ---------------- timeline
A0=0;A2=q0('a2')-.3;A4=q0('a4')-.45;TI=q('a5',0,1)+.25;B0=q0('b1')-.7;B2b=q('b2',2)-.35;C0=q0('c1')-.8;D3=q0('d3')-.3;D4=q0('d4')-.5;E0=q0('e1')-.7;E3=q('e3',1)-.4;F0=q0('f1')-.5;F1b=q('f1',4)-.6;F3=q0('f3')-.5;F4=q0('f4')-.9;G0=q0('g1')-.8;H0=q0('h1')-.6;H2=q('h2',0)+2.0;H3=q0('h3')-.45;HW=q('h3',2)-.35
# ---------------- plates
PL=Pass('uniform sampler2D s;uniform vec2 c;uniform float z;uniform vec3 g;void main(){vec2 v=c+(uv-.5)/z;o=vec4(texture(s,v).rgb*g,0);}')
_P={}
def plate(n,u,v,z,g):
    if n not in _P:
        import os
        a=np.load(f'cache/{n}.npy');t=tex(a.shape[1],a.shape[0],4,'f2',a.tobytes());t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);_P[n]=t
    fb.use();add();PL(fb,s=_P[n],c=(u,1-v),z=float(z),g=tuple(np.broadcast_to(np.asarray(g,float),(3,))))
VHW=lambda z:1.0-np.where(z>1.2,.14*np.maximum(0,(z-1.2)/.84)**1.35,0)
class VCam(Cam):
    def __init__(s,pos,tgt,lens): super().__init__(pos,tgt,35,(0,0,1));s.f=lens/36*1920
CLO=VCam((3.85,-4.7,1.42),(3.42,-1,1.24),33)
def vpt(p,u,v,z):
    p=np.asarray(p,float);xy,_=CLO(np.stack([p[...,0],-VHW(p[...,1])-.004,p[...,1]],-1));return np.stack([960+(xy[...,0]/1920-u)*1920*z,540+(xy[...,1]/1080-v)*1080*z],-1)
def vwig(a,b,n,amp=.045):
    a=np.array(a,float);b=np.array(b,float);u=b-a;L=np.linalg.norm(u);u/=L;v=np.array([-u[1],u[0]]);s=np.linspace(0,1,40*n);return a+u*(s*L)[:,None]+v*(amp*np.sin(2*np.pi*n*s))[:,None]
Va,Vb=(2.55,1.42),(2.75,1.02);VEL=[((2.02,1.72),Va),(Va,(3.12,1.78)),((2.02,.72),Vb),(Vb,(3.3,.76))]
_a,_b,_c,_d=(3.75,1.30),(4.02,1.30),(4.42,1.30),(4.70,1.30);VEL2=[((3.42,1.66),_a),(_a,(3.42,.94)),(_d,(5.05,1.68)),((5.08,.98),_d)]
def van(t,shot,u,v,z,g=1.,red=1.,green=0.,hl=None):
    plate(f'van_{shot}_base',u,v,z,g)
    if red>0: plate(f'van_{shot}_red',u,v,z,g*red)
    if green>0: plate(f'van_{shot}_green',u,v,z,g*green)
def vlines(M,le,lp,ld,both=True):
    P=lambda p:vpt(p,*M);w=.015*CLO.f/3.9*M[2]
    if le>0:
        for a,b in VEL+(VEL2 if both else []): line(P(np.linspace(a,b,12)),cE*1.5*le,w*.75)
        th=np.linspace(0,2*np.pi,90)
        if both: line(P(np.stack([4.22+.2*np.cos(th),1.30+.2*np.sin(th)],-1)),cE*1.5*le,w*.75)
    if lp>0:
        for a,b,n,am in((Va,Vb,4,.045),)+(((_a,_b,3,.04),(_c,_d,3,.04)) if both else ()): line(P(vwig(a,b,n,am)),cP*2.0*lp,w*.75)
    if ld>0:
        dots(P(np.array([Va,Vb]+([_a,_b,_c,_d] if both else []))),w*2.6,[cW*1.6*ld],3);dots(P(np.array([Va,Vb]+([_a,_b,_c,_d] if both else []))),w*8,[cW*.5*ld])
# ---------------- A hook
def hook(t):
    if t<A4:
        k=(t-0)/(A4);fl=1+.03*np.sin(t*2.1)
        van(t,'wide',.5-.02*k,.52,1.03+.10*k,1.05,fl)
        text('Recreation',60,1036,22,'i',tG,win(t,1.6,A4-.5)*.9);return ss(0,1.3,t)*(1-ss(A4-.12,A4,t)*.0)
    k=(t-A4)/(B0-A4);d=1-.90*ss(TI-.2,TI+.8,t);z=1.03+.12*k;M=(.5-.03*k,.5,z);van(t,'close',*M,1.05*d,.8)
    h=ss(q('a5')+.35,q('a5')+1.2,t);vlines(M,0,h*(.9+.1*np.sin(t*3))*(1-ss(TI,TI+.6,t)),0)
    a=win(t,TI+.5,B0-.35,.8,.6);text('Feynman Diagrams',960,585,128,'cb',(1,.97,.92),a,'m')
    return 1-ss(B0-.5,B0,t)
# ---------------- B two electrons, many times
rg=np.random.default_rng(21);NE=5200
def moller(n):
    c=np.linspace(-np.cos(np.radians(24)),np.cos(np.radians(24)),4001);p=(3+c*c)**2/(1-c*c)**2;P=np.cumsum(p);P/=P[-1];return np.interp(rg.random(n),P,c)
_ct=moller(NE);_ct[0]=np.cos(np.radians(52));_ct[1]=np.cos(np.radians(104));_ph=rg.uniform(0,2*np.pi,NE);_ph[0]=.9;_ph[1]=-.35;_st=np.sqrt(1-_ct**2);DIR=np.stack([_ct,_st*np.cos(_ph),_st*np.sin(_ph)],-1)
def sphere(cam,g):
    for i in range(1,12):
        a=i*np.pi/12;th=np.linspace(0,2*np.pi,97);P=np.stack([np.full(97,np.cos(a)),np.sin(a)*np.cos(th),np.sin(a)*np.sin(th)],-1);xy,z=cam(P);fr=(P@cam.pos/np.linalg.norm(cam.pos))
        line(xy,np.array([.05,.10,.18])*g*np.where(fr>.0,1.,.4)[:,None],1.)
    for i in range(12):
        b=i*np.pi/12;th=np.linspace(0,2*np.pi,97);P=np.stack([np.cos(th),np.sin(th)*np.cos(b),np.sin(th)*np.sin(b)],-1);xy,z=cam(P);fr=(P@cam.pos/np.linalg.norm(cam.pos));line(xy,np.array([.05,.10,.18])*g*np.where(fr>.0,1.,.4)[:,None],1.)
def shot2(cam,s,d,g=1.,slow=True):
    """s: -1 (far) .. 0 (meeting) .. 1 (reaches the sphere)"""
    r=1.
    for sg in(-1,1):
        if s<0: p=np.array([sg*-s*1.75,0,0]);tr=np.linspace(min(1.75,-s*1.75+.5),-s*1.75,24);T=np.stack([sg*tr,0*tr,0*tr],-1)
        else: p=sg*d*s;tr=np.linspace(max(0,s-.5),s,24);T=sg*d*tr[:,None]
        xy,z=cam(T);line(xy,np.linspace(0,1,24)[:,None]**1.5*cE*1.3*g,2.6)
        xy,z=cam(p[None]);R=cam.px(z[0])*.040;dots(xy,R*2.6,[cE*.9*g]);dots(xy,R,[np.array([.6,1.3,1.6])*g],3);dots(xy,R*.6,[np.array([1.4,1.7,1.8])*g])
    m=np.exp(-(s/.13)**2)*g;xy,_=cam(np.zeros((1,3)));dots(xy,120,[np.array([.5,.55,.8])*m])
def beams(t):
    an=.62+.055*(t-B0);d=4.15-.2*ss(B0,B2b,t);cam=Cam((d*np.sin(an),1.25,d*np.cos(an)),(0,-.11,0),35);sphere(cam,ss(B0+.3,B0+2,t))
    t1=q('b1',1)+.1;t2=q('b1',2)+2.2;v=.62  # meeting times of the two slow pairs
    n0=q('b2')-.2;N=0
    for j,tm in enumerate((t1,t2)):
        s=(t-tm)*v
        if -1<s<1: shot2(cam,s,DIR[j],ss(-1,-.85,s))
        if s>=1:
            xy,_=cam(np.array([DIR[j],-DIR[j]]));e=np.exp(-(s-1)*5);dots(xy,26+60*e,[cE*(.5+1.5*e)]);dots(xy,7,[cW*1.5],3)
    if t>n0:
        x=(t-n0)/(B2b-n0);n=2+int((NE-2)*np.clip(x*1.04,0,1)**2.6);idx=np.arange(2,n);
        if n>2:
            ag=(n-idx)/max(60,n*.05);P=np.concatenate([DIR[idx],-DIR[idx]]);e=np.concatenate([np.exp(-ag)]*2);xy,z=cam(P);fr=P@cam.pos/np.linalg.norm(cam.pos)
            k=np.where(fr>0,1.,.35);col=(np.array([.10,.42,.62])*.62+e[:,None]*np.array([1.2,1.4,1.5]))*k[:,None];dots(xy,3.4+7*e,col)
        for j in range(5):
            sd=int((t*2.2+j*.2))*5+j;s=((t*2.2+j*.2)%1)*2-1;shot2(cam,s,DIR[(sd*37+11)%NE],.8*ss(n0,n0+.7,t)*ss(-1,-.7,s)*(1-ss(.8,1,s)))
        text(f'{n:,} pairs',960,1000,34,'im',(1,1,1),ss(n0+.6,n0+1.1,t),'m')
        cap('Directions drawn from the calculated odds. Beams enter along the axis; the narrowest swerves are left out',1,t,n0+1.4,B2b-.1,1050)
    a=ss(B0+.8,B0+1.4,t)*(1-ss(t1-.9,t1-.4,t))
    s=(t-t1)*v
    if -1<s<0:
        xy,_=cam(np.array([[1.75*s*-1,0,0],[1.75*s,0,0]]))
        for p in xy: text('electron',p[0],p[1]-44,26,'im',tE,ss(-1,-.8,s)*(1-ss(-.4,-.2,s)),'m')
    return min(ss(B0,B0+.8,t),1-ss(B2b-.4,B2b,t))
# ---------------- math textures
def mtx(s,sz,col=None):
    fig=plt.figure(figsize=(.1,.1),dpi=100);fig.patch.set_alpha(0);tx=fig.text(0,0,s,fontsize=sz,color='w');fig.canvas.draw();b=tx.get_window_extent();plt.close(fig)
    w,h=int(b.width)+24,int(b.height)+24;fig=plt.figure(figsize=(w/100,h/100),dpi=100);fig.patch.set_facecolor('k');fig.text(12/w,(12-0)/h,s,fontsize=sz,color='w',va='bottom');fig.canvas.draw();a=np.asarray(fig.canvas.buffer_rgba())[...,0].copy();plt.close(fig);return a
plt.rcParams['mathtext.fontset']='cm'
QM=[]
def mpiece(k,x,y,col,a,sc=1.):
    if a>.004: QM.append((k,x,y,col,a,sc))
MT={}
def mt(k):
    if k not in MT:
        a=mtx(*MS[k]);from PIL import ImageFilter
        sh=np.array(Image.fromarray(a).filter(ImageFilter.GaussianBlur(5)));t=ctx.texture((a.shape[1],a.shape[0]),2,np.stack([a,np.clip(sh*1.2,0,255).astype('u1')],-1).tobytes(),alignment=1);t.filter=(moderngl.LINEAR,)*2;MT[k]=t
    return MT[k]
MS=dict(o3=(r'$\bar{u}_3$',44),v1=(r'$(ie\gamma^{\mu})$',44),i1=(r'$u_1$',44),ph=(r'$\left(\frac{-i\,g_{\mu\nu}}{q^{2}}\right)$',44),o4=(r'$\bar{u}_4$',44),v2=(r'$(ie\gamma^{\nu})$',44),i2=(r'$u_2$',44))
FO=[('o3',cE),('v1',cW),('i1',cE),('ph',cP),('o4',cE),('v2',cW),('i2',cE)]
def fpos(y=925):
    W_=[mt(k).width-24 for k,_ in FO];g=16;x=960-(sum(W_)+g*(len(W_)-1))/2;o={}
    for (k,_),w in zip(FO,W_): o[k]=(x+w/2,y);x+=w+g
    return o
def mflush():
    out.use();add()
    for k,x,y,col,a,sc in QM:
        t=mt(k);w,h=t.width*sc/2,t.height*sc/2;x0,x1,y0,y1=x-w,x+w,y-h,y+h
        tb.write(np.array([x0,y0,0,0,x1,y0,1,0,x0,y1,0,1,x1,y1,1,1],'f4').tobytes());t.use(0);TP['s']=0;TP['c']=tuple(col)+(float(min(a,1)),);ta.render(moderngl.TRIANGLE_STRIP,4)
    QM.clear()
# ---------------- desk
U=.21/2.16
def sheetq(xy,yaw=0,z=.0006,id_=0,hi=1,glow=0,al=1,sc=1,tx=0,ty=0): return [xy[0],xy[1],z],[yaw,tx,ty,id_],[hi,glow,al,sc]
def pack(L): return tuple(np.array(a,'f4') for a in zip(*L))
STRAY=[sheetq((-.27,.13),.35,.0005,0,-1),sheetq((.29,.10),-.42,.0006,0,-1),sheetq((.10,.19),.12,.0004,0,-1),sheetq((-.12,-.19),-.15,.0004,0,-1)]
AL=[r'$T_{fi}=\sum_{n}\frac{\langle f|H|n\rangle\langle n|H|i\rangle}{E_i-E_n}+\langle f|V|i\rangle$',r'$H=-e\int d^{3}x\ \bar{\psi}\gamma^{\mu}\psi\,A_{\mu}$',r'$\sum_{s}u_s(p)\,\bar{u}_s(p)=\gamma\cdot p+m$',r'$V=\frac{e^{2}}{2}\int\!\!\int\frac{\rho(x)\,\rho(y)}{4\pi|x-y|}\,d^{3}x\,d^{3}y$',r'$t=(p_1-p_3)^{2},\quad u=(p_1-p_4)^{2}$',r'$\mathrm{Tr}[(\gamma\cdot p_3+m)\gamma^{\mu}(\gamma\cdot p_1+m)\gamma^{\nu}]=$',r'$\ 4\,[p_3^{\mu}p_1^{\nu}+p_3^{\nu}p_1^{\mu}+g^{\mu\nu}(m^{2}-p_3\cdot p_1)]$',r'$\frac{d\sigma}{d\Omega}=\frac{\alpha^{2}}{s}\,\frac{(3+\cos^{2}\theta)^{2}}{\sin^{4}\theta}$']
QUADP=ctx.program(vertex_shader='#version 330\nin vec3 p;in vec2 t;uniform mat4 M;out vec2 u;void main(){u=t;gl_Position=M*vec4(p,1);}',fragment_shader='#version 330\nin vec2 u;out vec4 o;uniform sampler2D s;uniform vec3 c;uniform float pr;void main(){float a=texture(s,u).r*smoothstep(u.x-.01,u.x+.01,pr*1.03);o=vec4(c*a,a);}')
_qb=ctx.buffer(reserve=80,dynamic=True);_qv=ctx.vertex_array(QUADP,[(_qb,'3f 2f','p','t')])
_AT={}
def algebra(t):
    x=(t-B2b)/(C0-B2b);cam=ZCam((-.02+.05*x,-.17+.03*x,46*.01-.02*x),(-.01+.04*x,.004,0),36)
    pages=[sheetq((-.13,.085),.07),sheetq((.115,.092),-.05,.0008),sheetq((-.10,-.075),-.04,.0011),sheetq((.135,-.065),.06,.0014)]
    for p in pages: p[2][0]=-1
    pages=[sheetq((-.36,0),.3,.0004,0,-1),sheetq((.37,.03),-.2,.0004,0,-1)]+pages
    scene(cam,'desk',*pack(pages),lamp=(-.05,.2,.55,.55));M=Mx(cam);fb.use();add()
    for i,s in enumerate(AL):
        p=pages[2+i//2];cx,cy,z=p[0];yw=p[1][0];pr=ss(0,1,(t-B2b-.15-i*.42)/1.0)
        if pr<=0: continue
        if i not in _AT:
            a=mtx(s,40);T=ctx.texture((a.shape[1],a.shape[0]),1,a.tobytes(),alignment=1);T.build_mipmaps();T.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);_AT[i]=T
        T=_AT[i];w=min(.185,T.width*.00027);h=w*T.height/T.width;ox,oy=-.093+w/2,.032-(i%2)*.062;c_,s_=np.cos(yw),np.sin(yw)
        v=[]
        for a,b,u_,v_ in((-1,-1,0,1),(1,-1,1,1),(-1,1,0,0),(1,1,1,0)): X=ox+a*w/2;Y=oy+b*h/2;v+=[cx+c_*X-s_*Y,cy+s_*X+c_*Y,z+.0003,u_,v_]
        _qb.write(np.array(v,'f4').tobytes());setu(QUADP,M=M,c=INK*1.2,pr=pr);T.use(0);QUADP['s']=0;_qv.render(moderngl.TRIANGLE_STRIP)
    return min(ss(B2b,B2b+.35,t),1-ss(C0-.4,C0,t))
def P3(p,z=.001): p=np.asarray(p,float);return np.concatenate([p*U,np.full(p.shape[:-1]+(1,),z)],-1)
def cut(p,u):
    if u>=1: return p
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];L=s[-1]*max(u,1e-3);k=np.linspace(0,L,max(3,int(len(p)*u)+2));return np.stack([np.interp(k,s,p[:,i]) for i in(0,1)],-1)
def ink(cam,p,u=1.,col=INK,wd=1.,add_=False,gl=1.):
    if u<=0: return
    p=cut(np.asarray(p,float),u)
    if len(p)==2: p=np.stack([np.linspace(p[0,i],p[1,i],16) for i in(0,1)],-1)
    xy,z=cam(P3(p));w=.00078*cam.px(z)*wd;line(xy,np.asarray(col)*gl,w,0. if add_ else 1.)
def inkdot(cam,p,u=1.,col=INK,r=1.,a=1.):
    if u<=0: return
    xy,z=cam(P3(np.asarray(p,float)[None]));dots(xy,.0021*cam.px(z)*r*u+.8,[np.asarray(col)],3,a)
def ahead(cam,a,b,col=INK,f=.55,al=1.,s=1.):
    a=np.asarray(a,float);b=np.asarray(b,float);u=(b-a)/np.linalg.norm(b-a);m=a+(b-a)*f;n=np.array([-u[1],u[0]]);T=np.array([m+u*.045*s,m-u*.03*s+n*.032*s,m-u*.03*s-n*.032*s]);xy,_=cam(P3(T));v=np.zeros((3,8));v[:,:2]=xy;v[:,2:5]=col;v[:,5]=al;raw(v,0)
a_,b_=np.array([0,.30]),np.array([0,-.30]);L1,R1,L2,R2=[np.array(p) for p in((-.97,.46),(.97,.46),(-.97,-.46),(.97,-.46))]
SQ=wig(np.linspace(a_,b_,20))
def lab(cam,s,p,col,a,dy=0,sz=34,anc='m',dx=0):
    xy,_=cam(P3(np.asarray(p,float)[None]));text(s,xy[0,0]+dx,xy[0,1]+dy,sz,'im',col,a,anc)
def desk(t):
    # C: draw it, read it.  D: swap for formula, bend it
    c1=q('c1',1);c2=q('c1',2);c3=q('c1',3);r0=q('c2');r1=q('c2',1);r2=q('c2',2);r3=q('c2',3);f0=q('c3');f1=q('c3',1);d0=q('d1');dl,dd,ds,dw=[q('d1',i) for i in(2,3,4,5)];m0=q('d2');m1=q('d2',1);m2=q('d2',2);m3=q('d2',3)
    down=ss(d0-.4,d0+.9,t)*(1-ss(D3-.3,D3+.8,t));k=ss(C0,c1+.5,t)
    pos=np.array([.0,-.13,.27])*(1-.0*k)+np.array([.05,-.03,.05])*(1-k);tg=np.array([0,-.002,0])+np.array([.02,.01,0])*(1-k);pos=pos+np.array([0,-.012,.045])*down;tg=tg+np.array([0,-.026,0])*down
    dr=.004*np.sin((t-C0)*.13);cam=ZCam(pos+[dr,0,0],tg+[dr*.5,0,0],33)
    dim=1-.80*win(t,r0-.3,f1+.1,.8,.7)-.72*win(t,d0,m0-.1,.8,.8)-.74*ss(D3-.1,D3+.7,t)
    scene(cam,'desk',*pack(STRAY+[sheetq((0,0),0,.0008,0,-1)]),lamp=(-.10,.20,.50,.50),g=dim)
    lit=.45+.55*dim;I=INK*lit
    # morph
    mo=ss(m2,m2+1.0,t)*(1-ss(m3+1.4,D3-.1,t));w=t-m2
    wob=lambda p,i:p+mo*np.array([(.06 if i in(.3,3.6,1.5,4.6) else .17)*np.sin(w*1.25+i*1.9),.10*np.sin(w*1.05+i*2.6)])
    A=wob(a_,1.)*1.;B=wob(b_,2.7);E=[wob(p,i) for p,i in((L1,.3),(R1,3.6),(L2,1.5),(R2,4.6))]
    def curve(p,r,i):
        s=np.linspace(0,1,40)[:,None];d=r-p;n=np.array([-d[1],d[0]]);return p+d*s+n*(mo*.34*np.sin(w*1.4+i*2.1))*4*s*(1-s)
    seg=[curve(E[0],A,0),curve(A,E[1],1),curve(E[2],B,2),curve(B,E[3],3)]
    s=np.linspace(0,1,30)[:,None];dd_=B-A;nn=np.array([-dd_[1],dd_[0]]);PHs=wig(A+dd_*s+nn*(mo*.5*np.sin(w*1.1+1))*4*s*(1-s)) if mo>0 else SQ
    u1=ss(c1-.1,c1+1.2,t);us=ss(c2-.1,c2+1.3,t);ud=ss(c3+.4,c3+.8,t);u4=ss(c1+.7,c1+1.9,t)
    sub=ss(m1-.1,m1+.5,t)*(1-ss(D3-.5,D3,t))   # subway look
    wd=1+3.0*sub;cs=[(np.array([.02,.22,.55]))*lit,(np.array([.62,.10,.03]))*lit];ce=I*(1-sub)+cs[0]*sub;cp=I*(1-sub)+cs[1]*sub
    UU=[ss(0,1,u1*2),ss(0,1,u1*2-1),ss(0,1,u4*2),ss(0,1,u4*2-1)]
    for p,u in zip(seg,UU): ink(cam,p,u,ce,wd)
    ink(cam,PHs,us,cp,1+1.6*sub)
    if sub<.5:
        for (p,r),u in zip(((0,A),(A,1),(2,B),(B,3)),UU):
            S=E[p] if isinstance(p,int) else p;R=E[r] if isinstance(r,int) else r;j=UU.index(u);c_=seg[[0,1,2,3][[0,1,2,3][j]]] if mo==0 else None
            if mo==0 and u>.6: ahead(cam,S,R,I)
    for p in(A,B): inkdot(cam,p,ud,I*(1-sub)+.0,1+1.9*sub);inkdot(cam,p,ud*sub,np.array([.85,.85,.82])*lit,1.9)
    if sub>0:
        for p in E: inkdot(cam,p,sub,INK*0,2.9);inkdot(cam,p,sub,np.array([.85,.85,.82])*lit,1.9)
    # labels while drawing
    e1=1-ss(r0-.5,r0-.1,t);inkc=(.10,.13,.28)
    lab(cam,'electron',(-.52,.385),inkc,ss(c1+.8,c1+1.3,t)*e1,-34);lab(cam,'electron',(-.52,-.385),inkc,ss(c1+1.6,c1+2.1,t)*e1,56);lab(cam,'photon (light)',(.05,.0),(.42,.17,.02),ss(c2+.7,c2+1.2,t)*e1,12,34,'l',18)
    lab(cam,'they meet',(0,.30),inkc,ss(c3+.7,c3+1.2,t)*e1,-34)
    if ud>0 and t<r0:
        for p in(a_,b_): inkdot(cam,p,1,np.array([1.2,1.0,.6])*np.exp(-max(t-c3-.8,0)*1.5)*ss(c3+.4,c3+.8,t),2.6,0.)
    # reading: glowing beads run left to right
    if r0-.3<t<f1+1.5:
        g=1-ss(f1,f1+.7,t);s1=ss(r1-.1,r1+1.35,t);s2=ss(r2+.05,r2+1.5,t);s3=ss(r3-.05,r3+1.35,t)
        for p in(seg[0],seg[2]): ink(cam,p,s1,cE,.9,True,1.1*g)
        ink(cam,SQ,s2,cP,.9,True,1.5*g)
        for p in(seg[1],seg[3]): ink(cam,p,s3,cE,.9,True,1.1*g)
        def bead(p,c,k): xy,z=cam(P3(np.asarray(p,float)[None]));dots(xy,46,[c*1.2*k]);dots(xy,13,[cW*1.7*k])
        if 0<s1 and s2<=0: [bead(l+(v-l)*s1,cE,g) for l,v in((L1,a_),(L2,b_))]
        if 0<s2 and s3<=0: bead(a_+(b_-a_)*s2,cP,g)
        if 0<s3: [bead(v+(r-v)*s3,cE,g*(1-ss(.96,1,s3))) for r,v in((R1,a_),(R2,b_))]
        x=ss(r0,r0+1.4,t);y=1034;ga=win(t,r0,f0-.2);line(np.array([[560,y],[560+800*x,y]]),np.array([.7,.75,.8])*ga,2.);
        if x>.9: raw(np.array([[1384,y,.7*ga,.75*ga,.8*ga,0,0,0],[1360,y-10,.7*ga,.75*ga,.8*ga,0,0,0],[1360,y+10,.7*ga,.75*ga,.8*ga,0,0,0]]),0)
        text('before',540,y+10,28,'im',tG,ga,'r');text('after',1404,y+10,28,'im',tG,ga)
    # film strip, then it slides away
    fs=ss(f0,f0+.6,t);go=ss(f1-.05,f1+.8,t)
    if fs>0 and go<1:
        for sg in(-1,1):
            yy=540+sg*(540-62*fs+250*go**1.5);raw(np.array([[x,y,.004,.004,.005,1,0,0] for x,y in((0,yy-75),(1920,yy-75),(0,yy+75),(0,yy+75),(1920,yy-75),(1920,yy+75))],float),0)
            off=(t*180)%96
            for i in range(-1,21):
                x0=i*96-off+20;raw(np.array([[x,y,.62*fs,.60*fs,.52*fs,1,0,0] for x,y in((x0,yy-24),(x0+50,yy-24),(x0,yy+24),(x0,yy+24),(x0+50,yy-24),(x0+50,yy+24))],float),0)
    # pieces to formula
    fo=fpos();fa=1-ss(D3-.5,D3-.1,t);g=lambda a:ss(a-.05,a+.35,t)*(1-ss(m0-.4,m0+.1,t))
    if t>d0-.3:
        gb=ss(dl-.4,dl+.1,t)*fa*.0;gl,gd,gs=g(dl),g(dd),g(ds)
        fill(np.array([[0,770.],[1920,770]]),np.array([[0,850.],[1920,850]]),(0,0,0),0.)
        for p in seg if mo==0 else []: ink(cam,p,1,cE,1.,True,1.2*gl)
        ink(cam,SQ,1 if mo==0 else 0,cP,1.,True,1.8*gs)
        if mo==0: [inkdot(cam,p,1,cW*1.5*gd,1.5,0.) for p in(a_,b_)]
        src=dict(o3=(.55,.39),i1=(-.55,.39),v1=(0,.30),ph=(0,0),v2=(0,-.30),o4=(.55,-.39),i2=(-.55,-.39));T0=dict(o3=dl,i1=dl,o4=dl,i2=dl,v1=dd,v2=dd,ph=ds)
        for i,(k_,c) in enumerate(FO):
            st=dw+.25+i*.16;fl=ss(st,st+1.1,t);xy,_=cam(P3(np.array(src[k_],float)[None]));x=xy[0,0]+(fo[k_][0]-xy[0,0])*fl;y=xy[0,1]+(fo[k_][1]-xy[0,1])*fl
            col=tE if c is cE else tP if c is cP else (1,1,1);mpiece(k_,x,y,col,ss(st-.1,st+.2,t)*fa,.6+.4*fl)
        e=dw+4.3;text('multiply',960,1032,26,'i',tG,win(t,dw+1.6,m0-.2),'m');text('same formula, same answer',960,1032,26,'i',(1,1,1),win(t,m2+1.2,D3-.5),'m')
        cap('The two squiggle-swapped exits are a second drawing',0,t,0,0)
    # D3 what is seen, what is not
    if t>D3-.2:
        k=ss(D3,D3+.6,t)*(1-ss(D4-.5,D4-.1,t));n=q('d3',1);v=q('d3',2);ink(cam,SQ,1,cP,1.1,True,2.0*k*(.8+.2*np.sin(t*5)))
        s_=ss(n+.2,n+.8,t)*k
        for a,b in((L1,a_),(a_,R1),(L2,b_),(b_,R2)):
            A_,B_=(a,b) if abs(a[0])>.5 else (b,a);p=np.stack([np.linspace(A_[i],B_[i]*.72+A_[i]*.28,30) for i in(0,1)],-1);xy,z=cam(P3(p));line(xy,np.linspace(1,0,30)[:,None]*cE*1.5*s_,.0008*cam.px(z))
        for p,x in((L1,1),(R1,-1),(L2,1),(R2,-1)): lab(cam,'can be detected',p*np.array([.80,.88]),tE,s_,-44 if p[1]>0 else 66,26)
        lab(cam,'only in the math',(.06,0),tP,ss(v-.6,v,t)*k,10,34,'l',22)
    return min(ss(C0,C0+.6,t),1-ss(D4-.4,D4,t))
# ---------------- D4 push and pull
def gdiag(cx,cy,S,g,pos=False,k=1.):
    f=lambda p:np.array([cx,cy])+np.asarray(p,float)*[S,-S];ln=lambda a,b:np.stack([np.linspace(a[i],b[i],20) for i in(0,1)],-1)
    for a,b,c,rv in((L1,a_,cE,0),(a_,R1,cE,0),(L2,b_,cO if pos else cE,pos),(b_,R2,cO if pos else cE,pos)):
        line(f(ln(a,b)),c*1.0*g,2.6);A,B=(b,a) if rv else (a,b);u=(B-A)/np.linalg.norm(B-A);m=A+(B-A)*.55;n=np.array([-u[1],u[0]]);xy=f(np.array([m+u*.05,m-u*.035+n*.036,m-u*.035-n*.036]));v=np.zeros((3,8));v[:,:2]=xy;v[:,2:5]=c*1.3*g;raw(v,0)
    line(f(SQ),cP*1.3*g,2.6);dots(f(np.array([a_,b_])),8,[cW*1.3*g],3)
def orb2(x,y,c,sgn,g):
    r=46;dots([[x,y]],r*2.6,[c*.55*g]);dots([[x,y]],r,[c*.42*g],3,g);dots([[x-12,y-14]],r*.8,[c*.5*g]);line(np.array([[x-17,y],[x+17,y]]),cW*1.6*g,3.4)
    if sgn>0: line(np.array([[x,y-17],[x,y+17]]),cW*1.6*g,3.4)
def pushpull(t):
    p1=q('d4',1);p2=q('d4',2);p3=q('d4',3);p4=q('d4',4);sh=ss(p2-.3,p2+.8,t);ga=ss(D4,D4+.6,t)
    def acc(t0,s,per=2.6):
        u=((t-t0)%per)/per if t>t0 else 0;return u*u*s,(1-ss(.86,1,u))*(ss(0,.12,u) if t>t0+per else 1)
    cx=960-460*sh
    d,f=acc(p1+.2,190);orb2(cx-120-d,300,cE,-1,ga*f);orb2(cx+120+d,300,cE,-1,ga*f)
    gdiag(cx,600,330,ga*ss(D4+.2,D4+1,t));text('push',cx,180,40,'im',(1,1,1),ga*ss(p1+.6,p1+1.1,t),'m')
    if sh>0:
        x=1420;d,f=acc(p4+2.2,118) if t>p4+2.2 else (0,1);sw=ss(p2+.6,p2+1.4,t);orb2(x-200+d,300,cE,-1,sh*f)
        if sw<1: orb2(x+200-d,300,cE,-1,sh*(1-sw))
        orb2(x+200-d,300,cO,1,sh*sw*f)
        gdiag(x,600,330,ss(p2+1.0,p3+.6,t),True);text('pull',x,180,40,'im',(1,1,1),ss(p4+2.4,p4+2.9,t),'m')
        text('positron',x+200,400,28,'im',(1.,.62,.42),sw*(1-ss(p4+1.8,p4+2.2,t)),'m')
        k=ss(p4-.1,p4+.4,t);k2=ss(p4+.8,p4+1.4,t)
        text('( − ) × ( − )  =  +',cx,880,46,'im',(1,1,1),k,'m');text('( − ) × ( + )  =  −',x,880,46,'im',(1,1,1),k,'m')
        if k2>0: line(np.stack([x+157+32*np.cos(np.linspace(0,6.29*k2,60)),865+32*np.sin(np.linspace(0,6.29*k2,60))],-1),cP*1.3,3.)
        text('the two electric charges, multiplied',960,970,26,'i',tG,k*(1-ss(E0-.6,E0-.3,t)),'m');text('Arrow drawn backward: positron',960,1026,24,'i',tG,win(t,p3,E0-.5),'m')
    return min(ga,1-ss(E0-.45,E0,t))
# ---------------- E family on the desk
CW,CH=.222,.160
cells=sorted(((i,j) for i in range(-8,13) for j in range(-7,8)),key=lambda c:max(abs((c[0]-1.5)*CW)/1.6,abs(c[1]*CH))+.001*abs(c[0]-1.5)+.0007*abs(c[1]))
nine=[(i,j) for j in(1,0,-1) for i in(1,2,3)];_r=np.random.default_rng(8);rest=[c for c in cells if c not in nine and c!=(0,0)][:89]
SL=[(0,0)]+nine+rest;JY=_r.normal(0,.035,99);JX=_r.normal(0,.004,(99,2));JX[0]=0;JY[0]=0
def fam(t):
    n9=q('e1',3);n89=q('e2');en=q('e2',1);T=np.zeros(99)-9;T[1:10]=n9-.45+np.arange(9)*.16;T[10:]=n89-.1+np.arange(89)*.022
    u=np.clip((t-T)/.7,0,1);u=1-(1-u)**3;v=t>T;P=[];
    for i in np.where(v)[0]:
        x,y=SL[i];x=x*CW+JX[i,0];y=y*CH+JX[i,1];k=1-u[i];P.append(sheetq((x+k*.10,y-k*.75),JY[i]+k*(1.2 if i%2 else -1.1),.0008+.0002*(i%3)+k*.30,i,1,0,1,1,k*.5,k*.3))
    a=ss(n9-1.3,n9+.6,t);b=ss(n89-.5,n89+2.0,t);h=.33+.50*a+1.02*b+.10*ss(en,E3,t);x=.333*a;cam=ZCam((x,-.42*h,h),(x,-.02*h-.07*a-.06*b,0),36);s=1+.9*a+2.4*b
    scene(cam,'desk',*pack(P),lamp=(x-.10,.25*s,.52*s,.52*s))
    fill(np.array([[0,850.],[1920,850]]),np.array([[0,960.],[1920,960]]),(0,0,0),0.)
    band(ss(n9-.6,n9,t));A=ss(n9-.4,n9+.1,t)
    for i,(s,n,tm) in enumerate((('1 squiggle','1',n9-.4),('2 squiggles','9',n9+.8),('3 squiggles','89',n89+.5),('4 squiggles …','',en))):
        al=ss(tm-.1,tm+.35,t);xx=390+i*380;text(s,xx,955,28,'im',tP,al,'m');text(n,xx,1026,58,'im',(1,1,1),al,'m')
    cap('Exits swapped: each has a twin',0,t,0,0)
    return min(ss(E0,E0+.5,t),1-ss(E3-.4,E3,t))
def band(a,y0=850,y1=910):
    if a<=0: return
    x=np.array([0.,1920]);z=np.zeros(2);T=np.zeros((2,8));B=np.zeros((2,8));T[:,0]=x;B[:,0]=x;T[:,1]=y0;B[:,1]=y1;B[:,5]=.93*a;raw(_tri(T,B),0);T2=B.copy();B2=B.copy();B2[:,1]=1080;raw(_tri(T2,B2),0)
def _tri(A,B): return np.stack([A[:-1],B[:-1],A[1:],A[1:],B[:-1],B[1:]],-2).reshape(-1,8)
def sq(cx,cy,s,c,a=1.):
    raw(np.array([[x,y,*(np.asarray(c)*a),a,0,0] for x,y in((cx-s/2,cy-s/2),(cx+s/2,cy-s/2),(cx-s/2,cy+s/2),(cx-s/2,cy+s/2),(cx+s/2,cy-s/2),(cx+s/2,cy+s/2))],float),0)
SG=np.array([1.,.52,.12])*.85
def shares(t):
    p=q('e3',1);m=q('e3',2);f=q('e3',3);l=q('e3',4);S=520;a=ss(p-.1,p+.6,t);y=470
    sq(420,y,S,SG*(1+.35*win(t,f,l,.4,.6)),a);text('1 squiggle',420,800,34,'im',tP,a,'m');text('2 dots',420,846,28,'i',tG,a,'m')
    b=ss(m+.2,m+.9,t);sq(1060,y,S/np.sqrt(137.036),SG*1.5,b);text('2 squiggles',1060,800,34,'im',tP,b,'m');text('4 dots',1060,846,28,'i',tG,b,'m')
    c=ss(m+2.6,m+3.3,t);sq(1560,y,S/137.036,SG*3,c);text('3 squiggles',1560,800,34,'im',tP,c,'m');text('6 dots',1560,846,28,'i',tG,c,'m')
    if c>0: line(np.stack([1560+26*np.cos(np.linspace(0,6.29,60)),y+26*np.sin(np.linspace(0,6.29,60))],-1),np.array([.3,.33,.38])*c,1.2)
    text('Share of the answer',960,130,44,'im',(1,1,1),a,'m');text('Areas to scale: each extra squiggle brings a factor of about 1/137',960,960,28,'i',tG,b,'m')
    return min(ss(E3,E3+.4,t),1-ss(F0-.4,F0,t))
# ---------------- F the electron's magnetism
def dip(cam,g,ax,t):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);e1=np.cross(ax,[0,0,1.]);e1/=np.linalg.norm(e1);e2=np.cross(ax,e1);th=np.linspace(.32,np.pi-.32,70)
    for L in(1.,1.7,2.7):
        for j in range(10):
            f=j*np.pi/5+t*.25;r=L*np.sin(th)**2;P=(r*np.sin(th))[:,None]*(np.cos(f)*e1+np.sin(f)*e2)+(r*np.cos(th))[:,None]*ax;xy,z=cam(P);w=np.clip((9.5-z)/5,.15,1.2);fl=.55+.45*np.sin(th*9-t*3);line(xy,(cE*.30*g)[None]*(w*fl)[:,None],1.5)
def elec(cam,g=1.,R=.26):
    xy,z=cam(np.zeros((1,3)));r=cam.px(z[0])*R;dots(xy,r*3,[cE*.8*g]);dots(xy,r,[cE*.6*g],3,g);dots(xy-[r*.25,r*.3],r*.8,[np.array([.6,1.,1.2])*g]);x,y=xy[0];line(np.array([[x-r*.4,y],[x+r*.4,y]]),cW*1.7*g,r*.07)
def lone(t):
    a=q('f1',2);cam=Cam((0,.8,8.2-.5*(t-F0)/6),(0,0,0),34);w=t*1.1;ax=(.38*np.cos(w),1,.38*np.sin(w));dip(cam,ss(q('f1',3)-.6,q('f1',3)+.8,t),ax,t);elec(cam)
    text('one electron',960,900,34,'im',tE,ss(a,a+.4,t)*(1-ss(q('f1',3)-.3,q('f1',3)+.1,t)),'m');cap('Field lines of a tiny magnet',1,t,q('f1',3)+.6,F1b-.1);
    m=ss(a+.8,a+1.4,t)*(1-ss(q('f1',3)-.3,q('f1',3)+.3,t))
    for sg,s,c in((-1,'N',(.75,.06,.04)),(1,'S',(.10,.16,.42))):
        x=960+sg*760;c=np.array(c);X=np.array([x-150.,x+150]);mk=lambda y,k:np.stack([X[0]*np.ones(1),np.full(1,y)],-1);hy=[380,410,680,700];cs=[.95,.62,.34,.16]
        for y0,y1,k0,k1 in zip(hy,hy[1:],cs,cs[1:]): raw(np.array([[px,py,*(c*k*m),m,0,0] for px,py,k in((X[0],y0,k0),(X[1],y0,k0),(X[0],y1,k1),(X[0],y1,k1),(X[1],y0,k0),(X[1],y1,k1))]),0)
        e_=x-sg*150;line(np.array([[e_,382.],[e_,698]]),(c*1.6+.12)*m,3.);text(s,x,575,96,'ib',(1,1,1),m,'m')
    return min(ss(F0,F0+.5,t),1-ss(F1b-.35,F1b,t))
NUM=['1.0000000000000','1.0011614097319','1.0011596374268','1.0011596522310','1.0011596521753','1.0011596521757','1.0011596521802'];MEA='1.0011596521806'
def digits(s,y,sz,a,gold=True,x0=None,anc='m'):
    n=0
    while gold and n<len(s) and s[n]==MEA[n]: n+=1
    w=sz*.64;W_=w*(len(s)-1)+w*.45;x=960-W_/2 if x0 is None else x0
    for i,ch in enumerate(s):
        k=.45 if ch=='.' else 1.;c=(1,1,1) if not gold else GOLD if i<n else (.50,.53,.58);text(ch,x+w*k/2,y,sz,'im',c,a,'m');x+=w*k
GC=sorted(((i,j) for i in range(-22,23) for j in range(-16,17)),key=lambda c:(c[0]*CW/1.35)**2+(c[1]*CH)**2)[:972]
_k=GC.index((1,0));GC[1],GC[_k]=GC[_k],GC[1];_g=np.array(GC,float);GJ=_r.normal(0,.03,972);GJ[0]=0
gT=np.zeros(972);tn=[F1b-5,q('f2'),q('f2',2),q('f2',4),q('f2',6)];gT[0]=tn[0];gT[1]=tn[1];gT[2:9]=tn[2]+np.arange(7)*.06;gT[9:81]=tn[3]+np.arange(72)*.010;gT[81:]=tn[4]+np.arange(891)*.0014
GI=np.array([99,100]+list(range(101,108))+list(range(108,180))+list(range(891)));GHI=np.r_[np.ones(81),np.zeros(891)]
def sheetsN(C,yaw,k,ids,hi):
    n=len(C);Cc=np.concatenate([C+np.stack([.05*k,-.6*k],-1),(.0008+.0002*(np.arange(n)%3)+.35*k)[:,None]],1);return Cc,np.stack([yaw+k*1.1*(1-2*(np.arange(n)%2)),k*.5,k*.3,ids],-1),np.stack([hi,0*hi,1+0*hi,1+0*hi],-1)
def stack(t):
    v=t>gT;u=1-(1-np.clip((t-gT)/.6,0,1))**3;C,Q,D=sheetsN(_g[v]*[CW,CH],GJ[v],(1-u)[v],GI[v],GHI[v])
    lh=np.log(.31);h=np.exp(kf(t,(tn[1]-.6,lh),(tn[1]+.5,np.log(.52)),(tn[2]-.4,np.log(.54)),(tn[2]+.8,np.log(.86)),(tn[3]-.4,np.log(.9)),(tn[3]+1.1,np.log(2.5)),(tn[4]-.3,np.log(2.6)),(tn[4]+2.0,np.log(7.6)),(F3,np.log(8.2))))
    cx=float(kf(t,(tn[1]-.6,0.),(tn[1]+.5,.111),(tn[2]-.4,.111),(tn[2]+.8,0.)));cam=ZCam((cx,-.36*h,h),(cx,-.13*h,0),36);sc=max(1.,h/.36);scene(cam,'desk',C,Q,D,lamp=(-.1*sc,.3*sc,.55*sc,.55*sc),near=.05 if h>1 else .02)
    f1=q('f1',4)
    if t<tn[1]+.3:
        k=1-ss(tn[1]-.3,tn[1]+.2,t);lab(cam,'electron',(-.55,-.34),(.10,.13,.28),k*ss(F1b+.3,F1b+.8,t),-26,32);lab(cam,'magnet',(.10,-.60),(.42,.17,.02),k*ss(F1b+.6,F1b+1.1,t),0,32,'l')
    band(ss(f1-.2,f1+.4,t),770,850)
    i=max(sum(t>=x for x in tn[1:]),0);x=t-(tn[i] if i else f1+1.2);n=NUM[i]
    if i and x<.5: # digits spin while the new batch is added
        r=np.random.default_rng(int(t*30));n=''.join(ch if j<3 else str(r.integers(0,10)) if ch!='.' else ch for j,ch in enumerate(n))
    al=ss(f1+.9,f1+1.4,t);text("The electron's magnetism, calculated",960,884,26,'im',tG,al,'m');digits(n,960,72,al,x>=.5 or i==0)
    nm=['1 drawing, no extra squiggle','1 extra squiggle:  1 drawing','2 extra squiggles:  7 drawings','3 extra squiggles:  72 drawings','4 extra squiggles:  891 drawings'][i];text(nm,60,1040,28,'im',tP,al)
    text('gold: digits that match the measurement',1860,1040,24,'i',GOLD,al*ss(tn[1]+.4,tn[1]+.9,t),'r')
    if t<tn[1]: text('in Bohr magnetons',1860,1040,24,'i',tG,al*(1-ss(tn[1]-.3,tn[1],t)),'r')
    return min(ss(F1b,F1b+.4,t),1-ss(F3-.4,F3,t))
# ---------------- the court
_i,_j=np.meshgrid(np.arange(132),np.arange(96));CX=np.stack([(_i.ravel()-65.5)*.21,(_j.ravel()-47.5)*.148],-1);_d2=np.abs(np.hypot(CX[:,0]/1.5,CX[:,1])+_r.normal(0,.12,12672));CI=_r.permutation(12672)+891.
def court(t,done=False):
    n=q('f3',1)
    if done: k=np.zeros(12672);v=np.ones(12672,bool)
    else:
        tt=n+.1+4.4*(_d2/_d2.max())**.75;v=t>tt;k=(1-np.clip((t-tt)/.6,0,1))**3
    C,Q,D=sheetsN(CX[v],_r0[v],k[v],CI[v],np.zeros(v.sum()))
    if done:
        x=t-H2;cam=ZCam((-3+.8*x,-3.4+.18*x,.80+.10*x),(-2.3+.8*x,-2.55+.24*x,0),44)
    else:
        u=ss(F3,n+5.6,t);w=(t-F3);p=np.array([4.*(1-u)*np.cos(.6),-6.5-15.5*u,2.6+13.9*u]);cam=ZCam(p+[.8*np.sin(w*.1),0,0],(0,-.5-1.7*u,0),46)
    scene(cam,'court',C,Q,D,hoops=not done or True,lcol=(1.,.92,.78),amb=(.05,.06,.08),g=.78,near=.1,sk=.5)
    if not done:
        a=ss(n+.6,n+1.2,t);band(a,810,890);c=int(12672*min(1,(v.sum()/12672)));text('5 extra squiggles',960,950,30,'im',tP,a,'m');text(f'{c:,} drawings',960,1022,60,'im',(1,1,1),a,'m')
        text('Every sheet is a different drawing, generated for this film',60,1050,22,'i',tG,ss(q('f3',2),q('f3',2)+.6,t));text('sheets 21 × 15 cm, court 28 × 15 m',1860,1050,22,'i',tG,ss(q('f3',2),q('f3',2)+.6,t),'r')
        return min(ss(F3,F3+.4,t),1-ss(F4-.45,F4,t))
    return min(ss(H2,H2+.5,t),1-ss(H3-.4,H3,t))
_r0=_r.normal(0,.012,12672)
def compare(t):
    a=q('f4');b=q('f4',1);cam=Cam((0,.8,9.2),(0,-1.15,0),36);w=t*1.1;ax=(.38*np.cos(w),1,.38*np.sin(w));dip(cam,1,ax,t);elec(cam)
    k=ss(F4+.2,F4+.8,t);h=ss(a-.1,a+.5,t);s=NUM[6] if t>a+.5 else NUM[5]
    text('Calculated',330,790,32,'im',tP,k,'r');digits(s,800,84,k,False,380);text('Measured',330,920,32,'im',tE,ss(a+1.2,a+1.8,t),'r');digits(MEA,930,84,ss(a+1.2,a+1.8,t),False,380)
    e=ss(b+.2,b+.8,t);x=380+84*.64*(13.45);line(np.array([[380,960],[x,960]]),np.array(GOLD)*1.1*e,2.5)
    text('+ heavier particles',1240,800,26,'i',tG,win(t,a+.3,G0-.7)*1.);text('Northwestern University, 2023',1240,930,26,'i',tG,ss(a+1.6,a+2.2,t))
    text('Calculated from the electric strength α measured in Paris, 2020. The Berkeley 2018 value moves the result by about 1 part in a trillion',960,1036,22,'i',tG,ss(b,b+.6,t),'m')
    return min(ss(F4,F4+.5,t),1-ss(G0-.5,G0,t))
def limit(t):
    a=q('g1',1);b=q('g1',2);cam=Cam((.9*np.sin(t*.12),.3,5.4),(0,0,0),38);cam.pos=cam.pos+cam.R[0]*1.75
    proton(cam,1.,T=t*1.1,g=1.0,haze=.22,qk=.55);add();text('proton',430,850,32,'im',(1.,.76,.42),ss(G0+.5,G0+1,t),'m')
    c=[ss(a+2.6+i*.7,a+3.2+i*.7,t) for i in range(3)]
    for i in range(3):
        x=1010+i*330;pu=1+.05*np.sin(t*2+i)*ss(b,b+1,t);sq(x,480,230*pu,SG,c[i]);text(f'{i+1} squiggle'+('s' if i else ''),x,680,30,'im',tP,c[i],'m')
    text('Share of the answer',1340,280,36,'im',(1,1,1),c[0],'m');text('Rough sketch: the shares do not shrink',1340,760,26,'i',tG,c[2],'m')
    return min(ss(G0,G0+.6,t),1-ss(H0-.5,H0,t))
# ---------------- H read the van
def readvan(t):
    if t<HW:
        a=[q('h1',i) for i in range(7)];k=(t-H0)/(HW-H0);z=1.05+.13*k;M=(.5-.035*k,.5,z);d=.55+.45*ss(H3+.2,H3+1.2,t);end=1-ss(H2-.4,H2,t) if t<H2 else 1
        van(t,'close',*M,1.05*d,.75);f=lambda x:ss(x-.1,x+.35,t)
        le,lp,ld=f(a[1]),f(a[3]),f(a[5])
        if t<H3-.1:
            vlines(M,le,lp,ld)
            y=990
            text('electron',560,y,40,'im',tE,f(a[2]),'m');text('light',960,y,40,'im',tP,f(a[4]),'m');text('where they meet',1360,y,40,'im',(1,1,1),f(a[6]),'m')
        else:
            # textbook angles turn into the painted ones
            m=ss(q('h3',1)+.3,q('h3',1)+1.9,t);g=win(t,q('h3')+.5,HW+.1,.5,.2);c0=np.array([2.62,1.24]);tx=lambda p:c0+np.asarray(p)*np.array([.60,.66]);src=[(L1,a_),(a_,R1),(L2,b_),(b_,R2)]
            for (p,r),(s0,s1) in zip(VEL,src):
                A=tx(s0)*(1-m)+np.array(p)*m;B=tx(s1)*(1-m)+np.array(r)*m;line(vpt(np.linspace(A,B,14),*M),cE*1.6*g,6)
            A=tx(a_)*(1-m)+np.array(Va)*m;B=tx(b_)*(1-m)+np.array(Vb)*m;line(vpt(vwig(A,B,4),*M),cP*2*g,6);dots(vpt(np.array([A,B]),*M),14,[cW*1.6*g],3)
            text('same connections',960,1000,34,'im',(1,1,1),win(t,q('h3',1)+1.6,HW-.05),'m')
        s=1.
        if t<H3: return min(ss(H0,H0+.6,t),end)
        return min(ss(H3-.05,H3+.35,t),1-ss(HW-.25,HW,t)*.0)
    gT_=q('h3',3)-.1;gn=ss(gT_,gT_+.12,t);k=(t-HW)/(DUR-HW);E=q('h3',3,1);d=1-.80*ss(E+.7,E+1.7,t)
    van(t,'wide',.48+.02*k,.52,1.13-.09*k,1.05*d,(1-gn)*d,gn*d)
    a=win(t,E+1.1,DUR-1.3,.8,.8);text('Feynman Diagrams',960,585,110,'cb',(1,.97,.92),a,'m')
    return 1-ss(DUR-1.3,DUR-.15,t)
SC=[(0,hook),(B0,beams),(B2b,algebra),(C0,desk),(D4,pushpull),(E0,fam),(E3,shares),(F0,lone),(F1b,stack),(F3,court),(F4,compare),(G0,limit),(H0,readvan),(H2,lambda t:court(t,True)),(H3,readvan)]
BK=dict(desk=.028,algebra=.028,fam=.028,stack=.028,court=.04,hook=.05,readvan=.05)
BK['<lambda>']=.035
def frame(t):
    fb.use();fb.clear(0,0,0,0);add();f=[s for a,s in SC if t>=a][-1];f_=f.__name__;QT.clear();QM.clear();v=float(np.clip(f(t),0,1));finish(int(t*30),1.,v,BK.get(f_,.085))
    for i,x in enumerate(QT): QT[i]=x[:6]+(x[6]*v,)+x[7:]
    for i,x in enumerate(QM): QM[i]=x[:4]+(x[4]*v,)+x[5:]
    flush();mflush()
