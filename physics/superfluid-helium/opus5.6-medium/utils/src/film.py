import numpy as np,sys
from gl3 import *
import geo as Q
from geo import Scene,prof,light,VAC,GL,HE
SPP=3;LOW=False;S16=(1440,810)
def pt(cm,S,LI,P,f,spp=None,sz=None):
    s=(960,540) if LOW else sz or S16
    put(Q.render(cm,S,LI,P,spp or SPP,f,*s));fb.use();add()
LI0=[light((-5,5,2.5),(0,3.5,0),(.8,0,.8),(3.2,3.8,4.6)),light((5.5,3,-3),(0,4,0),(.5,0,-.5),(2.2,2.9,4.2)),light((3,9,3),(2,0,0),(0,0,2),(2.2,2.2,2.4))]
def label(s,x,y,a,sz=34,anc='m',col=tW,f='im'): text(s,x,y,sz,f,col,a,anc)
def leader(p,q_,a,c=tCY): line([p,q_],np.array(c)*.55*a,1.3)
# --------------------------------------------------------------- hero cup
TD=2.55 # seconds of film between drops
def cup_scene(t,lev,film=.13,y0=0.,ext=None,poolY=-2.0,drip=True,tau=TD,filmOut=1.,flow=1.4,ph=0.,threads=True,dripk=1.,bg=.42,maxA=.30,hang=1.):
    S=Scene();rings=[];dr=None
    if drip:
        u=((t+ph)/tau);k=np.floor(u);u=u-k;gg=1.15*(1. if tau>2 else 8.);v0=.35*(1. if tau>2 else 3.);R0=.86
        if u<R0:
            v=.10+.90*min(1,u/.74);p=Q.pendant(v,24);w=ss(.74,R0,u)
            if w>0:
                e=(p[:,1]-p[0,1])/(p[-1,1]-p[0,1]);p[:,1]*=1+1.7*w;p[:,0]*=(1-.90*w*np.exp(-((e-.62)/.20)**2))*(1-.25*w*(e<.62)*(1-np.exp(-((e-.62)/.2)**2)))
        else: p=Q.pendant(.10+.25*(1-ss(R0,1,u)),24)
        dr=Q.drop_on_cup(p);tr=(u-R0)*tau
        for kk in range(int(2.2/tau)+2):
            age=tr+kk*tau
            if age<0: continue
            yy=-.20-v0*age-.5*gg*age*age;r=.079
            if yy+y0>poolY: Q.freedrop(S,y0+yy,r,osc=.30*np.exp(-age*4)*np.cos(age*22))
            else:
                d=y0-poolY-.20;a_=(-v0+np.sqrt(v0*v0+2*gg*d))/gg;rr=age-a_
                if rr<3: rings.append((rr*1.2,maxA*np.exp(-rr*1.3)))
    Q.cup(S,lev,y0=y0,film=1.,drop=dr,ext=ext,filmOut=filmOut)
    if ext is None: S.add(prof([[0,poolY],[14,poolY]],VAC,HE,mat=7,side=-1,smooth=False))
    else: S.add(prof([[Q.RO,poolY],[14,poolY]],VAC,HE,mat=7,side=-1,smooth=False))
    if threads:
        for s in(-1,1): S.cyl((s*.54,y0+3.43,0),(s*.54,y0+12,0),.010,3,(.45,.45,.5))
    return S,Q.par(t%97,film,rings=rings,flowv=flow,bg=bg)
def tint(a): label('Color added: real liquid helium is nearly invisible, and the film is far too thin to see',960,1030,a,25,col=tG,f='i')
def s_open(t,f):
    tl=ss(q('a3')-.2,q('a3')+1.2,t);T1=q('b1')-.6
    u=np.clip((t-(q('a3')+.5))/(T1-1.0-(q('a3')+.5)),0,1);lev0=2.75
    lev=lev0-(lev0-.10)*u if t>q('a3')+.5 else lev0
    a=ss(0,8.8,t);b=ss(9.0,14.6,t);c=ss(14.6,17.6,t)
    pos=kf(t,(0,(1.3,-.15,3.7)),(8.8,(.75,-.05,3.3)),(12.2,(2.3,3.6,5.2)),(15.0,(1.6,4.5,4.6)),(18.0,(1.5,3.0,11.5)),(25,(1.1,2.8,11.0)))
    tg=kf(t,(0,(0,.05,0)),(8.8,(0,-.02,0)),(12.2,(0,2.5,0)),(15.0,(0,2.75,0)),(18.0,(1.55,1.0,0)),(25,(1.55,1.0,0)))
    cm=Q.cam(pos,tg,30,.035)
    lapse=u>0 and u<1
    S,P=cup_scene(t,lev,film=.10+.07*ss(9.3,11.5,t),drip=u<.985,tau=TD if not lapse else .42,flow=1.4 if not lapse else 3.,hang=1)
    pt(cm,S,LI0,P,f)
    label('Drops slowed down so you can see them',960,985,win(t,1.2,8.6),27,col=tG,f='i');tint(win(t,9.4,15.2))
    aa=win(t,q('a3')+.4,T1,.6,.5)
    if aa>0:
        h=2.5*u;hh=int(h);mm=int((h-hh)*60)
        text('%d h %02d min'%(hh,mm),1086,815,54,'im',tCY,aa);text('time-lapse, calculated for a cup 1 cm wide, at 1.5 K',1088,860,26,'i',tG,aa)
    a=win(t,q('a3',0,1)+.25,T1+.1,1.,.5)
    if a>0: text('Superfluid Helium',1080,430,104,'cb',(1,.95,.87),a);text('the liquid that climbs out of its cup',1086,492,36,'i',tCY,a*.9)
    return dict(expo=1.1,fade=ss(.1,1.5,t)*(1-ss(T1-.1,T1+.35,t)))
# --------------------------------------------------------------- balloon
def s_balloon(t,f):
    a=q('b1')-.25;b=q('b2')-.3;S=Scene();u=(t-a)/(b-a)
    y=3.6+.35*np.sin(t*.9)+1.0*u
    th=np.linspace(-np.pi/2,np.pi/2,33);r=1.55*np.cos(th)*(1+.0*th);yy=np.where(th<0,2.05,1.72)*np.sin(th);r=np.where(th<0,r*(1-.16*np.sin(-th*2)*np.sin(-th)),r);p=np.stack([r,yy],1);p[0]=(.05,-2.05);p[-1,0]=0
    S.add(prof(p,VAC,VAC,mat=3,col=(.62,.035,.03),ro=.16,side=1),x=0,y=y)
    S.add(prof([[.14,-2.26],[.05,-2.04]],VAC,VAC,mat=3,col=(.5,.03,.03),ro=.3,side=1),x=0,y=y)
    pr=None
    for i in range(26):
        s=i/25;c=np.array([.16*np.sin(s*5+t*1.6)*s,y-2.2-s*7,.1*np.sin(s*4+t)*s])
        if pr is not None: S.cyl(pr,c,.014,3,(.75,.72,.68))
        pr=c
    L=[light((-7,8,5),(0,3.5,0),(2,0,2),(3.4,3.2,3.0)),light((7,5,-4),(0,4,0),(1,0,-1),(2.2,2.6,3.6)),light((2,12,4),(3,0,0),(0,0,3),(2.,2.,2.1))]
    cm=Q.cam((2.6-1.2*u,1.6,13.5),(-.0+1.9,3.9,0),34,.05);pt(cm,S,L,Q.par(t,bg=1.5),f,3)
    aa=win(t,q('b1',2)-.1,b,.35,.3);text('He',1230,560,150,'cb',(1,.95,.87),aa);text('helium',1238,625,38,'i',tCY,aa)
    return dict(expo=1.15,fade=ss(a,a+.45,t)*(1-ss(b-.3,b,t)))
# --------------------------------------------------------------- boiling
rb=np.random.default_rng(21);NB=260
BX=dict(p=rb.uniform(0,1,NB),x=rb.uniform(-1,1,NB),z=rb.uniform(-1,1,NB),s=rb.uniform(.03,.085,NB),v=rb.uniform(.8,1.35,NB),w=rb.uniform(0,6.28,NB))
BS=np.stack([1.45*np.sqrt(rb.uniform(0,1,NB))*np.cos(rb.uniform(0,6.28,NB)),np.zeros(NB)],1);_a=rb.uniform(0,6.28,NB);_r=1.6*np.sqrt(rb.uniform(0,1,NB));BXx,BXz=_r*np.cos(_a),_r*np.sin(_a)
def temp(t):
    return float(np.interp(t,[q('b2',1),q('b2',2),q('b3')+1.,q('b3',1)+.55,q('b4')+2],[4.22,4.2,2.6,2.176,2.0]))
def s_boil(t,f):
    a=q('b2')-.35;b=q('c1')-.35;S=Scene();TL=q('b3',1)+.65
    fillu=ss(a+.2,q('b2')+3.2,t);HL=.25+3.55*fillu
    on=ss(q('b2',1)+.2,q('b2',1)+1.6,t) # share of bubbles alive
    R=1.95
    S.add(prof([[0,0],[R,0],[R,HL+.05]],HE,GL,side=-1,smooth=False));S.add(prof([[R,HL+.05],[R,7]],VAC,GL,side=-1,smooth=False));S.add(prof([[0,-.15],[R+.14,-.15],[R+.14,7]],VAC,GL,side=1,smooth=False))
    u=np.array([0,.8,.95,.98,1.])*R;S.add(prof(np.stack([u,HL+.05*np.exp(-(R-u)/.05)],1),VAC,HE,mat=8,side=-1))
    n=0
    for i in range(NB):
        if BX['p'][i]>on: continue
        per=(3.9/BX['v'][i])/1.6;tt=t+BX['w'][i]*3;k=np.floor(tt/per);s=(tt/per-k);t0=t-s*per # birth time
        if t0>TL or t0<q('b2',1): continue
        y=.05+s*3.95*(.75+.25*s)
        if y>HL-.03: continue
        r=BX['s'][i]*(.45+.75*s);h=np.sin(k*12.9+i)*43758.5;h-=np.floor(h);ang=_a[i]+h*6.28;rr=_r[i]*(.7+.3*h)
        S.sph((rr*np.cos(ang)+.05*np.sin(t*9+i),y,rr*np.sin(ang)+.05*np.cos(t*8+i)),r,HE,VAC)
    act=on*(1-ss(TL,TL+2.2,t))
    S.add(prof([[0,-.17],[16,-.17]],VAC,VAC,mat=3,col=(.02,.024,.032),ro=.35,side=-1,smooth=False))
    e=ss(a,b,t);cm=Q.cam((1.2-1.6*e,3.6-.5*e,12.2-1.6*e),(1.35,1.95,0),30,.03)
    pt(cm,S,LI0,Q.par(t,0,ripA=.010+.34*act,bg=.9,heN=1.30,heA=(.42,.12,.03),heE=(.0015,.013,.025)),f)
    A=win(t,q('b2',1)-.3,b,.5,.35);T=temp(t)
    if A>0:
        x,y0,y1=1420,820,250;Y=lambda K:y0-(y0-y1)*K/5.
        line([[x,y0],[x,y1]],np.array([.10,.13,.18])*A,9);c=np.array([.25,.75,1.2]) if T<2.177 else np.array([1.1,.55,.2]);line([[x,y0],[x,Y(T)]],c*A,7)
        text('%.2f K'%T,x+45,Y(T)+12,46,'im',tCY if T<2.177 else tAM,A);text(('%.2f °C'%(T-273.15)).replace('-','−'),x+45,Y(T)+50,27,'i',tG,A)
        text('absolute zero',x+45,y0+10,26,'i',tG,A)
        for K,s in((4.22,'boils'),(2.17,'bubbling stops')):
            al=A*(ss(q('b2',1)+1.5,q('b2',1)+2.2,t) if K>4 else ss(TL-.3,TL+.4,t));line([[x-34,Y(K)],[x-12,Y(K)]],np.array(tW)*.6*al,1.4);text(s,x-48,Y(K)+9,28,'i',tW,al,'r')
    return dict(expo=1.12,fade=ss(a,a+.45,t)*(1-ss(b-.35,b,t)))
# --------------------------------------------------------------- porous cup
rp=np.random.default_rng(6);NJ=60;JA=rp.uniform(0,6.28,NJ);JR=.86*np.sqrt(rp.uniform(0,1,NJ));JP=rp.uniform(0,1,NJ)
def s_porous(t,f):
    a=q('c1')-.35;b=q('c4')+.0;S=Scene();TL=q('c3')-.15;R=1.0
    on=ss(TL,TL+.35,t);lev=2.35-.62*np.clip(t-TL,0,9)*on if t>TL else 2.35
    lev=max(lev,.42)
    S.add(prof([[R,.30],[R,lev+.05]],HE,GL,side=-1));S.add(prof([[R,lev+.05],[R,3.1]],VAC,GL,side=-1));S.add(prof(Q.arc(R+.05,3.1,.05,np.pi,0,6),VAC,GL,side=-1));S.add(prof([[R+.1,3.1],[R+.1,-.05],],VAC,GL,side=-1));S.add(prof([[R+.1,-.05],[R,-.05]],VAC,GL,side=-1))
    S.add(prof([[0,.30],[R,.30]],HE,VAC,mat=4,col=(.72,.63,.52),side=-1,smooth=False));S.add(prof([[0,0],[R,0]],VAC,VAC,mat=4,col=(.72,.63,.52),side=1,smooth=False));S.add(prof([[R-.001,0],[R-.001,.3]],GL,VAC,mat=4,col=(.72,.63,.52),side=1,smooth=False))
    u=np.array([0,.7,.9,.95,1.])*R;S.add(prof(np.stack([u,lev+.05*np.exp(-(R-u)/.05)],1),VAC,HE,mat=7,side=-1))
    if on>0 and lev>.425:
        g=9.
        for i in range(NJ):
            per=.42;s=(t/per+JP[i]);k=np.floor(s)
            for m in range(4):
                age=(s-k+m)*per
                if t-age<TL+.1*JP[i]: continue
                y=-.03-.3*age-.5*g*age*age
                if y<-1.75: continue
                S.sph((JR[i]*np.cos(JA[i]),y,JR[i]*np.sin(JA[i])),.055+.015*np.sin(i*7+k-m),VAC,3)
    S.add(prof([[0,-1.75],[14,-1.75]],VAC,HE,mat=7,side=-1,smooth=False))
    for k in range(3):
        an=k*2.094+.5;S.cyl((1.05*np.cos(an),3.12,1.05*np.sin(an)),(1.05*np.cos(an),12,1.05*np.sin(an)),.013,3,(.45,.45,.5))
    e=ss(a,b,t);cm=Q.cam((-1.5+1.2*e,1.3-.35*e,9.8-1.4*e),(1.2,.75,0),30,.03)
    pt(cm,S,LI0,Q.par(t,0,ripA=.05+.18*on,bg=.55,heN=1.12,heA=(.55,.15,.04),heE=(.003,.022,.042)),f)
    A=win(t,a+.8,b,.5,.3);T=float(np.interp(t,[q('c2')+.3,TL],[2.40,2.17])) if t<TL else max(2.0,2.17-.1*(t-TL))
    p,_=(Q.proj(cm,(R*.96,.15,.2))[:2],0);al=win(t,q('c1')+1.4,q('c2')+.6,.4,.4);leader((p[0]+24,p[1]),(p[0]+190,p[1]+40),al);text('porous ceramic',p[0]+205,p[1]+50,32,'im',tW,al)
    text('%.2f K'%T,1400,420,62,'im',tCY if T<=2.17 else tAM,A);text('above absolute zero',1402,462,25,'i',tG,A)
    text('superfluid' if t>TL else 'ordinary liquid',1402,330,34,'i',tCY if t>TL else tAM,A)
    return dict(expo=1.12,fade=ss(a,a+.45,t)*(1-ss(b-.35,b,t)))
# --------------------------------------------------------------- Kapitza's gap
def s_gap(t,f):
    a=q('c4')-.0;b=q('d1')-.3;S=Scene();gap=.07;cyc=6.2;y0=1.0
    ti=.30;to=.40;rd=1.5
    TT_=q('c4',1)-.4;fast=t>TT_
    lev=(3.9-.045*(t-a)) if not fast else max(.62,3.9-.045*(TT_-a)-1.55*(t-TT_))
    bath=.62
    # upper disc with tube (glass), liquid in tube + gap, outer bath
    S.add(prof([[ti,.12+gap],[ti,lev+.05]],HE,GL,side=-1));S.add(prof([[ti,lev+.05],[ti,4.6]],VAC,GL,side=-1));S.add(prof([[ti,4.6],[to,4.6]],VAC,GL,side=-1,smooth=False))
    S.add(prof([[to,4.6],[to,bath]],VAC,GL,side=-1));S.add(prof([[to,bath],[to,.42+gap],[rd,.42+gap],[rd,.12+gap],[ti,.12+gap]],HE,GL,side=-1,smooth=False))
    S.add(prof([[0,.12],[rd,.12],[rd,-.22],[0,-.22]],HE,GL,side=-1,smooth=False))
    u=np.array([0,.5,.8,1.])*ti;S.add(prof(np.stack([u,lev+.05*np.exp(-(ti-u)/.05)],1),VAC,HE,mat=7,side=-1))
    S.add(prof([[to,bath],[2.6,bath]],VAC,HE,mat=8,side=-1,smooth=False));S.add(prof([[2.6,-.6],[2.6,bath]],HE,GL,side=-1));S.add(prof([[2.6,bath],[2.6,1.6]],VAC,GL,side=-1));S.add(prof([[2.6,1.6],[2.75,1.6]],VAC,GL,side=-1,smooth=False));S.add(prof([[2.75,1.6],[2.75,-.75],[0,-.75]],VAC,GL,side=-1,smooth=False));S.add(prof([[0,-.6],[2.6,-.6]],HE,GL,side=-1,smooth=False))
    S.add(prof([[0,-.77],[16,-.77]],VAC,VAC,mat=3,col=(.02,.024,.032),ro=.35,side=-1,smooth=False))
    run=fast and lev>.63
    e=ss(a,b,t);cm=Q.cam((-1.6+1.6*e,2.8-.4*e,11.8-1.2*e),(1.55,1.65,0),32,.03)
    pt(cm,S,LI0,Q.par(t,0,ripA=.02+.10*run,bg=.6,heN=1.13,heA=(.6,.16,.04),heE=(.0045,.034,.066)),f)
    k=1-.75*ss(q('c4',3)-.3,q('c4',3)+.1,t)
    p=Q.proj(cm,(rd*.99,.155,.1));al=win(t,a+3.4,q('c4',3)-.2,.5,.4);leader((p[0]+14,p[1]),(p[0]+190,p[1]+165),al);text('gap: 0.0005 mm in Kapitza’s test (drawn far wider)',p[0]-90,p[1]+200,27,'i',tW,al)
    A=win(t,a+.7,q('c4',3)-.1,.5,.4);x=1290
    text('1937',x,250,64,'cb',(1,.95,.87),A);A2=win(t,a+1.6,q('c4',3)-.1,.5,.4);text('Pyotr Kapitza',x,315,36,'im',tW,A2);text('Moscow',x,352,27,'i',tG,A2)
    A3=win(t,a+3.8,q('c4',3)-.1,.5,.4);text('John Allen and Don Misener',x,415,36,'im',tW,A3);text('Cambridge',x,452,27,'i',tG,A3)
    A4=win(t,q('c4',1)+.4,q('c4',3)-.1,.5,.4);text('Kapitza’s estimate: at least',x,560,27,'i',tG,A4);text('1,500 times less friction',x,602,40,'im',tCY,A4);text('than ordinary liquid helium',x,640,27,'i',tG,A4)
    text('superfluid',1290,470,112,'cb',(.75,.93,1.),win(t,q('c4',3)-.05,b,.35,.35))
    return dict(expo=1.12,fade=ss(a,a+.4,t)*(1-ss(b-.35,b,t)))
# --------------------------------------------------------------- into the wall
def s_zoom(t,f):
    a=q('d1')-.3;b=q('d2')-.2
    e=np.clip((t-a)/(b-a),0,1);k=ss(.2,1,e)
    S,P=cup_scene(t,1.55,film=.17*(1-.85*ss(.35,1,k)),drip=True);w=np.array([.5,2.6,0.]);d=5.5*(.035/5.5)**(k**1.15)
    dirn=np.array([.30,.16,1.]);dirn/=np.linalg.norm(dirn);tg=(np.array([.15,1.9,0])*(1-ss(0,.45,k))+w*ss(0,.45,k));cm=Q.cam(tg+dirn*(d+.02),tg,30,.02*(1-k))
    pt(cm,S,LI0,P,f,None,(960,540) if k>.45 else None);return dict(expo=1.1,fade=ss(a,a+.4,t)*(1-ss(b-.5,b,t)))
_pk={}
def pack():
    if not _pk:
        d=open('cache/pack.bin','rb').read();n=np.frombuffer(d,'i4',1)[0];x=np.frombuffer(d,'f4',3*n,4).reshape(3,n).T.copy();_pk['h']=x
        rg=np.random.default_rng(3);g=x[(x[:,0]<17)].copy();keep=rg.uniform(size=len(g))<.62;g=g[keep];_pk['g']=g;_pk['gk']=(rg.uniform(size=len(g))<.34);_pk['j']=rg.uniform(0,6.28,(n,3)).astype('f4');_pk['jf']=rg.uniform(5,9,(n,3)).astype('f4')
    return _pk
ATP=ctx.program(vertex_shader='''#version 330
in vec3 p;in vec4 c;uniform mat4 M;uniform vec3 R,Up;out vec2 E;flat out vec4 C;out float Z;void main(){E=vec2(gl_VertexID%2,gl_VertexID/2)*2.-1.;C=c;vec3 q=p+(R*E.x+Up*E.y)*c.a;gl_Position=M*vec4(q,1);Z=p.z;}''',fragment_shader='''#version 330
in vec2 E;flat in vec4 C;in float Z;out vec4 o;void main(){float r=dot(E,E);if(r>1.)discard;float z=sqrt(1.-r);vec3 N=vec3(E,z);float d=max(dot(N,normalize(vec3(-.45,.6,.65))),0.);float ao=.18+.82*smoothstep(0.,4.4,Z);vec3 c=C.rgb*(.12+.75*d)*ao+vec3(.5,.7,.9)*pow(max(dot(reflect(vec3(0,0,-1),N),normalize(vec3(-.45,.6,.65))),0.),30.)*.22*ao;c*=mix(.35,1.,z);o=vec4(c,1);gl_FragDepth=gl_FragCoord.z-z*.0*C.a;}''')
ab=ctx.buffer(reserve=32<<20,dynamic=True);av=ctx.vertex_array(ATP,[(ab,'3f 4f /i','p','c')])
def atoms(P,C,c):
    v=np.concatenate([P,C],1).astype('f4');o=np.argsort(-P[:,2]);v=v[o] # front first
    ab.orphan();ab.write(v.tobytes());fb3.use();ctx.disable(moderngl.BLEND);ctx.enable(moderngl.DEPTH_TEST);ATP['M']=tuple(mvp(c,.5,300.).T.ravel());ATP['R']=tuple(c.R[0]);ATP['Up']=tuple(c.R[1]);av.render(moderngl.TRIANGLE_STRIP,4,instances=len(v));ctx.disable(moderngl.DEPTH_TEST);fb.use();add()
SLIDE=6.5 # nm per second on screen
SLOW=.25/(SLIDE*1e-9)
def s_film(t,f):
    a=q('d2')-.2;b=q('e1')-.3;fb3.use();fb3.clear(.004,.008,.016,1,depth=1.);K=pack()
    wat=ss(q('d3',1)-.1,q('d3',1)+.9,t)*(1-ss(q('d4')-.1,q('d4')+.8,t))
    # y window 30 nm tiled
    mov=SLIDE*max(0,t-a) if t<q('d3',1)+.4 else SLIDE*(q('d3',1)+.4-a) if t<q('d4')+.3 else SLIDE*(q('d3',1)+.4-a+t-q('d4')-.3)
    h=K['h'];j=np.sin(t*K['jf']+K['j'])*.045;p=h+j;lay=h[:,0]<.72;y=np.where(lay,h[:,1],(h[:,1]+mov)%30);grow=ss(a+.3,q('d2',1)+2.0,t)
    top=-15+34*grow+1.2*np.sin(h[:,2]*1.3)+ (30-h[:,0])*.05 # film spreads up the wall, thin edge leads
    P=[];C=[];colH=np.array([.10,.42,.95])*(1-wat)+np.array([.05,.60,.55])*wat
    for k in(-1,0,1):
        yy=y+k*30-15;m=(yy>-20)&(yy<20)&((yy<top)|lay&(yy<top+4));q_=np.stack([p[m,0],yy[m],h[m,2]+j[m,2]],1);P.append(q_)
        cc=np.tile(colH,(m.sum(),1))*(.75+.5*((h[m,1]*7.13)%1))[:,None];cc[lay[m]]*=.55;C.append(np.concatenate([cc,np.full((m.sum(),1),.185)],1))
    g=K['g'];
    for k in(-1,0,1):
        yy=g[:,1]+k*30-15;m=(yy>-20)&(yy<20);P.append(np.stack([-g[m,0]-.25,yy[m],g[m,2]],1));kk=K['gk'][m][:,None];cc=np.where(kk,np.array([.50,.47,.42]),np.array([.33,.36,.42]));r=np.where(kk,.17,.215);C.append(np.concatenate([cc,r],1))
    e=ss(a,b,t);c=Cam((17.5+1.5*e,-1.0+1.2*e,53.-2*e),(16.8,0,2),32);atoms(np.concatenate(P),np.concatenate(C),c)
    def pr(x,y,z=4.6): u,_=c(np.array([[x,y,z]]));return u[0]
    A=win(t,a+.5,b,.5,.35);u=pr(-3.6,10.9);text('glass',u[0],u[1],40,'im',(1,1,1),A,'m');u=pr(15,10.9);
    w0=win(t,a+3.2,q('d3',1)+.5,.4,.4);w1=win(t,q('d3',1)+.3,q('d4')+.2,.4,.4);w2=win(t,q('d4')+.2,b,.4,.35)
    text('superfluid helium',u[0],u[1],40,'im',(1,1,1),max(w0,w2),'m');text('if it were water',u[0],u[1],40,'im',(.85,1,.95),w1,'m')
    s0,s1=pr(0,-11.4),pr(30,-11.4);al=win(t,q('d2',1)+1.6,b,.4,.35);line([s0,s1],np.array([1,1,1.])*al*.9,2.);[line([s-[0,10],s+[0,10]],np.array([1,1,1.])*al*.9,2.) for s in(s0,s1)];text('about 30 nanometers, a hundred atoms',(s0[0]+s1[0])/2,s0[1]-24,30,'im',(1,1,1),al,'m')
    x=1545
    def info(big,sm,al,col,y=430): text(big,x,y,46,'im',col,al);text(sm,x,y+40,26,'i',tG,al)
    info('0.25 mm a day','calculated for water, 20 °C',win(t,q('d3',3)+.1,q('d4')+.2,.4,.4),(.6,1.,.92));info('24,000 years','to empty the cup',win(t,q('d3',4)+.1,q('d4')+.2,.4,.4),(.6,1.,.92),560)
    al=win(t,q('d4',1)+.2,b,.4,.35);info('25 cm a second','measured film flow',al,tCY);info('2½ hours','to empty the cup',al*ss(q('d4',1)+1.8,q('d4',1)+2.4,t),tCY,560)
    text('slowed 40 million times',x,960,24,'i',tG,win(t,q('d4')+.6,b,.4,.35))
    for k in(-6.,3.,12.) if False else (): pass
    return dict(expo=1.15,bk=.05,fade=ss(a,a+.5,t)*(1-ss(b-.35,b,t)))
# --------------------------------------------------------------- siphon and pool
POOL=-1.35
def siph(t):
    """cup base height, level inside, relative to pool at POOL"""
    dn=ss(q('e2',1)+.1,q('e2',1)+1.8,t);up=ss(q('e3')+.0,q('e3')+1.2,t);y0=.35+(-3.35)*dn+3.35*up   # base from .35 to -3.0
    base=1.05;ext=POOL-y0
    t1=q('e2',1)+1.6;t2=q('e2',2)+2.2;full=POOL-(.35-3.35)
    if t<t1: l=base
    elif t<q('e3')+.7: l=base+(full-base)*np.clip((t-t1)/(t2-t1),0,1)
    else: l=full-(full-.55)*np.clip((t-q('e3')-.9)/3.6,0,1)
    return y0,l,ext
def s_siphon(t,f):
    a=q('e1')-.3;b=q('f1')-.3;y0,l,ext=siph(t)
    if t<q('e2',1): l=1.6-.55*np.clip((t-a)/(q('e2',1)-a),0,1)
    inn=ext>0.06;still=win(t,q('e2',2)+2.2,q('e3')+.5,.25,.3);fl=1.6*(1-still)*(-1 if inn else 1)
    S,P=cup_scene(t,l,film=.15*(1-.55*still),y0=y0,ext=ext if inn else None,poolY=POOL,drip=not inn and (t<q('e2',1)+.4 or t>q('e3')+1.6),flow=0,tau=1.1 if t<q('e2') else .5,bg=.45)
    P[0]=1.;P[41]=FLOWP(t)
    e=ss(a,b,t);cm=Q.cam((1.0-.6*e,3.5-.2*e,12.0),(1.3,1.0,0),33,.03);pt(cm,S,LI0,P,f)
    A=win(t,q('e1',1)+.2,q('e2',1)+.2,.6,.4)
    if A>0: # the path, in outside view: up inside, over, down outside
        pj=lambda P_:np.stack(Q.proj(cm,np.array(P_))[:2],-1) if False else np.array([Q.proj(cm,z)[:2] for z in P_])
        xs=-.30;xo=-.95;path=[(xs,y0+l+.1,.0)]+[(xs,y0+z,0) for z in np.linspace(l+.2,3.55,12)]+[((xs+xo)/2+(xs-xo)/2*np.cos(g),y0+3.6+.30*np.sin(g),0) for g in np.linspace(0,np.pi,14)]+[(xo,y0+z,0) for z in np.linspace(3.5,-.35,20)]
        pp=pj(path);g=ss(q('e1',1)+.2,q('e1',3)+1.8,t);n=max(3,int(len(pp)*g));line(pp[:n],np.array([1.,.62,.22])*A,3.2)
        if g>.99: arrow(pp[-3],(pp[-1]-pp[-3])*1.25,np.array([1.,.62,.22])*A,3.2,26)
        u=Q.proj(cm,(-1.05,y0+3.6,0));text('up a little',u[0]-20,u[1]-24,31,'im',tAM,win(t,q('e1',3)-.1,q('e2',1)+.2),'r');u=Q.proj(cm,(-1.12,y0+.4,0));text('down a longer way',u[0]-14,u[1],31,'im',tAM,win(t,q('e1',3)+2.1,q('e2',1)+.2),'r')
    # level markers
    B=win(t,q('e2',1)+1.9,q('e3')+.3,.5,.4)
    if B>0:
        g_=np.linspace(0,2*np.pi,60)
        for yy,rr,c_ in((POOL,.66,tAM),(y0+l,.47,tCY)): line(np.array([Q.proj(cm,(rr*np.cos(z),yy,rr*np.sin(z)))[:2] for z in g_]),np.array(c_)*.9*B,1.8)
        for yy,s,c_,x0,x1,anc in((y0+l,'level in the cup',tCY,.50,1.45,'l'),(POOL,'level outside',tAM,.68,1.45,'l')):
            u=Q.proj(cm,(x0,yy,.0));v=Q.proj(cm,(x1,yy,.0));dy=48 if s[6]=='i' else -44;line([[u[0],u[1]],[v[0],v[1]+dy]],np.array(c_)*.7*B,1.5);text(s,v[0]+12,v[1]+dy+9,30,'im',c_,B)
    text('levels match: the flow stops',1330,330,40,'im',tW,win(t,q('e2',2)+2.1,q('e3')+.4,.4,.4));text('the flow runs in',1330,330,40,'im',tCY,win(t,q('e2',1)+2.6,q('e2',2)+1.9,.4,.3));text('the flow runs out',1330,330,40,'im',tCY,win(t,q('e3')+1.4,b,.4,.3))
    text('time-lapse',1330,372,25,'i',tG,win(t,q('e2',1)+2.6,b,.4,.3))
    return dict(expo=1.1,fade=ss(a,a+.45,t)*(1-ss(b-.35,b,t)))
_fp=None
def FLOWP(t):
    global _fp
    if _fp is None:
        g=np.arange(q('e1')-1,q('f1')+1,1/48);v=[]
        for x in g:
            y0,l,ext=siph(x);inn=ext>.06;st=win(x,q('e2',2)+2.2,q('e3')+.5,.25,.3);v.append(1.5*(1-st)*(-1 if inn else 1))
        _fp=(g,np.cumsum(v)/48+40)
    return float(np.interp(t,*_fp))
# --------------------------------------------------------------- ordinary liquid
_md={}
def md():
    if not _md:
        r=open('cache/md.bin','rb').read();N,nw,F,_=np.frombuffer(r,'i4',4);_md['d']=np.frombuffer(r,'f4',offset=16).reshape(F,N,4);_md['nw']=nw
        d=_md['d'][:,nw:];vx=d[...,2].mean(1);_md['flow']=.5*vx**2;_md['heat']=.5*(d[...,2]**2+d[...,3]**2).mean(1)-.5*vx**2
    return _md
def s_fric(t,f):
    clear((.003,.006,.012));a=q('f1')-.3;b=q('f3')-.4;M=md();D=M['d'];nw=M['nw'];t0=q('f2',1)-.1
    i=np.clip((t-t0)*24*(359/(24*(b-t0))),0,358.99);k=int(i);w=i-k;A_=D[k].astype(float);B_=D[k+1];dx=B_[:,:2]-A_[:,:2];dx[:,0]-=64*np.round(dx[:,0]/64);P=A_[:,:2]+w*dx;v=D[max(0,k-1):k+2,:,2:].mean(0)
    sc=28.;ox=20;oy=72;X=(P[:,0]%64)*sc+ox;Y=oy+30*sc-P[:,1]*sc+0
    show=ss(q('f1',1)+.4,q('f2')+.8,t)
    sp=np.hypot(*v[nw:].T);al=np.clip(v[nw:,0]/(sp+1e-6),-1,1)
    am=np.array([1.0,.50,.12]);bl=np.array([.12,.42,1.0]);u=(np.clip(al,-1,1)*.5+.5)[:,None]**1.5;col=(bl*(1-u)+am*u)*(.22+.13*np.clip(sp,0,3.5)[:,None])
    q0=np.stack([X,Y],1);r=13.
    for sh in(-64*sc,0,64*sc):
        m=(X[:nw]+sh>-30)&(X[:nw]+sh<1950);dots(q0[:nw][m]+[sh,0],r+1,np.array([.16,.18,.22])*(.5+.5*show),3,1.)
        m=(X[nw:]+sh>-30)&(X[nw:]+sh<1950);z=q0[nw:][m]+[sh,0];tail=v[nw:][m]*[1,-1]*sc*.16
        ln=np.stack([z-tail,z],1);line(np.linspace(ln[:,0],ln[:,1],4,axis=1),col[m][:,None]*.35*show,5.,0.);dots(z,r-1.5,col[m]*show*.85,3,1.);dots(z-[3,4],r*.45,col[m]*show*.5,2)
    c=win(t,q('f1')+.1,q('f2')-.1,.5,.4);text('Where did the friction go?',960,560,72,'cb',(1,.95,.87),c,'m')
    A=win(t,q('f2')+.8,b,.5,.35);fl=np.interp(i,range(360),np.convolve(M['flow'],np.ones(9)/9,'same')*0+M['flow']);he=np.interp(i,range(360),M['heat'])
    fill(np.array([[0,968.],[1920,968.]]),np.array([[0,1080.],[1920,1080.]]),np.array([.004,.007,.013])*A,A*.88)
    for y,s,vv,c_ in((1000,'shared motion',fl,tAM),(1043,'random jiggling (heat)',he,tCY)):
        text(s,880,y+9,27,'im',tW,A,'r');line([[905,y],[905+420*vv/3.6*1.,y]],np.array(c_)*.9*A,9)
    text('simulated liquid between two bumpy walls',1880,1062,22,'i',tG,A,'r')
    return dict(expo=1.1,bk=.06,fade=ss(a,a+.4,t)*(1-ss(b-.35,b,t)))
# --------------------------------------------------------------- one wave
GS='''#version 330
in vec3 P;in vec2 U;out vec4 o;uniform sampler2D ht;uniform vec2 hf;uniform float hs,ph;uniform int n;uniform vec3 eye;uniform vec2 sz;
vec3 env(vec3 d){float u=d.y*.5+.5;vec3 c=mix(vec3(.004,.007,.014),vec3(.02,.04,.075),u);c+=vec3(.9,1.05,1.25)*pow(max(dot(d,normalize(vec3(-.55,.5,-.67))),0.),26.)*1.3;c+=vec3(1.1,.72,.42)*pow(max(dot(d,normalize(vec3(.8,.33,-.45))),0.),18.)*.35;return c;}
void main(){vec2 d=1./sz;float hx=(texture(ht,U+vec2(d.x,0)).r-texture(ht,U-vec2(d.x,0)).r)*hs/(4.*hf.x*d.x),hz=(texture(ht,U+vec2(0,d.y)).r-texture(ht,U-vec2(0,d.y)).r)*hs/(4.*hf.y*d.y);
vec3 N=normalize(vec3(-hx,1,-hz)),V=normalize(eye-P);vec4 q=texture(ht,U);float den=clamp(q.b,0.,1.3);float w=.5+.5*(q.g*cos(ph)+q.a*sin(ph));float cv=max(dot(N,V),0.),F=.03+.97*pow(1.-cv,5.);vec3 R=reflect(-V,N);R.y=abs(R.y);float dif=max(dot(N,normalize(vec3(-.5,.75,-.35))),0.);
vec3 deep=vec3(.004,.030,.085),cr=vec3(.06,.55,1.05);vec3 c=(deep+cr*pow(max(w,0.),2.6))*(.30+.85*dif)*smoothstep(.0,.55,den);float hole=1.-smoothstep(.05,.45,den);c+=vec3(1.25,.45,.10)*hole*1.1;c+=env(R)*(F*.7+.04);
float ex=smoothstep(0.,.10,U.x)*smoothstep(1.,.90,U.x)*smoothstep(0.,.10,U.y)*smoothstep(1.,.90,U.y);o=vec4(c*ex,1);}'''
GSV=SV.replace('int i=gl_VertexID%n,j=gl_VertexID/n;U=vec2(i,j)/float(n-1);vec4 q=texelFetch(ht,ivec2(i,j),0);','int i=gl_VertexID%n,j=gl_VertexID/n;U=vec2(i,j)/float(n-1);vec4 q=textureLod(ht,U,0.);')
GP_=ctx.program(vertex_shader=GSV,fragment_shader=GS);_gp={}
def gp():
    if not _gp:
        z=np.load('cache/gpe.npz');_gp.update(d=z['d'],tr=z['tr'],t0=float(z['t0']),L=z['L'],B=z['B'],drag=z['drag']);_gp['va']=ctx.vertex_array(GP_,[],grid(360));_gp['tx']=None
    return _gp
def s_wave(t,f):
    G=gp();a=q('f3')-.4;b=q('g1')-.3;i=int(np.clip(round((t-G['t0'])*24),0,len(G['d'])-1));d=G['d'][i].astype('f4');den,co,si=d
    if 'ph' not in G: va=G['drag'][:,0];G['ph']=np.cumsum(va**2)*11./24;G['xx']=((np.arange(256)+.5)/256-.5)*G['L'][0]
    w=(co+1j*si);w=w*np.exp(-1j*np.angle((w*np.sqrt(den)).mean()))*np.exp(1j*(G['drag'][i][0]*G['xx']-G['ph'][i]))[:,None];co=w.real;si=w.imag
    # keep x: transpose to (y rows, x columns)
    from scipy.ndimage import gaussian_filter as gf
    den=np.concatenate([den]*1,0);x=np.stack([gf(np.minimum(den,1.3),.6,mode='wrap'),co*np.minimum(den*1.5,1),den,si*np.minimum(den*1.5,1)],-1).transpose(1,0,2)
    if G['tx'] is None: G['tx']=ctx.texture((x.shape[1],x.shape[0]),4,dtype='f4');G['tx'].filter=(moderngl.LINEAR,)*2
    G['tx'].write(np.ascontiguousarray(x).astype('f4').tobytes());hf=(9.2,4.6);hs=.85
    e=ss(a,b,t);c=Cam(kf(t,(a,(-1.2,5.6,9.6)),(q('f4',3),(.4,4.9,8.6)),(q('f5')+1,(.9,5.3,8.5)),(b,(1.6,6.2,8.6))),kf(t,(a,(0,.25,.3)),(b,(.5,.35,.2))),36)
    fb3.use();fb3.clear(.002,.004,.008,1,depth=1.);ctx.disable(moderngl.BLEND);ctx.enable(moderngl.DEPTH_TEST);G['tx'].use(0)
    for k,v in dict(ht=0,M=tuple(mvp(c).T.ravel()),n=360,hf=hf,hs=hs,eye=tuple(c.pos),sz=(256.,128.),ph=float(-t*1.0*0)).items():
        if k in GP_: GP_[k]=v
    G['va'].render(moderngl.TRIANGLES);ctx.disable(moderngl.DEPTH_TEST);fb.use();add()
    # drifting specks show the flow
    A=ss(a+.5,a+1.5,t);j0=max(0,i-7);T=G['tr'][j0:i+1];LX,LY=G['L'];w=T/[LX,LY];u=(w-.5)*2*np.array(hf);n0=den[(np.clip((w[...,0]*256).astype(int),0,255)),(np.clip((w[...,1]*128).astype(int),0,127))]
    ok=(np.abs(np.diff(w,axis=0)).max((0,2))<.05) if len(w)>2 else np.zeros(w.shape[1],bool)
    if ok.any():
        R=np.stack([u[...,0],np.minimum(n0,1.2)*hs+.03,u[...,1]],-1)[:,ok].transpose(1,0,2);xy,z=c(R);ed=np.clip((1-np.abs(w[-1][ok]*2-1).max(1))*6,0,1);k=np.linspace(0,1,xy.shape[1])[None,:,None]**1.5;line(xy,np.array([.75,.95,1.2])[None,None]*k*ed[:,None,None]*.50*A,1.2)
    a1=win(t,q('f3',1)+.2,q('f4')-.2,.5,.4);text('one shared wave',960,95,52,'cb',(1,.95,.87),a1,'m')
    a2=win(t,q('f4',2)+1.5,q('f5')-.3,.5,.4);text('gentle flow: no wake behind the bumps, no friction',960,95,38,'im',tCY,a2,'m')
    vp=G['drag'][i][0];a3=win(t,q('f5',1)-.1,b,.5,.35);text('too fast: whirlpools carry energy away',960,95,38,'im',tAM,a3,'m')
    A=win(t,q('f4')+.0,b,.5,.35);y=1000;text('flow speed',720,y+9,27,'im',tW,A,'r');line([[745,y],[745+430,y]],np.array([.07,.09,.12])*A,8);line([[745,y],[745+430*vp/1.0,y]],np.array(tCY if vp<.4 else tAM)*.9*A,7)
    text('calculated with the simplest equation for a superfluid; real helium is denser',960,1050,23,'i',tG,win(t,a+.6,b,.5,.35),'m')
    return dict(expo=1.2,bk=.07,fade=ss(a,a+.5,t)*(1-ss(b-.35,b,t)))
# --------------------------------------------------------------- collider tunnel (metres)
def s_lhc(t,f):
    a=q('g1')-.3;b=q('h1')-.35;S=Scene();RR=4243.;e=(t-a)/(b-a)
    bend=lambda u,z:u-z*z/(2*RR)
    zs=np.array([12,-8,-28,-50,-75,-105,-140,-200.])
    for z0,z1 in zip(zs[:-1],zs[1:]):
        def pc(u,v,r,m,col,ro): S.cyl((bend(u,z0),v,z0),(bend(u,z1),v,z1),r,m,col,ro)
        pc(0,1.25,1.9,5,(.50,.49,.47),.5);pc(-.62,.95,.457,6,(.012,.085,.36),.28)
        for u,v,r,cc in((1.50,2.15,.09,(.55,.35,.12)),(1.62,1.85,.07,(.5,.5,.52)),(-1.55,2.2,.08,(.5,.5,.5)),(1.68,1.5,.05,(.35,.05,.05))): pc(u,v,r,3,cc,.35)
    S.box((0,-.5,-60),(3,.5,160),5,(.24,.245,.255),.5)
    zc=-1.6*(t-a)*1.15;L=[]
    for k in range(-1,14):
        z=-k*7.8-((-zc)//7.8)*7.8+0;x=.35-(z*z)/(2*RR);L.append(light((x,3.05,z),(.10,0,0),(0,0,.8),(24.,22.5,20.),2))
        if abs(z-zc)<40:
            zz=z+3;
            for dz in(0,): S.box((-.62-(zz*zz)/(2*RR),.24,zz),(.2,.24,.12),3,(.45,.46,.48),.4)
    cm=Q.cam((.78-(zc*zc)/(2*RR),1.62,zc+2.),(-.12-((zc-14)**2)/(2*RR),1.25,zc-12),52,.0,clamp=14)
    pt(cm,S,L,Q.par(t,0,mode=3,env=(0,0,0,0,0,0),bg=0),f,4,(960,540))
    A=win(t,q('g1',1)+.5,b,.5,.35);text('Large Hadron Collider',1180,820,46,'cb',(1,.95,.87),win(t,q('g1',1)+.6,b,.5,.35));text('1.9 K when running, with about 120 tonnes of helium',1180,862,26,'i',tW,win(t,q('g1',1)+5.8,b,.5,.35));text('outer space: 2.7 K',1180,900,26,'i',tCY,win(t,q('g1',2),b,.4,.35))
    return dict(expo=1.15,fade=ss(a,a+.45,t)*(1-ss(b-.35,b,t)))
# --------------------------------------------------------------- close
def s_end(t,f):
    a=q('h1')-.35;T=DUR;e=np.clip((t-a)/(T-a),0,1);an=-.55+1.0*e;lev=2.5-.9*e
    R=kf(t,(a,9.5),(q('h1',3),6.6),(q('h1',3)+4,6.0),(q('h2',1),7.5),(T,10.5));h=kf(t,(a,2.2),(q('h1',3),3.9),(q('h1',3)+4,3.3),(T,2.3));ty=kf(t,(a,1.2),(q('h1',3),2.6),(q('h1',3)+2.2,2.3),(q('h1',3)+4.2,.7),(T,.9))
    S,P=cup_scene(t,lev,film=.15+.05*win(t,q('h1',3),q('h2'),1,1));cm=Q.cam((np.sin(an)*R,h,np.cos(an)*R),(0,ty,0),30,.04);pt(cm,S,LI0,P,f)
    tint(win(t,q('h1')+1.0,q('h1',3)-.5)*.8)
    return dict(expo=1.12,fade=ss(a,a+.5,t)*(1-ss(T-2.0,T-.4,t)))
SC=[(0,s_open),(q('b1')-.25,s_balloon),(q('b2')-.35,s_boil),(q('c1')-.35,s_porous),(q('c4'),s_gap),(q('d1')-.3,s_zoom),(q('d2')-.2,s_film),(q('e1')-.3,s_siphon),(q('f1')-.3,s_fric),(q('f3')-.4,s_wave),(q('g1')-.3,s_lhc),(q('h1')-.35,s_end)]
def frame(t,seed=None):
    f=int(round(t*24));QT.clear();s=[fn for a,fn in SC if t>=a][-1];o=s(t,f) or {};finish(f,o.get('expo',1.),1.,o.get('bk',.085));flush()
    k=float(o.get('fade',1.));a=read()
    return a if k>.999 else (a.astype('f4')*k).astype('u1')
