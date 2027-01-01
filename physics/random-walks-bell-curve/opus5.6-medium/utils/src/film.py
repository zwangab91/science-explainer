import numpy as np,os,sys
from math import comb
from eng import *
import eng,rl,board as BD
from rl import inst,mat,light,genv,M,rot,cam,proj,rbox,lathe,render
LOW=False;SPP=4
_L={}
def lazy(n,f):
    if n not in _L:_L[n]=f()
    return _L[n]
pt_t=ctx.texture((rl.RW,rl.RH),3,dtype='f4');pt_t.filter=(moderngl.LINEAR,)*2
blit=Pass('uniform sampler2D s;uniform float k,al;void main(){vec2 q=uv;q.y=1.-q.y;o=vec4(texture(s,q).rgb*k,al);}')
bgp=Pass('uniform vec3 a,b;uniform vec2 c;void main(){float r=length((uv-c)*vec2(1.5,1.));o=vec4(mix(a,b,smoothstep(0.,.95,r)),1.);}')
def put(img,k=1.,al=None):
    """draw a traced picture (linear light) into the frame; al<1 cross-fades over what is there"""
    global pt_t
    if pt_t.size!=(img.shape[1],img.shape[0]): pt_t=ctx.texture((img.shape[1],img.shape[0]),3,dtype='f4');pt_t.filter=(moderngl.LINEAR,)*2
    pt_t.write(np.ascontiguousarray(img,'f4'));fb.use()
    if al is None: ctx.disable(moderngl.BLEND);blit(fb,s=pt_t,k=k,al=1.)
    else:
        ctx.enable(moderngl.BLEND);ctx.blend_func=(moderngl.SRC_ALPHA,moderngl.ONE_MINUS_SRC_ALPHA);blit(fb,s=pt_t,k=k,al=al)
    fb.use();add()
def bg(a=(.010,.018,.036),b=(.002,.003,.007),c=(.5,.55)): ctx.disable(moderngl.BLEND);bgp(fb,a=a,b=b,c=c);fb.use();add()
def pt(c,mats,ins,Ls,E,balls=None,t=0,spp=None,**k):
    s=.5 if LOW else 1;return render(c,mats,ins,Ls,E,balls,spp or (2 if LOW else SPP),int(round(t*24))+7,W=int(rl.RW*s),H=int(rl.RH*s),**k)
GOLD_=(1.,.74,.36);BLUE_=(.22,.56,1.)
def cap(s,t,a,b,y=1010,sz=30,x=960,col=tG,anc='m',f='i'): text(s,x,y,sz,f,col,win(t,a,b,.5,.5),anc)
def phi(z): return np.exp(-z*z/2)
# ============================================================ the peg board
G_FPS=96;RUN={}
def run(s):
    if s not in RUN: a=np.memmap(f'cache/g{s}.bin','f4','r');k=len(a)//9000;RUN[s]=a[:k*9000].reshape(k,3000,3)
    return RUN[s]
def bat(a,fps,u):
    f=np.clip(u*fps,0,len(a)-1.001);i=int(f);return a[i]+(a[i+1]-a[i])*(f-i)
def bpos(p,ma=2):
    b=np.zeros((len(p),4),'f4');b[:,:2]=p[:,:2];b[:,2]=BD.BZ;b[:,3]=BD.BR;return b
LB=[light((-160,140,330),(0,-70,0),150,220,(10,9.0,7.8)),light((250,20,170),(0,-90,0),70,300,(4.2,5.2,7.2)),light((0,270,120),(0,0,0),280,80,(6,6,6)),light((-300,-140,120),(0,-130,0),80,200,(3.,2.2,1.5))]
EB=genv((.03,.035,.05),(.02,.022,.03),(.01,.008,.006))
def bd(): return lazy('bd',BD.build)
def board(c,t,p0,p1,extra=None,**k):
    mi=np.full(len(p0),2,'i4');b0,b1=bpos(p0),bpos(p1)
    if extra is not None: mi[extra]=6
    return pt(c,BD.MATS,bd(),LB,EB,(b0,b1,mi),t,**k)
def pile():
    """mean and spread of run 11, and the height of its pile: gives the curve that is drawn over every run"""
    def f():
        a=run(11)[-1];x=a[:,0];mu,sd=x.mean(),x.std();e=np.arange(-45,45.1,3);n=np.histogram(x,e)[0];c=(e[1:]+e[:-1])/2
        top=np.array([a[(x>q-1.5)&(x<q+1.5),1].max(initial=BD.YB) for q in c])+BD.BR-BD.YB
        g=phi((c-mu)/sd);return mu,sd,float((top*g).sum()/(g*g).sum()),n,c,top
    return lazy('pile',f)
def curve(c,a,u=1.,wd=3.2,col=GOLD_,z=5.):
    mu,sd,h,*_=pile();x=np.linspace(-45,45,220);x=x[:max(2,int(220*u))];X,Y,_z=proj(c,np.stack([x,BD.YB+h*phi((x-mu)/sd),0*x+z],1))
    P=np.stack([X,Y],1);line(P,np.array(col)*1.5*a,wd);line(P,np.array(col)*.16*a,wd*4.5)
def single(): return lazy('sg',lambda:np.fromfile('cache/s1.bin','f4').reshape(-1,3))
SLOW=.1;S0=.9
CW=((0,-66,505),(0,-72,0),32)
def wide(k=0,**o): return cam((CW[0][0]+k,CW[0][1],CW[0][2]),CW[1],CW[2],**o)
def s_drop(t):
    a=single();u=(t-S0)*SLOW;n=len(a)/480
    if t<S0:u=0
    p0=bat(a,480,u);p1=bat(a,480,u+.5/24*SLOW)
    # smoothed camera track
    tr=lazy('trk',lambda:np.stack([np.convolve(np.pad(a[:,i],(35,35),'edge'),np.hanning(71)/np.hanning(71).sum(),'valid') for i in(0,1)],1))
    f=np.clip(u*480,0,len(tr)-1);q=np.array([np.interp(f,np.arange(len(tr)),tr[:,i]) for i in(0,1)])
    d=float(kf(t,(0,19.),(3,22.),(8.,30.),(11.5,46.)))
    c=cam((q[0]+d*.36-t*.5,q[1]+d*.16-t*.7,d),(q[0],q[1]-1.6,2),32,.16,None);img=board(c,t,p0[None],p1[None]);put(img)
    cap('slowed down 10 times',t,2.0,6.0)
def s_pour(t,A,Bd,s,t0,sp=1.,cur=None):
    """one run of the big board, starting to pour at film time t0"""
    r=run(s);u=max(0,(t-t0)*sp);z=ss(A,Bd,t)
    return board(wide(18*np.cos(t*.16)),t,bat(r,G_FPS,u),bat(r,G_FPS,u+.5/24*sp))
E3=q('a3',0,1)-.7 # the gate opens
def s_a3(t):
    r=run(11);u=max(0,t-E3);w=ss(q('a4',1),q('a4',2)+1.4,t);c0=wide(18*np.cos(t*.16));
    k=ss(q('a3')-.4,q('a3')+3,t);pos=np.array([(1-k)*30+14*np.cos(t*.16),-66-40*w+(1-k)*30,505-150*w-(1-k)*120]);tg=np.array([0,-72-62*w+(1-k)*42,0]);c=cam(pos,tg,32)
    put(board(c,t,bat(r,G_FPS,u),bat(r,G_FPS,u+.5/24)));a=win(t,q('a4',2)+.3,999)
    if a>0:curve(c,a,ss(q('a4',2)+.2,q('a5')-.45,t))
    tt=win(t,E3+.5,q('a4')-.35,.9,.6)
    if tt>0:
        text('Random Walks',330,500,82,'cb',(1,.97,.9),tt,'m');text('and the Bell Curve',1590,500,82,'cb',(1,.97,.9),tt,'m')
    a=win(t,q('a4')+.2,q('a4',2)-.2);text('3,000 steel balls',1500,560,34,'i',tG,a,'l');text('real speed',1500,606,28,'i',tG,a*.8,'l')
def s_a5(t):
    a=q('a5');T=(q('a5',1),q('a5',2),1e9);b=[a,q('a5',0,1)+.45,q('a5',0,1)+2.35,1e9] ;i=int(np.searchsorted(b,t,'right')-1);i=min(max(i,0),2)
    s=(12,13,14)[i];t0=b[i]-(.05);sp=(3.0,4.6,4.6)[i];r=run(s);u=(t-t0)*sp
    c=wide(18*np.cos(t*.16));put(board(c,t,bat(r,G_FPS,u),bat(r,G_FPS,u+.5/24*sp)));curve(c,.8)
    text(f'pour number {i+2}',1500,560,34,'i',tW,1,'l');text('speeded up, same gold curve',1500,606,28,'i',tG,.9,'l')
# ============================================================ people
def people():
    def f():
        import json
        from PIL import Image
        D='../ref/lasers/web/a/' if os.path.exists('../ref/lasers/web/a/people.json') else '../data/people/'
        J=json.load(open(D+'people.json'));o=[]
        for v in range(8):
            n=J[v]['n']
            if os.path.exists(D+f'idle{v}.npz'): z=np.load(D+f'idle{v}.npz');p,nn,uv=z['p'],z['n'],z['uv']
            else:
                b=np.fromfile(D+f'p{v}.bin','f4');k=n*3*33;p=b[32*n*3:33*n*3].reshape(n,3);nn=b[k+32*n*3:k+33*n*3].reshape(n,3);uv=b[2*k:2*k+2*n].reshape(n,2)
                os.makedirs('../data/people',exist_ok=True);np.savez_compressed(f'../data/people/idle{v}.npz',p=p,n=nn,uv=uv)
            im=np.asarray(Image.open(D+f'p{v}.png').convert('RGBA'),'f4')/255;im=im.copy();im[...,:3]**=2.2;im[:,:im.shape[1]*2//3,3]=1
            p=p-np.array([0,p[:,1].min(),0]);h=p[:,1].max();p=p/h
            q_=nn/np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-6);o.append((rl.mesh(p,q_,uv,np.arange(n).reshape(-1,3)),rl.tex(im)))
        return o
    return lazy('people',f)
PGROUND=(.032,.040,.056)
TINT=((1,1,1),(.72,.80,1.),(1.,.80,.62))
def pmats(): return [mat(7,(1,1,1),.6,.25,people()[v][1]) for v in range(8)]+[mat(9,PGROUND,.6,.12,-1,9.)]+[mat(7,TINT[k],.6,.25,people()[v][1]) for k in(1,2) for v in range(4)]
LP=[light((-7,11,9),(0,1,-3),7,7,(16,14,12)),light((10,7,3),(0,1,-3),4,8,(5,6.5,9)),light((0,12,-14),(0,1,-4),14,4,(12,12,13))]
EP=genv((.02,.025,.04),(.045,.055,.08),(.02,.02,.025))
WHITE=0;PV=[.29,.29,.13,.29]
def crowd():
    def f():
        h=np.load('cache/women240.npy');b=np.floor((h-140)/2.5).astype(int);I=[];g=np.random.default_rng(2);cnt={}
        o=np.argsort(g.random(len(h)));K=[]
        for i in o:
            k=b[i];j=cnt.get(k,0);cnt[k]=j+1;v=g.choice(4,p=[.3,.3,.14,.26]) if WHITE<0 else g.choice(4,p=PV);tn=g.integers(0,3);x=(k-8.5)*.9+g.normal(0,.04);z=-j*.5+g.normal(0,.04);s=h[i]/100
            I.append((people()[v][0],v if tn==0 else 9+(tn-1)*4+v,x,z,s,g.uniform(-.25,.25)));K.append(k)
        return I,np.array(K),cnt
    return lazy('crowd',f)
gp=lambda:lazy('gp',lambda:rl.plane(60,60))
def s_crowd(t,u,lab):
    """u 0: standing among them, 1: seen from above"""
    I,K,cnt=crowd();ins=[inst(gp(),8,M())]
    for me,v,x,z,s,yw in I: ins.append(inst(me,v,M((x,0,z),rot((0,1,0),yw),(s,s,s))))
    e=u*u*(3-2*u);pos=np.array([-1.6,1.75,4.6])*(1-e)+np.array([0,20.,14.5])*e+np.array([0,4*np.sin(np.pi*e),4*np.sin(np.pi*e)]);tg=np.array([.4,1.25,-2])*(1-e)+np.array([0,0,-5.4])*e
    c=cam(pos,tg,38);Ls=[light((-13,22,12),(0,0,-8),12,12,(26,23,20)),light((20,12,-4),(0,0,-8),7,12,(10,13,18)),light((0,16,-34),(0,0,-8),24,7,(12,12,13))]
    put(pt(c,pmats(),ins,Ls,EP,None,t))
    if lab>0:
        for cm in range(140,186,10):
            X,Y,_=proj(c,[(((cm-140)/2.5-9)*.9,0,1.0)]);text(f'{cm} cm',X[0],Y[0]+26,28,'im',tW,lab,'m')
        x=np.linspace(-9.5,9.5,160);cc=161.9461917;sd=7.0
        h=np.load('cache/women240.npy');mu,sd=h.mean(),h.std();cm=(x+9)*2.5+140;y=len(h)*2.5/sd/np.sqrt(2*np.pi)*phi((cm-mu)/sd)
        X,Y,_=proj(c,np.stack([x*.9,0*x+.02,-(y-.5)*.5-.3],1));n=max(2,int(160*ss(0,1,lab)));P=np.stack([X,Y],1)[:n];line(P,np.array(GOLD_)*1.5*lab,3.2);line(P,np.array(GOLD_)*.14*lab,14)
    return c
def crowd_txt(a): text('240 women, picked at random from a US health survey',960,1032,28,'i',tG,a,'m')
def s_nudge(t):
    """one woman and the many small pushes on her height"""
    a=q('f1',1)-.2;b=q('f1',5)-.1
    ins=[inst(gp(),8,M()),inst(people()[1][0],1,M((-1.05,0,0),rot((0,1,0),.25),(1.75,)*3))]
    k=ss(a,b,t);c=cam((.1-.25*k,1.15,4.7-.35*k),(.12,.93,0),27);put(pt(c,pmats(),ins,LP,EP,None,t))
    g=np.random.default_rng(12);n=2600;st=g.choice([-1,1],n)*g.gamma(1.2,1,n);w=np.cumsum(st);w=w-np.linspace(0,1,n)*w[-1];h=1.619+w*.075/abs(w).max()+.131*np.linspace(0,1,n)
    u=np.clip((t-q('f1',2)+.5)/(q('f1',5)-q('f1',2)-.6),0,1);m=max(2,int(n*u**1.6));x=np.linspace(1.35,-.86,n)
    X0,Y0,_=proj(c,[(-.5,1.619,0)]);X1,_,_=proj(c,[(1.4,1.619,0)]);f=win(t,a+.7,b+1,.8,.3);line(np.array([[X0[0],Y0[0]],[X1[0],Y0[0]]]),np.array([.35,.4,.5])*f,1.2);text('average',X1[0]+12,Y0[0]+9,26,'i',tG,f,'l')
    SC=6. # height differences are magnified so they can be seen
    hh=1.619+(h-1.619)*1.;X,Y,_=proj(c,np.stack([x,h,0*x],1));P=np.stack([X,Y],1)
    if t>q('f1',2)-.5:
        i=np.arange(m-1);seg=np.stack([P[:-1],P[1:]],1)[:m-1];co=np.where((st[1:m]>0)[:,None,None],np.array(BLUE_)*1.2,np.array([1.,.42,.12])*1.2)*np.ones((1,2,1));line(seg,co,1.8)
        dots(P[m-1:m],16,np.array(GOLD_)*2.2);dots(P[m-1:m],5,(1,1,.9),3,1.)
    f=win(t,q('f1',3)+.2,b+1);text('each step up: a nudge taller',1260,470,30,'i',tCY,f,'l');f=win(t,q('f1',3)+.9,b+1);text('each step down: a nudge shorter',1260,512,30,'i',tAM,f,'l')
    f=win(t,q('f1',3)+1.4,b+1);text('12,111 places in our DNA found so far',1260,840,30,'i',tW,f,'l');f=win(t,q('f1',4)+.2,b+1);text('plus food, illness and chance',1260,882,30,'i',tW,f,'l');text('illustration, true to scale',1260,924,24,'i',tG,f,'l')
def s_giant(t):
    a=q('h2')-.3;ins=[inst(gp(),8,M()),inst(people()[4][0],4,M((-.75,0,0),rot((0,1,0),.15),(1.75,)*3)),inst(people()[6][0],6,M((.75,0,-.1),rot((0,1,0),-.15),(2.72,)*3))]
    k=ss(a,q('h3'),t);c=cam((.3-.5*k,1.25,7.0-.5*k),(0,1.42,0),29);put(pt(c,pmats(),ins,LP,EP,None,t))
    for x,h,s1,s2,w0,al in((-.75,1.75,'1.75 m','average American man',q('h2',1)+4.3,'r'),(.75,2.72,'2.72 m','the tallest person ever measured',q('h2',1)+.3,'l')):
        f=win(t,w0,1e3);sg=-1 if al=='r' else 1;X,Y,_=proj(c,[(x+sg*.55,0,0),(x+sg*.55,h,0)]);line(np.stack([X,Y],1),np.array(GOLD_)*.9*f,2.);line(np.array([[X[1]-22,Y[1]],[X[1]+22,Y[1]]]),np.array(GOLD_)*.9*f,2.);line(np.array([[X[0]-22,Y[0]],[X[0]+22,Y[0]]]),np.array(GOLD_)*.9*f,2.)
        text(s1,X[1]+sg*36,Y[1]+30,50,'cb',tW,f,al);text(s2,X[1]+sg*36,Y[1]+70,28,'i',tG,f,al)
        if al=='l': f=win(t,q('h2',1)+2.3,1e3);text('one big push:',X[1]+36,Y[1]+142,30,'i',tAM,f,'l');text('too much growth hormone',X[1]+36,Y[1]+182,30,'i',tAM,f,'l')
# ============================================================ Michelson's hundred measurements
MB=3.;MW=6.6 # ball radius, slot pitch (mm)
def mich():
    def f():
        v=np.array([int(l.split(',')[3]) for l in open('../data/morley.csv').read().split('\n')[1:101]]);b=np.clip((v-600)//50,0,9)
        cnt=np.zeros(10,int);h=np.zeros(100,int)
        for i,k in enumerate(b):h[i]=cnt[k];cnt[k]+=1
        I=[BD.B(0,82,-2,44,100,2,.6,5)]
        for k in range(11): I.append(BD.B((k-5)*MW,84,3,.25,84,3.2,.2,4))
        I+=[BD.B(0,-3.5,2,44,3.5,8,1,3),BD.B(-40.5,82,2,4.5,92,7,1,3),BD.B(40.5,82,2,4.5,92,7,1,3),BD.B(0,-17,0,600,10,300,1,7)];return v,b,h,cnt,rl.merge(I)
    return lazy('mich',f)
def s_mich(t,t0,T,c,txt=True):
    v,b,h,cnt,I=mich();ts=t0+T*np.linspace(0,1,100)**.85
    def P(t):
        p=np.zeros((100,4),'f4');p[:,3]=MB;p[:,2]=3.2;p[:,0]=(b-4.5)*MW;y1=MB+h*2*MB;s=t-ts;tf=np.sqrt(2*(182-y1)/900);y=np.where(s<0,1e4,np.where(s<tf,182-450*np.clip(s,0,9)**2,0));w=s-tf;tb=.13;y=np.where((s>=tf),y1+np.where(w<tb,4*2.*(w/tb)*(1-w/tb),0),y);p[:,1]=y;return p
    img=pt(c,BD.MATS,I,[light((-150,190,260),(0,80,0),130,170,(10,9,7.8)),light((210,90,150),(0,80,0),60,220,(4.2,5.2,7.2)),light((0,330,110),(0,80,0),220,80,(6,6,6)),light((-250,40,120),(0,60,0),60,160,(3,2.2,1.5))],EB,(P(t),P(t+.5/24),np.full(100,2,'i4')),t);put(img)
    if txt:
        for k,l in((1,'299,650'),(5,'299,850'),(9,'300,050')):
            X,Y,_=proj(c,[((k-5)*MW,-3.6,10.2)]);text(l,X[0],Y[0]+9,25,'im',(1.,.90,.72),1,'m')
    return ts
def s_f2(t):
    a=q('f2')-.3;t0=q('f2',1)+.6;T=q('f2',3)-t0+.6;k=ss(a,q('g1'),t);c=cam((34-50*k,96,366-16*k),(0,83,0),33);s_mich(t,t0,T,c)
    f=win(t,q('f2',1)+.3,q('g1')-.2);text('Albert Michelson, 1879',1360,330,42,'cb',tW,f,'l');text('100 real measurements',1360,376,28,'i',tG,f,'l')
    f=win(t,q('f2',3)-.2,q('g1')-.2);z=mich()[3];x=np.linspace(-33,33,150);mu,sd=852.4,79.01;kms=(x/MW+5)*50+600;y=100*50/sd/np.sqrt(2*np.pi)*phi((kms-mu)/sd)*2*MB;X,Y,_=proj(c,np.stack([x,y,0*x+7],1));P=np.stack([X,Y],1);line(P,np.array(GOLD_)*1.5*f,3.);line(P,np.array(GOLD_)*.14*f,13)
    f=win(t,q('f2',3)+.3,q('g1')-.2);text('His average was still about 120 too high.',1360,560,26,'i',tG,f,'l');text('One error shared by every try',1360,594,26,'i',tG,f,'l');text('does not cancel.',1360,628,26,'i',tG,f,'l')
    f=win(t,q('f2',1)+1.2,q('g1')-.2);text('one ball each, sorted by the',1360,412,28,'i',tG,f,'l');text('speed he got, in km per second',1360,448,28,'i',tG,f,'l')
# ============================================================ dust
def s_dust(t):
    a=q('b1',3)-.2;bg((.012,.045,.075),(.002,.008,.018),(.5,.6));n=2600;D=lazy('dust',lambda:np.cumsum(np.random.default_rng(3).normal(size=(260,n,2)),0));f=np.clip((t-a)*24*1.0+3,1,258.9);i=int(f);p=D[i]+(D[i+1]-D[i])*(f-i);sc=13.
    P=np.stack([960+p[:,0]*sc,400+p[:,1]*sc*.72],1);dots(P,7,np.array([.55,.85,1.])*.22);dots(P,2.2,np.array([.8,.95,1.])*.8,3)
    e=np.linspace(-880,880,45);H=np.histogram(P[:,0]-960,e)[0]/n;h=H*2300;f2=ss(a+.5,a+1.3,t)
    for k in range(44):
        x=960+e[k];w=e[1]-e[0];fill(np.array([[x+2,980-h[k]*f2],[x+w-2,980-h[k]*f2]]),np.array([[x+2,980],[x+w-2,980]]),np.array((.3,.62,1.))*.42,1.)
    sd=np.sqrt(f+1)*sc;x=np.linspace(-880,880,200);y=2300*(e[1]-e[0])/sd/np.sqrt(2*np.pi)*phi(x/sd);L=np.stack([960+x,980-y*f2],1);line(L,np.array(GOLD_)*1.4*f2,3);line(L,np.array(GOLD_)*.12*f2,13)
    text('specks set free at one spot, simulated',960,1032,28,'i',tG,win(t,a+.3,999),'m')
def s_b0(t): # name of the curve over the finished pile
    r=run(14)[-1];k=t-q('b1');c=cam((18*np.cos(t*.16)-0*k,-70-36*ss(0,3,k),505-130*ss(0,3.5,k)),(0,-72-62*ss(0,3,k),0),32);put(board(c,t,r,r));curve(c,1.);
    X,Y,_=proj(c,[(24,BD.YB+90,5)]);text('the bell curve',1440,420,64,'cb',GOLD_,win(t,q('b1')+.3,999),'l')
def s_b2(t):
    a=q('b2')-.25;bg();x=np.linspace(-4,4,300);T=[('balls through pegs',(1.,.74,.36),-560,.85,300),("people's heights",(.45,.78,1.),0,1.15,300),('drifting dust',(.4,1.,.55),560,.9,300)]
    k=ss(q('b2',0,1)-.2,q('c1')-.35,t);f=ss(a,a+.5,t)
    for nm,co,dx,w,h in T:
        X=960+dx*(1-k)+x*(62*w*(1-k)+95*k);Y=690-(h*(1-k)+380*k)*phi(x);line(np.stack([X,Y],1),np.array(co)*1.3*f,3.2);line(np.stack([X,Y],1),np.array(co)*.12*f,14);text(nm,960+dx,760,30,'i',tW,f*(1-ss(0,.4,k)),'m')
# ============================================================ the small board, ways
PX=92.;TX,TY=960.,130.;RY=60.
def smats(): return [mat(3,(.055,.028,.016),.38,.5,-1,.035),mat(1,(.93,.68,.34),.2),mat(5,(.016,.038,.068),.9,.15,-1,3.),mat(1,(.93,.68,.34),.3)]
def small(): # straight-on board; 1 unit = 1 px /10 at z=0 seen from far away
    def f():
        s=.1;pg=lathe([(0,3.4),(.45,3.3),(.75,3.05),(.9,2.7),(.9,0)],36);I=[inst(rbox(130,80,1,.3),2,M((0,0,-1)))]
        for r in range(10):
            for j in range(r+1): I.append(inst(pg,1,M((((j-r/2)*PX)*s,(540-TY-r*RY)*s,0),BD.ROTX)))
        for j in range(12): I.append(inst(rbox(.22,9.6,1.6,.15),3,M(((j-5.5)*PX*s,(540-(TY+10*RY+128))*s,1.6))))
        I.append(inst(rbox(6*PX*s,.35,1.7,.2),3,M((0,(540-(TY+10*RY+226))*s,1.7))))
        D=900.;c=cam((0,0,D),(0,0,0),2*np.degrees(np.arctan(54/D)));L=[light((-120,90,160),(0,0,0),90,90,(9,8.2,7)),light((140,20,120),(0,0,0),50,120,(4,5,7)),light((0,150,60),(0,0,0),180,40,(5,5,5))]
        fn='cache/small.npy'
        if not os.path.exists(fn): np.save(f'cache/small{os.getpid()}.npy',render(c,smats(),I,L,EB,None,48,5,1920,1080));os.replace(f'cache/small{os.getpid()}.npy',fn)
        return np.load(fn)
    return lazy('small',f)
def path(st):
    """glowing route of one ball: hops from peg to peg. st: list of 0/1. returns (n,2) px"""
    P=[];x=0.;y=0.;u=np.linspace(0,1,9)[:-1]
    P.append(np.array([[TX,TY-70],[TX,TY-18]]))
    for r,s in enumerate(st):
        d=(1 if s else -1)*.5*PX;P.append(np.stack([TX+x+d*u,TY-14+r*RY-13*4*u*(1-u)*(1-.35*u)+RY*u*u],1));x+=d
    P.append(np.array([[TX+x,TY-14+10*RY],[TX+x,TY+10*RY+210]]));return np.concatenate(P)
def allpaths():
    def f():
        B=((np.arange(1024)[:,None]>>np.arange(10))&1);return B,np.stack([path(b) for b in B])
    return lazy('paths',f)
def s_ways(t,end=False):
    put(small(),1.);B,P=allpaths();n=P.shape[1];k=B.sum(1);a=q('c1',1);NW=[comb(10,i) for i in range(11)];by=TY+10*RY+214
    def bar(i,h,al=1.):
        x=TX+(i-5)*PX;fill(np.array([[x-30,by-h],[x+30,by-h]]),np.array([[x-30,by],[x+30,by]]),np.array(GOLD_)*.75*al,1.)
    # far right route
    f=1-ss(q('c2',1)+.2,q('c2',1)+1,t)
    if t<q('c2',1)+1 and t>a:
        m=int(np.clip((t-a-.2)/3.2,0,1)*n);L=P[1023][:max(2,m)];line(L,np.array([1.,.42,.10])*2.*f,4);line(L,np.array([1.,.42,.10])*.22*f,16);dots(L[-1:],24,np.array([1.,.6,.2])*1.5*f)
    f1=win(t,q('c1',2),q('c4')+0.,.4,.4);text('1 way',TX+5*PX+78,by-70,46,'cb',tAM,f1,'l')
    cnt=0
    M5=np.where(k==5)[0];M5=M5[np.argsort(np.random.default_rng(1).random(252))]
    if t>q('c2')-.1 and t<q('c4')+1.5:
        f=1-ss(q('c4'),q('c4')+1.2,t)*.75
        if t<q('c2',1): # a few routes one at a time
            i=int((t-q('c2'))/1.15);i=min(i,3);u=np.clip(((t-q('c2'))-i*1.15)/.95,0,1)
            for j in range(i+1):
                L=P[M5[j]][:max(2,int(n*(u if j==i else 1)))];line(L,np.array(BLUE_)*(1.7 if j==i else .5),3.2);line(L,np.array(BLUE_)*(.18 if j==i else .04),13)
                if j==i:dots(L[-1:],22,np.array(BLUE_)*1.6)
            cnt=i+1 if u>.95 else i
        else:
            u=ss(0,1,(t-q('c2',1))/2.6);cnt=int(round(4+248*u));L=P[M5[:cnt]];line(L,np.array(BLUE_)*(.03+.25/np.sqrt(cnt))*f,2.4);nw=P[M5[max(0,cnt-6):cnt]] if cnt<252 else L[:0]
            if len(nw):line(nw,np.array(BLUE_)*.8,3)
        ff=win(t,q('c2',0)+1.1,q('c4')+0.,.4,.4);text(f'{cnt} way'+('s' if cnt!=1 else ''),310,by-110,58,'cb',tCY,ff,'m');text('to the middle',310,by-68,28,'i',tG,ff,'m')
    if t>q('c4')-.1:
        f=ss(q('c4'),q('c4')+1.6,t);line(P,np.array(BLUE_)*.008*f,2.)
        for i in range(11):
            u=ss(q('c4')+.1+.06*abs(i-5),q('c4')+1.5+.06*abs(i-5),t);h=NW[i]/252*190*u;bar(i,h);text(str(NW[i]),TX+(i-5)*PX,by+38,27,'im',tW,u,'m')
        text('ways into each slot',TX+6*PX+20,by+38,26,'i',tG,win(t,q('c4')+.8,999),'l')
# ============================================================ random walks
NWK=2400;NS=100
def walks(): return lazy('walks',lambda:np.concatenate([np.zeros((NWK,1)),np.cumsum(np.random.default_rng(21).choice([-1,1],(NWK,NS)),1)],1))
def s_walk(t):
    a=q('d1')-.1;b=q('d1',1);k=ss(a,b+.2,t);im=small();bg()
    B,P=allpaths();ang=k*np.pi/2;ce=np.array([TX,TY+5*RY])
    # the board turns by a quarter; routes stay lit while the wood fades
    if k<1:
        from scipy.ndimage import affine_transform
        c_,s_=np.cos(ang),np.sin(ang);z=1+.0*k;Rm=np.array([[c_,s_],[-s_,c_]]) # output(y,x)->input
        o=np.array([540.,960.]);im2=np.stack([affine_transform(im[::2,::2,j],Rm,o/2-Rm@(o/2),order=1,mode='nearest') for j in range(3)],2);put(im2.astype('f4'),(1-ss(.25,1.,k)));v=ss(.25,1.,k);add();ctx.blend_func=(moderngl.ONE,moderngl.ONE);bgp(fb,a=tuple(x*v for x in(.010,.018,.036)),b=tuple(x*v for x in(.002,.003,.007)),c=(.5,.55));fb.use();add()
    def tr(xy): # rotate counter-clockwise on screen about the centre: down -> right
        d=xy-np.array([960.,540.]);c_,s_=np.cos(ang),np.sin(ang);return np.stack([960+d[...,0]*c_+d[...,1]*s_,540-d[...,0]*s_+d[...,1]*c_],-1)
    g=ss(b+.0,b+1.2,t)
    fo=1-ss(a+.05,a+.7,t) # the bars and their numbers fade as the board starts to turn
    if fo>0:
        by=TY+10*RY+214
        for i in range(11):
            x=TX+(i-5)*PX;h=comb(10,i)/252*190;fill(tr(np.array([[x-30,by-h],[x+30,by-h]])),tr(np.array([[x-30,by],[x+30,by]])),np.array(GOLD_)*.75*fo,1.);text(str(comb(10,i)),x,by+38,27,'im',tW,1-ss(a,a+.35,t),'m')
        text('ways into each slot',TX+6*PX+20,by+38,26,'i',tG,1-ss(a,a+.35,t),'l')
    f=(1-g)*(.6+.4*(1-k));line(tr(P),np.array(BLUE_)*.008*(f+.4*(1-g)),2.)
    if g>0:
        W_=walks();x0,x1=230.,1500.;sx=(x1-x0)/NS;sy=15.5;yc=520.
        axis=np.array([.3,.36,.46])*.8*g;line(np.array([[x0,yc],[x1+40,yc]]),axis,1.)
        def wl(i,m): return np.stack([x0+np.arange(m+1)*sx,yc-W_[i][:m+1]*sy],1)
        # one walker, coin by coin
        T1=b+.3;T2=q('d2',1)-.1;u=np.clip((t-T1)/(T2-T1),0,1);m=u**1.5*NS;mi=int(m)
        if t>=T2-.0:
            v=np.clip((t-T2)/2.6,0,1);mm=v*NS;ii=int(mm);X=x0+np.arange(ii+1)*sx
            if ii>0:
                L=np.stack([np.broadcast_to(X,(NWK,ii+1)),yc-W_[:,:ii+1]*sy],-1);jit=(np.random.default_rng(5).uniform(-6,6,NWK))[:,None];L=L.copy();L[...,1]+=jit*np.minimum(1,np.arange(ii+1)/6);line(L[1:],np.array(BLUE_)*.013,1.5)
                if v<1:dots(L[1:,-1],4,np.array(BLUE_)*.12)
            h=ss(.0,1.2,t-T2-2.5);H=np.bincount(((W_[:,NS]+60)//2).astype(int),minlength=61)
            for j in range(61):
                y=yc-(j*2-60)*sy
                if H[j]: fill(np.array([[1530,y-13],[1530+H[j]*1.45*h,y-13]]),np.array([[1530,y+13],[1530+H[j]*1.45*h,y+13]]),np.array(GOLD_)*.65,1.)
            if h>0:
                yy=np.linspace(-32,32,160);cx=1530+NWK*2/10/np.sqrt(2*np.pi)*phi(yy/10)*1.45*h;L=np.stack([cx,yc-yy*sy],1);line(L,np.array(GOLD_)*1.6*h,3.);line(L,np.array(GOLD_)*.14*h,13)
            text('2,400 walkers, 100 coin tosses each',230,1000,28,'i',tG,win(t,T2+.3,999),'l')
        fr=m-mi;L=wl(7,min(mi,NS));e=wl(7,min(mi+1,NS))[-1];L=np.concatenate([L,(L[-1]+(e-L[-1])*fr)[None]]);ca=np.array([1.,.45,.10]);line(L,ca*1.9*g,3.4);line(L,ca*.2*g,14);dots(L[-1:],24,ca*2*g)
        f=win(t,T1,q('d2')+1.5);text('heads: one step up',x0,300-60,30,'i',tW,f,'l');text('tails: one step down',x0,300-20,30,'i',tW,f,'l')
        text('steps',x1-10,yc+34,24,'i',tG,g*.8*(1-ss(T2,T2+.5,t)),'r')
# ============================================================ dice
DM=[mat(3,(.10,.05,.026),.30,.7,-1,.30),mat(1,(.93,.68,.34),.26),mat(4,(.82,.79,.72),.16,1.,-1,1,6,2,5,3,4,.02),mat(1,(.95,.20,.12),.26),mat(4,(.52,.02,.025),.14,1.,-1,1,6,1,6,2,1,.80),mat(9,(.02,.028,.045),.8,.1,-1,.2)]
DL=[light((-24,34,16),(0,1,-2),18,18,(8.5,7.7,6.7)),light((30,20,14),(0,1,-2),8,20,(3.6,4.6,6.4)),light((0,26,-26),(0,1,0),36,8,(6,6,6.4)),light((0,12,44),(0,3,0),40,8,(1.6,1.5,1.4))]
ED=genv((.03,.035,.05),(.022,.026,.036),(.01,.008,.006))
def Q2R(w,x,y,z): # mujoco z-up (x right, y away) -> ours y-up (z towards viewer)
    R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]);C_=np.array([[1,0,0],[0,0,1],[0,-1,0]]);return C_@R@C_.T
def dset(n): return lazy('dz'+n,lambda:(lambda z:(z['p'],float(z['t0'])))(np.load(f'cache/dice{n}.npz')))
def dm(): return lazy('dm',lambda:rbox(1,1,1,.17,5))
def dinst(n,t,ma,sel=None):
    p,t0=dset(n);o=[]
    def at(s):
        f=np.clip((s-t0)*48,0,len(p)-1.001);i=int(f);w=f-i;a,b=p[i],p[i+1];sg=np.sign((a[:,3:]*b[:,3:]).sum(1,keepdims=True));qd=a[:,3:]*(1-w)+b[:,3:]*sg*w;qd/=np.linalg.norm(qd,axis=1,keepdims=True)+1e-9;return a[:,:3]*(1-w)+b[:,:3]*w,qd,a[:,1]>900
    A,B_=at(t),at(t+.5/24)
    for i in range(p.shape[1]):
        if A[2][i]:continue
        m=[M((s[0][i][0],s[0][i][2],-s[0][i][1]),Q2R(*s[1][i]),(.8,)*3) for s in(A,B_)];o.append(inst(dm(),ma,*m))
    return o
def dist(faces,n):
    p=np.zeros(max(faces)+1);
    for f in faces:p[f]+=1/len(faces)
    r=np.ones(1)
    for _ in range(n): r=np.convolve(r,p)
    return r
STD=[1,2,3,4,5,6];CRK=[1,1,1,2,6,6]
def bars(kind,n):
    """exact chances for the total of n dice: x positions, heights 0..1, totals"""
    def f():
        F=STD if kind=='A' else CRK;r=dist(F,n);tot=np.arange(n*min(F),n*max(F)+1);v=r[tot]
        if n>=10:
            mu=(tot*v).sum();sd=np.sqrt(((tot-mu)**2*v).sum());k=abs(tot-mu)<4.0*sd;tot,v=tot[k],v[k]
        return tot,v
    return lazy(f'bars{kind}{n}',f)
HW=13.5
def columns(kind,n,g,ma):
    tot,v=bars(kind,n);w=2*HW/max(len(tot),11 if n>1 else 9);hm=7.6 if n>1 else 3.6;x=(np.arange(len(tot))-(len(tot)-1)/2)*w;me=lazy(f'bx{len(tot)}{n>1}',lambda:rbox(w*.42,.5,min(.7,w*.42),min(.1,w*.12)));o=[]
    for i in range(len(tot)):
        h=v[i]/v.max()*hm*g
        if h>.004:o.append(inst(me,ma,M((x[i],h/2,-3.6),None,(1,h,1))))
    return o,x,tot,v/v.max()*hm*g,w
def STA(): return [(q('e2')+1.1,1),(q('e3')+.7,2),(q('e4')+.35,3),(q('e4',1)+.25,5),(q('e4',2)+.25,10)]
def STB(): return [(q('e5',2)-.2,1),(q('e6')+.5,3),(q('e6',1)+.25,10),(q('e6',2)+.3,50)]
def s_dice(t,kind):
    S=STA() if kind=='A' else STB();cur=None;g=0
    for i,(s,n) in enumerate(S):
        if t>=s:cur=i
    ins=[inst(rbox_t(),0,M((0,-1,0))),inst(rbox_w(),5,M((0,20,-40)))];lab=None
    if cur is not None:
        s,n=S[cur];g=ss(s+(.22 if cur else 0),s+.85,t)
        if cur and t<s+.25: n=S[cur-1][1];g=1-ss(s,s+.22,t)
        C_,x,tot,h,w=columns(kind,n,g,1 if kind=='A' else 3);ins+=C_;lab=(n,x,tot,h,w)
    ins+=dinst(kind,t,2 if kind=='A' else 4)
    a=S[0][0]
    if kind=='A': u=ss(q('e2')+.4,q('e2')+1.8,t);v=ss(q('e4',2),q('e5')-.2,t)
    else: u=ss(q('e5',1,1)-.6,q('e5',2)+.5,t);v=ss(q('e6',2),q('e7'),t)
    dp=dset(kind)[0];dr=dp[int((q('e2' if kind=='A' else 'e5',0 if kind=='A' else 2)+.3-dset(kind)[1])*48),0,:3];dr=np.array([dr[0],.9,-dr[1]])
    pos=(dr+np.array([3.,6.,11.5]))*(1-u)+np.array([1.8-2.6*v,13.2,31-1.5*v])*u;tg=(dr+np.array([-.6,.3,0]))*(1-u)+np.array([0,2.6,-1.])*u;c=cam(pos,tg,33);put(pt(c,DM,ins,DL,ED,None,t))
    if lab:
        n,x,tot,h,w=lab;k=1 if len(x)<=16 else 5 if len(x)<60 else 20
        for i in range(len(x)):
            if tot[i]%k==0 or (len(x)<=16): X,Y,_=proj(c,[(x[i],0,-2.75)]);text(str(tot[i]),X[0],Y[0]+20,25 if len(x)>11 else 30,'im',tW,g,'m')
        nm='total of '+{1:'one die',2:'two dice',3:'three dice',5:'five dice',10:'ten dice'}[n] if kind=='A' else {1:'one roll',3:'three rolls added',10:'ten rolls added',50:'fifty rolls added'}[n]
        text(nm,130,150,52,'cb',tW,g,'l');text('height = chance of each total',130,196,28,'i',tG,g*(.9),'l')
        if n>=10:
            v_=bars(kind,n)[1];mu=(tot*v_).sum()/v_.sum();sd=np.sqrt(((tot-mu)**2*v_).sum()/v_.sum());hh=np.linspace(tot[0]-.5,tot[-1]+.5,200);f=ss(.0,1,t-S[cur][0]-.9) if cur==len(S)-1 or n==10 and kind=='A' else 0
            if f>0:
                X,Y,_=proj(c,np.stack([x[0]+(hh-tot[0])*w,1/sd/np.sqrt(2*np.pi)/v_.max()*7.6*phi((hh-mu)/sd)*v_.sum()+.04,0*hh-3.],1));m=max(2,int(200*f));P=np.stack([X,Y],1)[:m];line(P,np.array(GOLD_)*1.7,3.);line(P,np.array(GOLD_)*.15,13)
        if n==2:
            f=win(t,q('e3',1)+.7,S[2][0],.4,.3);X,Y,_=proj(c,[(x[5],h[5],-3.6)]);text('6 ways',X[0],Y[0]-26,34,'ib',GOLD_,f*g,'m');f=win(t,q('e3',1)+2.6,S[2][0],.4,.3);X,Y,_=proj(c,[(x[10],h[10],-3.6)]);text('1 way',X[0],Y[0]-26,34,'ib',GOLD_,f*g,'m')
    if kind=='B':
        f=win(t,q('e5',1)+.6,q('e5',2)-.5);text('the crooked die',130,150,52,'cb',tW,f,'l');text('faces: 1  1  1  2  6  6',130,198,32,'i',tG,f,'l')
rbox_t=lambda:lazy('tb',lambda:rbox(80,1,44,.2));rbox_w=lambda:lazy('wl',lambda:rbox(120,60,1,.2))
# --- why the middle wins: ten dice in a row
FQ={1:rot((0,0,1),-np.pi/2)@np.eye(3)}
def top(v): # rotation that brings value v to face the viewer (+z). faces +x1 -x6 +y2 -y5 +z3 -z4
    return {3:np.eye(3),4:rot((0,1,0),np.pi),1:rot((0,1,0),-np.pi/2),6:rot((0,1,0),np.pi/2),2:rot((1,0,0),np.pi/2),5:rot((1,0,0),-np.pi/2)}[v]
def combos():
    def f():
        g=np.random.default_rng(9);o=[]
        while len(o)<60:
            v=g.integers(1,7,10)
            if v.sum()==35:o.append(v)
        return o
    return lazy('combos',f)
def s_mix(t):
    a=q('e7')-.2;b=q('e7',2)-.15;ins=[inst(rbox_t(),0,M((0,-1,0))),inst(rbox_w(),5,M((0,20,-40)))];CO=combos();six=np.full(10,6);start=np.array([3,1,5,2,6,4,2,5,1,4])
    def st(t):
        # sequence of settings with turn times
        tm=[(q('e7',1)+.7,six)]+[(b+.25+i*.42,CO[i]) for i in range(11)];cur=start;R=[top(v) for v in cur]
        for s,v in tm:
            if t<s:break
            for j in range(10):
                u=ss(0,.30,t-s-j*.012)
                if v[j]!=cur[j]:
                    A,B_=R0(cur[j]),R0(v[j]);D=B_@A.T;ang=np.arccos(np.clip((np.trace(D)-1)/2,-1,1));ax=np.array([D[2,1]-D[1,2],D[0,2]-D[2,0],D[1,0]-D[0,1]])
                    if np.linalg.norm(ax)<1e-6: ax=np.array([0,1.,0]) if abs((rot((0,1,0),np.pi)@A-B_)).max()<1e-6 else np.array([1.,0,0]) if abs((rot((1,0,0),np.pi)@A-B_)).max()<1e-6 else np.array([0,0,1.])
                    R[j]=rot(ax,ang*u)@A
            cur=v
        return R,cur
    R0=top;A,cv=st(t);B_,_=st(t+.5/24)
    for j in range(10): p=((j-4.5)*2.15,1.55,0);ins.append(inst(dm(),2,M(p,A[j],(.8,)*3),M(p,B_[j],(.8,)*3)))
    k=ss(a,q('e8'),t);c=cam((3.2-5*k,3.6,29-2*k),(0,2.1,0),30);put(pt(c,DM,ins,DL,ED,None,t))
    w=ways10();f=win(t,q('e7',1)+1.0,b);text('total 60',960,215,64,'cb',tW,f,'m');text('only 1 way',960,275,36,'im',tAM,f,'m')
    f=win(t,b+.6,999);text('total 35',960,215,64,'cb',tW,f,'m');text(f'{w:,} ways',960,275,36,'im',tCY,f,'m')
def ways10(): return lazy('w10',lambda:int(round(dist(STD,10)[35]*6**10)))
# --- details wash away
def s_wash(t):
    bg();a=q('e8')-.2;f=ss(a,a+.7,t)
    # number added up grows from 1 to 200
    u=np.clip((t-q('e8')-1.0)/(q('e8',3)-q('e8')-1.4),0,1);N=int(round(np.exp(np.log(200)*u**1.15)));K=[([0,1],'coin tosses',GOLD_,-1),(STD,'dice',BLUE_,0),(CRK,'crooked dice',(1.,.36,.20),1)]
    m=ss(q('e8',3)-.7,q('e8',3)+.4,t)
    for F,nm,co,s in K:
        r=dist(F,N);x=np.arange(len(r));k=r>1e-9;mu=(x*r).sum();sd=np.sqrt(((x-mu)**2*r).sum())
        # step outline; heights are chance per unit of spread, averaged over the lattice step (1)
        nzr=np.where(r>1e-12)[0];j=np.arange(max(nzr[0],int(mu-4.2*sd)-1),min(nzr[-1]+1,int(mu+4.2*sd)+2));e=np.stack([j-.5,j+.5],1).ravel();h=np.repeat(r[j],2)*sd
        e=np.concatenate([[e[0]],e,[e[-1]]]);h=np.concatenate([[0],h,[0]]);z=(e-mu)/sd;cx=960+s*600*(1-m);sc=(66*(1-m)+190*m);H=430*(1-m)+1000*m
        X=cx+z*sc;Y=760-h*H*(1 if N>1 else 1);P=np.stack([X,Y],1);line(np.stack([P[:-1],P[1:]],1),np.array(co)*1.3*f,2.8);line(np.stack([P[:-1],P[1:]],1),np.array(co)*.10*f,12);line(np.array([[cx-4.2*sc,760],[cx+4.2*sc,760]]),np.array([.3,.36,.46])*.7*f,1.)
        text(nm,cx,815,32,'i',tW,f*(1-ss(0,.3,m)),'m')
    text('added up' if N>1 else 'just one',960,190,30,'i',tG,f,'m');text(f'{N}',960,265,72,'cb',tW,f,'m')
    text('widths and heights rescaled to match',960,1010,26,'i',tG,f,'m')
# ============================================================ the more luck, the less it matters
def tosses():
    def f():
        g=np.random.default_rng(77);pts=np.unique(np.round(np.logspace(1.3,6,260)).astype(int));k=np.zeros((90,len(pts)));c=np.zeros(90);p=0
        for i,n in enumerate(pts): c=c+g.binomial(n-p,.5,90);k[:,i]=c/n;p=n
        return pts,k
    return lazy('tos',f)
def s_law(t):
    a=q('g1')-.2;bg();n,k=tosses();x0,x1=300,1640;X=lambda m:x0+(np.log10(m)-1)/5*(x1-x0);Y=lambda s:570-(s-.5)*1330;f=ss(a,a+.6,t)
    for s in(.2,.3,.4,.5,.6,.7,.8): line(np.array([[x0,Y(s)],[x1,Y(s)]]),np.array([.22,.27,.36])*(1.3 if s==.5 else .5)*f,1.);text(f'{int(s*100)}%',x0-24,Y(s)+9,26,'i',tG,f,'r')
    for m,l in((10,'10'),(100,'100'),(1000,'1,000'),(1e4,'10,000'),(1e5,'100,000'),(1e6,'1,000,000')): text(l,X(m),1030,27,'i',tW,f,'m')
    text('share of heads',x0-120,100,28,'i',tG,f,'l');text('coin tosses',x1-90,1030-40,26,'i',tG,f,'m')
    u=np.interp(t,[q('g1')+.3,q('g1',1)+.2,q('g2')+.4,q('g2',0,1),q('g2',1)+.2,q('g2',1)+2.2],[0,.12,.2,.24,.4,1]);m=max(2,int(u*len(n)))
    L=np.stack([np.broadcast_to(X(n[:m]),(90,m)),Y(k[:,:m])],-1);line(L,np.array(BLUE_)*.16,1.5);line(L[:3],np.array(BLUE_)*.5,2.)
    if m<len(n):dots(L[:,-1],8,np.array(BLUE_)*.6)
    s=.98/np.sqrt(np.array([100,1e6]))
    for (m_,d,l1,l2,w0,w1) in((100,s[0],'60%','40%',q('g2')+1.4,q('g3')-.2),(1e6,s[1],'50.1%','49.9%',q('g2',1)+2.0,q('g3')-.2)):
        g=win(t,w0,w1);xx=X(m_)+(0 if m_==100 else 14);gg=np.array(GOLD_)*1.6*g;d=max(d,.0033)
        for sg in(-1,1): line(np.array([[xx-20,Y(.5+sg*d)],[xx+20,Y(.5+sg*d)]]),gg,3)
        line(np.array([[xx,Y(.5-d)],[xx,Y(.5+d)]]),gg,2.4)
        text(l1,xx+34,Y(.5+d)+(-10 if m_==100 else -14),38,'cb',GOLD_,g,'l');text(l2,xx+34,Y(.5-d)+(38 if m_==100 else 40),38,'cb',GOLD_,g,'l')
    text('90 people tossing coins. The gold marks hold 19 out of 20 of them.',1040,72,28,'i',tG,win(t,q('g2')+.5,q('g3')-.2),'m')
# ============================================================ roulette
NUM=[0,28,9,26,30,11,7,20,32,17,5,22,34,15,3,24,36,13,1,'00',27,10,25,29,12,8,19,31,18,6,21,33,16,4,23,35,14,2];RED={1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36}
def wheel():
    def f():
        from PIL import Image,ImageDraw,ImageFont
        w,h=38*110,220;im=Image.new('RGB',(w,h));d=ImageDraw.Draw(im);ft=ImageFont.truetype('fonts/inter-latin-600-normal.ttf',74)
        for i,n in enumerate(NUM):
            co=(20,120,50) if n in(0,'00') else (170,18,22) if n in RED else (14,14,16);d.rectangle([i*110,0,i*110+109,h],fill=co);d.rectangle([i*110-2,0,i*110+2,h],fill=(200,160,80))
            tl=Image.new('L',(110,110));ImageDraw.Draw(tl).text((55,55),str(n),font=ft,fill=255,anchor='mm');tl=tl.transpose(Image.FLIP_LEFT_RIGHT);im.paste((235,232,220),(i*110,55),tl)
        T=rl.tex((np.asarray(im,'f4')/255)**2.2)
        ring=lathe([(19.2,.9),(15.8,.15)],152);pocket=lathe([(15.8,.15),(15.7,-1.0),(12.2,-1.1)],152)
        im2=im.resize((38*110,8));T2=rl.tex((np.asarray(im2.crop((0,0,w,1)).resize((38*20,2)),'f4')/255)**2.2)
        bowl=lathe([(30,-3),(30,3.6),(29,4.4),(27.8,4.2),(26.5,3.2),(20.2,1.1),(19.5,.9),(19.4,-1)],160);cone=lathe([(12.2,-1.1),(12.0,-.4),(4,2.1),(2.6,2.6)],120);sp=lathe([(2.6,2.4),(2.4,3.4),(1.2,4),(1,6.4),(1.7,7.),(1.7,7.8),(1.,8.4),(0,8.6)],60)
        fr=rbox(1.75,.62,.09,.05);arm=lathe([(0,4),(.35,3.9),(.42,3.6),(.3,3.2),(.3,0)],24);df=rbox(1.0,.3,.35,.25)
        return T,T2,ring,pocket,bowl,cone,sp,fr,arm,df
    return lazy('wheel',f)
def s_wheel(t):
    a=q('g3')-.3;T,T2,ring,pocket,bowl,cone,sp,fr,arm,df=wheel()
    MT=[mat(3,(.16,.062,.026),.18,1,-1,.25),mat(0,(1,1,1),.22,1,T),mat(0,(1,1,1),.35,.7,T2),mat(1,(.95,.72,.38),.16),mat(0,(.92,.90,.86),.12,1),mat(5,(.010,.075,.045),.95,.1,-1,3.)]
    Ls=[light((-40,70,20),(0,0,0),36,36,(9,8.2,7.2)),light((60,34,-10),(0,0,0),16,40,(4,5,7)),light((0,40,-70),(0,0,0),60,16,(6,6,6))]
    def th(t): return -.9*(t-a)
    w2=2*np.pi/38;kst=NUM.index(17);tl=q('g3',1)+.75 # ball drops into its pocket
    def ball(t):
        s=t-tl
        if s<0: r=np.interp(s,[-9,-1.5,-.75,-.3,0],[27.0,26.9,22.5,17.5,14.1]);y=np.interp(r,[14,15.8,19.4,26.5,27.2],[-.4,.9,1.7,4.0,4.5])+(1.3*abs(np.sin(s*13))*ss(-1.1,-.7,s)*(1-ss(-.12,0,s)));an=th(tl)+(kst+.5)*w2-(-s*4.6+.22*0-(.0));return np.array([r*np.cos(an),y,r*np.sin(an)])
        an=th(t)+(kst+.5)*w2;return np.array([14.0*np.cos(an),-.45,14.0*np.sin(an)])
    def Rz(t): return rot((0,1,0),-th(t))
    ins=[inst(gp(),5,M((0,-3,0),None,(8,1,8))),inst(bowl,0,M())]
    A,B_=Rz(t),Rz(t+.5/24)
    for me,ma in((ring,1),(pocket,2),(cone,0),(sp,3)): ins.append(inst(me,ma,M((0,0,0),A),M((0,0,0),B_)))
    for i in range(38):
        r=rot((0,1,0),-i*w2);ins.append(inst(fr,3,M(A@r@np.array([14.,-.45,0]),A@r),M(B_@r@np.array([14.,-.45,0]),B_@r)))
    for i in range(4):
        r=rot((0,1,0),i*np.pi/2)@rot((0,0,1),-1.35);ins.append(inst(arm,3,M(A@np.array([0,5.4,0]),A@r),M(B_@np.array([0,5.4,0]),B_@r)))
    for i in range(8):
        an=i*np.pi/4+.2;ins.append(inst(df,3,M((23.4*np.cos(an),2.45,23.4*np.sin(an)),rot((0,1,0),-an+(np.pi/2 if i%2 else 0))@rot((0,0,1),.0))))
    b0=np.array([[*ball(t),.95]],'f4');b1=np.array([[*ball(t+.5/24),.95]],'f4')
    k=ss(a,q('h1'),t);c=cam((-16+12*k,31-2*k,40-3*k),(-3-3*k,-1,0),32);put(pt(c,MT,ins,Ls,ED,(b0,b1,np.array([4])),t))
    f=win(t,q('g3',2)+.1,q('h1')-.3);xx=np.linspace(980,1920,30);al=ss(980,1330,xx)*.86*f;fill(np.stack([xx,0*xx],1),np.stack([xx,0*xx+1080],1),(0.,0,0),al)
    text('a million $1 bets on red',1330,400,44,'cb',tW,f,'l');text('the casino keeps about $53,000',1330,456,31,'i',tW,f,'l');text('give or take $2,000',1330,500,31,'im',GOLD_,f,'l');text('each bet leans to the house:',1330,566,25,'i',tG,f,'l');text('it keeps about 5 cents on average',1330,600,25,'i',tG,f,'l');text('(wheel with 0 and 00)',1330,634,25,'i',tG,f,'l')
# ============================================================ when it breaks
def s_rule(t):
    r=run(11)[-1];k=t-q('h1');img=lazy('rule',lambda:cst('rule',lambda:board(cam((-60,-110,330),(26,-140,0),32,spp=0) if 0 else cam((-60,-110,330),(34,-140,0),32),0,r,r,spp=24)));put(img,.55+.0*k)
    for i,(s,w) in enumerate((('lots of small nudges',q('h1',1)+.3),("that don't depend on each other",q('h1',1)+1.7),('and add up',q('h1',1)+3.5))): text(s,1090,430+i*92,54,'cb',tW,win(t,w,999),'l')
def cst(n,f):
    p=f'cache/{n}{"_low" if LOW else ""}.npy'
    if not os.path.exists(p): tp=f'cache/{n}{os.getpid()}.npy';np.save(tp,f());os.replace(tp,p)
    return np.load(p)
COIN=lambda:lazy('coin',lambda:lathe([(0,.875),(9.3,.875),(9.9,.98),(11.3,.98),(11.75,.72),(11.75,-.72),(11.3,-.98),(9.9,-.98)],72))
CM_=[mat(1,(1.,.70,.28),.2),mat(3,(.10,.05,.026),.30,.7,-1,.03),mat(9,(.02,.028,.045),.8,.1,-1,.02)]
def coins_at(x,z,n,g,y0=0.,lim=None):
    o=[];n=int(n)
    for i in range(n):
        d=g.normal(0,.22,2);o.append(inst(COIN(),0,M((x+d[0],.98+1.96*i+y0,z+d[1]),rot((0,1,0),g.uniform(0,6)))))
    return o
def fort():
    """twelve people start with 4 coins. each round luck doubles or halves what they have (at random)."""
    def f():
        g=np.random.default_rng(8)
        x=np.full(12,4.);H=[x]
        for _ in range(5): x=x*g.choice([.5,2.],12);H.append(x)
        return np.array(H)
    return lazy('fort',f)
def s_mult(t):
    a=q('h3')-.3;H=fort();u=np.interp(t,[q('h3',1)-.1,q('h3',2)+2.6],[0,5]);i=min(int(u),4);w=ss(.35,1.,u-i) if u<5 else 1;h=H[i]*(1-w)+H[i+1]*w;ins=[inst(rbox(900,10,500,1),1,M((0,-10,0))) if 0 else inst(lazy('tb2',lambda:rbox(900,10,500,1)),1,M((0,-10,0))),inst(lazy('wl2',lambda:rbox(2000,900,10,1)),2,M((0,300,-560)))]
    for j in range(12):
        g=np.random.default_rng(40+j);n=h[j];x=(j-5.5)*31
        ins+=coins_at(x,0,int(n+.5),g)
    k=ss(a,q('h4'),t);c=cam((60-90*k,100+50*k,430+190*k),(0,40+78*k,0),33);Ls=[light((-260,420,260),(0,60,0),240,240,(9,8.2,7.2)),light((420,240,160),(0,60,0),120,260,(4,5,7)),light((0,420,-300),(0,60,0),460,120,(6,6,6))]
    put(pt(c,CM_,ins,Ls,ED,None,t));text('each round, luck doubles or halves what you have',960,1030,28,'i',tG,win(t,q('h3',1)+.2,q('h4')-.3),'m')
    text(f'round {min(5,int(u+.65)) if u>0 else 0}',430,330,40,'cb',tW,win(t,q('h3',1)-.1,q('h4')-.3),'m')
# --- the 40 km stack. units: cm. altitude in km
def skytex(alt):
    """lat-long sky seen from a height (km): clear air scattering kept simple: brightness follows the air above and along the view"""
    h,w=640,1280;v=(np.arange(h)+.5)/h*np.pi;el=np.pi/2-v;dip=np.arccos(6371/(6371+alt+.002));e=el+dip;dn=np.exp(-alt/8.0)
    am=1/np.maximum(np.sin(np.clip(e,0,2))+.025*np.exp(-11*np.clip(np.sin(np.clip(e,0,2)),0,1)),.026);am=np.minimum(am,38);tau=np.array([.055,.13,.30])[None]*am[:,None]*dn
    limb=np.exp(-np.clip(e,0,3)/(.022+.03*dn))[:,None]*(1-dn)*np.array([.30,.52,.95]) # bright band of air at the horizon from high up
    s=(1-np.exp(-tau))*np.array([.62,.72,.95])*.75+limb;gc=np.array([.10,.17,.27])*(1-.0*dn);d=np.clip(-e,0,2);hz=np.exp(-d/(.05+.08*dn))[:,None];g=gc*(1-hz)+hz*np.array([.42,.55,.74])*.9
    a=np.where((e>0)[:,None],s,g);im=np.repeat(a[:,None],w,1).copy()
    cl_=lazy('cld',lambda:cloudmap());X=np.where(e<-.01,alt/np.tan(np.clip(d,.01,1.55)),0)[:,None];th=np.linspace(-np.pi,np.pi,w,False)[None];from scipy.ndimage import map_coordinates as mc;cv=mc(cl_,[X*np.cos(th)*9+90,X*np.sin(th)*9+200],order=1,mode='grid-wrap')*np.where(e<-.02,1,0)[:,None]*np.exp(-X/130)*ss(2.5,5,alt);im=im*(1-cv[...,None]*.85)+cv[...,None]*.85*np.array([.86,.88,.92]);return im.astype('f4')
def cloudmap():
    from scipy.ndimage import gaussian_filter as G;g=np.random.default_rng(5);n=g.normal(size=(512,512));z=sum(G(n,s,mode='wrap')*s*w for s,w in((3,.5),(8,1),(20,1.3),(45,1.2)));z=(z-z.mean())/z.std();return np.clip(z*.8+.05,0,1)**.8
def TB(): return q('h4',1)+1.55 # the climb starts
def TL(): return q('h4',1)+.2 # the rich stack lands on the table
def alt_t(t):
    """height of the camera in km. starts at the table, ends beside the top"""
    b=TB();e=q('h4',2)+.7;u=np.clip((t-b)/(e-b),0,1);return 43.77*(1-(1-u**2.3)**6)
def fall(t): u=max(0,(TL()-t)/.45);return 130*(1-(1-min(u,1))**2) # mm above the table
def s_tower(t):
    a=q('h4')-.2;b=TB()
    if t<b:
        g=np.random.default_rng(1);ins=[inst(lazy('tb2',lambda:rbox(900,10,500,1)),1,M((0,-10,0))),inst(lazy('wl2',lambda:rbox(2000,900,10,1)),2,M((0,300,-560)))]+coins_at(-34,0,5,g);k=ss(a,b,t)
        c=cam((40-20*k,42,190-18*k),(0,14,0),30);X,Y,_=proj(c,[(-34,0,0)])
        ins+=[inst(lazy('towr',lambda:lathe([(11.75,0),(11.75,3000)],96)),3,M((38,fall(t),0)),M((38,fall(t+.5/24),0)))] if t>TL()-.45 else []
        put(pt(c,CM_+[mat(8,(1.,.62,.17),.25,1,-1,1.96,38,0)],ins,[light((-160,220,160),(0,20,0),120,120,(9,8.2,7.2)),light((260,120,90),(0,20,0),60,140,(4,5,7)),light((0,220,-160),(0,20,0),240,60,(6,6,6))],ED,None,t))
        f=win(t,a+1.2,b+.0);X,Y,_=proj(c,[(-34-20,9.8,0),(-34-20,0,0)]);line(np.stack([X,Y],1),np.array(GOLD_)*1.2*f,2);text('1 cm',X[0]-18,(Y[0]+Y[1])/2+12,42,'cb',tW,f,'r');text('typical American family',*[float(z[0]) for z in proj(c,[(-34,-2,14)])[:2]][:1],float(proj(c,[(-34,-2,14)])[1][0])+34,30,'i',tW,f,'m');text('$215,900',float(proj(c,[(-34,-2,14)])[0][0]),float(proj(c,[(-34,-2,14)])[1][0])+74,28,'i',tG,f,'m')
        f=win(t,TL()-.05,b+.0,.2,.2);text('richest person',float(proj(c,[(38,-2,14)])[0][0]),float(proj(c,[(38,-2,14)])[1][0])+34,30,'i',tW,f,'m')
        return
    z=alt_t(t);z1=alt_t(t+.5/24);T=lazy('sky',lambda:rl.tex(np.zeros((640,1280,3),'f4')));im=skytex(z);rl._l.set_tex(T,np.ascontiguousarray(np.concatenate([im,np.ones(im.shape[:2]+(1,),'f4')],2)))
    top_=43.77;rel=(top_-z)*1e6+6 # mm above the camera
    v=(z1-z)*1e6;vis=min(rel,4e4);u=ss(q('h4',2)-1.2,q('h4',2)+.6,t);blur=v>150
    # far below the top the coins pass too fast to see one by one: motion blur turns them into even gold
    if blur: ms=mat(1,(.80,.50,.14),.34);me=lazy('tw2',lambda:lathe([(11.75,-4e4),(11.75,4e4)],96));m0=M((0,min(0,rel-4e4),0));ins=[inst(me,0,m0)]
    else:
        n=np.random.default_rng(1);ph=(rel/1.96)%1*1.96;me=lazy('tw3',lambda:lathe([(11.75,-1960),(11.75,0),(11.3,.0),(0,.0)],96));yt=min(rel,1960-600);yt=yt if rel<1300 else 1300+ph
        ms=mat(8,(1.,.62,.17),.25,1,-1,1.96,0,0);ins=[inst(me,0,M((0,yt,0)),M((0,yt-min(v,60.),0)))]
    pos=np.array([26,10+16*u,150+30*u]);c=cam(pos,(22-2*u,2-18*u,0),34)
    E=np.array([T,1.15],'f4');sun=light((-300,420,300),(0,0,0),150,150,(22,20.5,18));put(pt(c,[ms],ins,[sun],E,None,t))
    lyr(t,z)
    text(f'{z:.1f} km' if z<9.95 else f'{z:.0f} km',420,560,96,'cb',tW,ss(b,b+.3,t),'m')
    for h,l,y in((8.85,'past Mount Everest, 9 km',640),(11.5,'past the airliners, 11 km',684)):
        text(l,420,y,30,'i',tW,ss(h,h+2.5,z),'m')
    f=win(t,q('h4',2)+.4,q('i1')-.3);text('about $945 billion',420,404,32,'i',tW,f,'m');text('December 2026',420,446,28,'i',tW,f,'m')
def lyr(t,z): # thin cloud rushing past at 2-3 km
    d=np.exp(-((z-2.4)/.8)**2)
    if d>.02: fill(np.array([[0,0],[1920,0.]]),np.array([[0,1080],[1920,1080.]]),np.array([.62,.68,.76])*d*.85,d*.85)
# ============================================================ close
def s_i1(t):
    if t<q('i1',3,1)+.2:
        r=run(12)[-1];k=ss(q('i1')-.3,q('i1',4),t);c=cam((-110+70*k,-150+30*k,300+20*k),(0,-140+6*k,0),31,0);put(board(c,t,r,r))
    else:
        put(small(),.8);B,P=allpaths();k=B.sum(1);a=q('i1',4);w=np.where((k>=4)&(k<=6),1,0);f=ss(a,a+1.6,t)
        L=P[w==1];m=int(len(L)*f);line(L[np.random.default_rng(3).permutation(len(L))[:max(1,m)]],np.array(BLUE_)*.055,2.)
        g=ss(q('i1',4)+2.5,q('i1',4)+3.4,t)
        if g>0:
            for i in(0,1023): L=P[i][:max(2,int(P.shape[1]*g))];line(L,np.array([1.,.42,.10])*1.9,4);line(L,np.array([1.,.42,.10])*.2,16)
        by=TY+10*RY+214;text('672 ways',TX,by+44,40,'cb',tCY,win(t,a+1.2,999),'m');text('1 way',TX+5*PX,by+44,34,'cb',tAM,win(t,a+3.2,999),'m');text('1 way',TX-5*PX,by+44,34,'cb',tAM,win(t,a+3.2,999),'m')
def s_i2(t):
    r=run(13);t0=q('i2',1,1)-.35;sp=1.12;u=max(0,(t-t0)*sp);k=ss(q('i2')-.3,DUR,t);c=wide(26-40*k);put(board(c,t,bat(r,G_FPS,u),bat(r,G_FPS,u+.5/24*sp)));curve(c,1.,ss(q('i2',1)+.2,q('i2',1)+1.8,t))
# ============================================================ cut list
def cuts():
    return [(0,s_drop),(q('a3')-.35,s_a3),(q('a5')-.05,s_a5),(q('b1')-.3,s_b0),(q('b1',1)-.15,lambda t:(s_crowd(t,.72+.12*(t-q('b1',1))/2.,0),crowd_txt(1))),(q('b1',2)-.15,lambda t:s_mich(t,q('b1',2)-3.4,4.3,cam((22-9*(t-q('b1',2)),92,345),(0,84,0),33))),(q('b1',3)-.2,s_dust),(q('b2')-.25,s_b2),
     (q('c1')-.35,s_ways),(q('d1')-.1,s_walk),(q('e1',2)-.45,lambda t:s_dice(t,'A')),(q('e5')-.25,lambda t:s_dice(t,'B')),(q('e7')-.2,s_mix),(q('e8')-.2,s_wash),
     (q('f1')-.3,lambda t:(s_crowd(t,.0,0))),(q('f1',1)-.2,s_nudge),(q('f1',5)-.1,s_f15),(q('f2')-.3,s_f2),(q('g1')-.2,s_law),(q('g3')-.3,s_wheel),(q('h1')-.3,s_rule),(q('h2')-.3,s_giant),(q('h3')-.3,s_mult),(q('h4')-.2,s_tower),(q('i1')-.3,s_i1),(q('i2')-.3,s_i2)]
def s_f15(t): a=q('f1',5);u=np.clip((t-a+.1)/2.6,0,1);l=ss(a+2.,a+3.1,t);s_crowd(t,.25+.75*u,l);crowd_txt(l)
def frame(t):
    CT=lazy('cuts',cuts);i=max(j for j,(s,_) in enumerate(CT) if t>=s-1e-6);fb.use();ctx.disable(moderngl.BLEND);ctx.clear(0,0,0,1);CT[i][1](t)
    s=CT[i][0];e=CT[i+1][0] if i+1<len(CT) else DUR;fd=1.
    if i>0: fd*=.0+1.*ss(-.02,.16,t-s) if i not in(9,) else 1
    if i+1<len(CT) and i+1 not in(9,): fd*=ss(-.02,.14,e-t)
    if CT[i][1] is s_tower: b=TB();fd*=ss(-.02,.16,t-b) if t>=b else ss(-.02,.14,b-t)
    fd*=ss(0,.8,t+.05)*ss(0,1.3,DUR-t-.1);fd=max(fd,0)
    finish(int(t*24),1.12,fd);
    if fd<1: 
        for k in range(len(QT)): z=list(QT[k]);z[6]*=fd;QT[k]=tuple(z)
    flush();return read()
