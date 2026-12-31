from sets import *
import eng as _e
def text(s,x,y,sz=30,f='i',col=(1,1,1),a=1.,anc='l',tr=0.): _e.text(s,x,y+.80*sz,sz,f,col,a,anc,tr)
R0=695989.;AU=215.032*R0
M_=np.load('model.npz');at=TB.at
def days(r): x=r/215.032;return np.sqrt((AU*1e5)**3/(2*1.32754e26))*(np.sqrt(x*(1-x))+np.arccos(np.sqrt(x)))/86400
PQ=[]
def panel(x,y,w,h,a=.6): PQ.append((x,y,w,h,a))
def out2d():
    out.use();add()
    for x,y,w,h,a in PQ: fill(np.array([[x,y],[x+w,y]],float),np.array([[x,y+h],[x+w,y+h]],float),np.array([.02,.022,.035])*a,a)
    PQ.clear()
LINES=[]
def oline(xy,col,wd=1.5,a=1.): LINES.append((np.asarray(xy,float),np.array(col,float)*a,wd,a))
def flush2():
    out2d()
    for l in LINES: line(l[0],l[1],l[2],l[3])
    LINES.clear();flush()
f0=lambda x:f'{x:,.0f}'
def sightfmt(m):
    if m>=1000: return f'{m/1000:.0f} km' if m>=9500 else f'{m/1000:.1f} km'
    if m>=1: return f'{m:.0f} m' if m>=9.5 else f'{m:.1f} m'
    if m>=.01: return f'{m*100:.0f} cm'
    return f'{m*1000:.1f} mm' if m>=.0002 else 'under 1 mm'
def hud(rows,a=1.,y=860):
    if a<=.01: return
    h=54*len(rows)+34;panel(86,y,560,h,.62*a)
    for i,(k,v) in enumerate(rows): text(k,116,y+20+54*i+4,24,'im',(.72,.76,.84),a);text(v,616,y+20+54*i,30,'ib',(1,1,1),a,'r')
def cap_(s,a,y=968,x=960,sz=44,f='c',col=tW,anc='m'):
    if a>.01: text(s,x,y,sz,f,col,a,anc)
def note(s,a):
    if a<=.01: return
    w=_e.font('im',22).getlength(s);panel(1834-w-16,1006,w+32,38,.5*a);text(s,1834,1012,22,'im',(.80,.83,.88),a*.9,'r')
def dk(xy,w,h,a): panel(xy[0]-w/2,xy[1],w,h,a)
def black(): fb.use();ctx.clear(0,0,0,1)
dn=camM(-90)
rz=lambda th:np.array([[np.cos(th),-np.sin(th),0],[np.sin(th),np.cos(th),0],[0,0,1]])
SW=(1.05,1.0,.95)
E=lambda id,i=0:q(id,i,0)
E1=lambda id,i=0:q(id,i,1)
# ---------------- scenes
def s_open(t): # tease: falling toward the granules
    z=5200-250*t;sun(z,camM(-24,0,4*np.sin(t*.4)),52,30+t*1.5,.62,.10,off=(0,t*160),spot=(-15000,30000),tm=t)
    body(0,(.35-.05*t,-.05-.05*t,5.6+.35*t),rot(62,14+3*t,-10+3*t),fov=40,L=(0,-1,.35),sinA=.93,Lc=np.array(SW)*.95,amb=(.02,.02,.03),t=t*1.5)
def s_helmet(t):
    u=t-E('a2');black();d=ss(1.6,3.2,u) # visor darkens
    sz=.12;body(0,(-.02,-.735,1.0-.035*u),rot(-4+1.5*np.sin(u*.5),180-24+5*u,3),fov=40,L=(.42,.22,-1),sinA=.10,Lc=(.8,.77,.74),amb=(.03,.045,.08),vis=1.25-.75*d,t=u*.6,k=1.2)
    earth(1740,60,430,L=(-.4,-.1,.5),rot=.1+u*.001,a=.0)
def s_go(t): # 1 au: the Sun is small; let go
    u=t-(E('a3')-.35);black();sx,sy=960,430
    earth(1890,1690,860,L=(-.32,.60,-.73),rot=.35+u*.0015)
    dots([[sx,sy]],[900],[(.10,.095,.09)]);dots([[sx,sy]],[90],[(1.2,1.1,1.)]);dots([[sx,sy]],[15],[(60,57,53)],3)
    for k in range(3): 
        a=k*np.pi/3+.26;d=np.array([np.cos(a),np.sin(a)]);n=60;x=np.linspace(-1,1,n);line(np.array([sx,sy])+d*(x*420)[:,None],np.exp(-abs(x)*7)[:,None]*np.array([1.4,1.3,1.2]),1.2)
    fall=ss(.9,8,u);dz=3.3+.5*u+7*fall**1.5*ss(0,5,u-.9)
    body(0,(.10-.05*fall,-.32+1.15*fall-.02,dz),rot(8+34*fall,6+8*fall+2*np.sin(u*.6),4*np.sin(u*.5)),fov=40,L=(0,.14,1),sinA=.12,Lc=(1.7,1.6,1.5),amb=(.03,.05,.085),k=1-.99*ss(.5,2.6,u),t=u*1.2)
    a=win(t,q('a3',0,1)+.5,E('b1')-.25,1.,.7);text('What If You Fell Into the Sun?',960,850,96,'cb',(1,.985,.95),a,'m')
def s_grow(t):
    a_,b_=E('b1')-.35,E('b2')-.1;u=(t-a_)/(b_-a_);r=np.exp(np.log(215)+(np.log(3.3)-np.log(215))*ss(-.12,1.12,u)*1.) if u<1 else 3.3
    r=float(np.exp(np.interp(ss(0,1,u)*.6+u*.4,[0,1],[np.log(215),np.log(3.3)])))
    sun((r-1)*R0,dn@rz(.15+t*.006),40,20,.60,.16*ss(60,8,r),pw=1.5,tm=t)
    if r>40: 
        add()
        g=ss(40,120,r);dots([[960,540]],[420],[np.array([.09,.085,.08])*g]);dots([[960,540]],[70],[np.array([1.,.95,.9])*g])
    A=win(t,E('b1',0)+1.2,b_-.3,.8,.4);text('DAY',160,150,26,'im',tG,A);text(f'{days(r):.1f}',156,176,96,'c',tW,A)
    d=(r-1)*R0/1e6;text(f'{d:.1f} million km to go' if d<100 else f'{d:.0f} million km to go',160,300,28,'i',tG,A)
def s_corona(t):
    u=t-(E('b2')-.1);z=R0*(.62-.026*u);sun(z,camM(-31+.8*u,0,-14),54,20,.62,.30,pw=2.2,tm=t)
    body(0,(-.75+.08*u,.35-.04*u,5.2),rot(30+3*u,-35+4*u,-14),fov=40,L=(.05,-.9,.62),sinA=.62,Lc=np.array(SW)*1.3,amb=(.05,.055,.07),t=t*1.2)
    A=win(t,E('b2',0)+2.0,E('b2',3)-.5);text('Corona',1340,150,64,'c',tW,A);text('over 1,000,000 °C, but almost empty',1342,232,28,'i',tG,win(t,E('b2',1)+.6,E('b2',3)-.5))
def s_probe(t):
    u=t-(E('b2',3)-.25);z=R0*8.86;C=camM(-58+.1*u,0,-112);sun(z,C,44,20,.55,.22,pw=2.0,tm=t)
    sd=C.T@np.array([0,0,-1.]);w=.5+.03*u;x=np.cross(sd,[0,0,1.]);x/=np.linalg.norm(x);zz=np.cross(x,sd);x,zz=x*np.cos(w)+zz*np.sin(w),zz*np.cos(w)-x*np.sin(w);Rm=np.stack([x,sd,zz],1) # the heat shield faces the Sun
    body(5,(1.0+.05*u,-.35,7.6-.10*u),Rm,fov=44,L=sd,sinA=.2,Lc=(2.6,2.5,2.3),amb=(.12,.13,.17))
    A=win(t,E('b2',3)+.3,E('b2',4)-.2,.5,.3);text('Parker Solar Probe',150,150,46,'c',tW,A);text('closest pass: 6 million km from the surface',152,214,26,'i',tG,A)
def s_cook(t):
    u=t-(E('b2',4)-.2);black();dots([[960,1500]],[1500],[(.20,.16,.11)])
    body(0,(-.06+.02*u,-.56,1.45-.10*u),rot(-16,180-14-4*u,-3),fov=40,L=(.10,-.55,-1),sinA=.88,Lc=np.array(SW)*1.25,amb=(.02,.02,.03),vis=.75,t=t*.8)
def s_simmer(t):
    u=t-(E('c1')-.45);sun(9500-650*u,camM(-31-.6*u,0,-3),50,40+u*3.2,.62,.08,off=(0,u*500),spot=(-7000,21000-500*u),tm=t*6)
def s_cells(t):
    u=t-(E('c1',2)-.35);sun(13000-330*u,dn@rz(.3+.01*u),50,10+u*4.0,.25,0,tm=t,pw=4.6,con=1.25,tint=(1.,.86,.62))
    note('time sped up 100 times',win(t,E('c1',2),E('c2')-.5))
    A=win(t,E('c1',3)+.5,E('c1',4)+1.2);
    if A>.01:
        w=1250/(13000-330*u)*540/np.tan(np.radians(25));x,y=960,560;panel(x-w/2-20,y+22,w+40,64,.62*A);oline([[x-w/2,y],[x+w/2,y]],(1,1,1),2.4,A)
        oline([[x-w/2,y],[x+w/2,y]],(.02,.02,.03),5,A);oline([[x-w/2,y],[x+w/2,y]],(1,1,1),2.2,A)
        for k in(-1,1): oline([[x+k*w/2,y-16],[x+k*w/2,y+16]],(.02,.02,.03),5,A);oline([[x+k*w/2,y-15],[x+k*w/2,y+15]],(1,1,1),2.2,A)
        text('1,200 km',x,y+30,36,'ib',tW,A,'m')
SH=round((E('c4')-69.605)*30)/30 # the added lines push everything after them back by SH; those scenes keep their own clock
for k_ in list(_e.C):
    if k_[0]>='c4' : _e.C[k_]=tuple(x-SH for x in _e.C[k_])
DUR=DUR-SH
TH=q('c2',1,1)+2.15 # moment of crossing the "surface"
def s_dive(t):
    z=max(616.*(TH-t),0.);u=t-(E('c2')-.35);sun(z,camM(-38+16*ss(0,7,u),0,3*np.sin(u*.5)),58,60+u*.04,.52,.06,off=(0,u*30),spot=(-6000,17000),tm=t)
    s=ss(0,1,u/7.6);body(0,(.0,-.12-.1*s,5.0+.6*s),rot(66-10*s,6*np.sin(u*.6),4*np.sin(u*.8)),fov=40,L=(0,-1,.45),sinA=.97,Lc=np.array(SW)*(.95+.35*s),amb=(.03,.03,.04),t=u*2.6,fog=(0,(0,0,0)))
    A=win(t,E('c2')+.4,TH-.1,.5,.1);hud([('SPEED','2,200,000 km/h'),('HEIGHT',f'{z:,.0f} km')],A,880);note('real time',A)
def fogbg(t,depth,pit=0,ex=.62):
    sun(-depth,camM(pit),60,62,ex*float(TB.lum(np.exp(np.interp(-depth,TB.height()[0],TB.height()[2]))))**-1.1 if depth>150 else ex,.05*np.exp(-depth/60),tm=t)
SHK=Pass('uniform sampler2D nz;float N2(vec2 p){return textureLod(nz,p/256.,0.).r;}'+"""uniform vec2 c;uniform float tm,a,w;void main(){vec2 p=vec2(gl_FragCoord.x,1080.-gl_FragCoord.y)-c;p/=w;p.x*=1.+.012*sin(p.y*7.+tm*19.);
 float s=.90-1.25*p.x*p.x-p.y; // >0 behind the shock front, which hugs the leading side
 float q=N2(vec2(p.x*15.,p.y*2.6+tm*9.))*.6+N2(vec2(p.x*37.,p.y*5.+tm*17.))*.4;
 float fr=exp(-pow(s/.030,2.))*1.5+(s>0.?exp(-s/.13)*(.35+1.1*q):0.);
 float wk=s>0.?exp(-s/.75)*pow(q,2.)*.8*smoothstep(1.5,.2,abs(p.x)):0.;float f=exp(-p.x*p.x*1.1);
 o=vec4((vec3(1.25,1.45,2.1)*fr*f+vec3(.55,.72,1.3)*wk)*a,0.);}""")
def s_nothing(t):
    u=t-TH;ue=E('c4')+SH-.3-TH;d=6+36.*u/ue;sun(-d,camM(10+10*ss(0,8,u),4*np.sin(u*.2)),62,62+u*.05,.21*float(TB.lum(np.exp(np.interp(-d,Hh,Tt))))**-1.75*(1-.66*ss(7.5,12.8,u)),.03*np.exp(-d/50.),off=(70*u,0),tm=t)
    hit=win(t,q('c3',3,0)+.9,q('c3',4,1)+.15,.35,.7);jt=hit*np.array([np.sin(t*61)+np.sin(t*97),np.sin(t*73)+np.sin(t*113)])*.006
    body(0,(.1+jt[0],-.1+.02*np.sin(u)+jt[1]+.05*hit,5.4),rot(35-3*min(u,8),160+6*min(u,8)+2*np.sin(u*.5),3*np.sin(u)),fov=40,L=(0,-1,.1),sinA=1.,Lc=np.array(SW)*.42+np.array([.5,.6,.9])*hit,amb=(.07,.06,.05),t=u*.7,k=.5)
    if hit>.01: fb.use();add();SHK(fb,nz=nz,c=(988+jt[0]*275,560),tm=float(t),a=float(hit)*.55,w=330.)
    A=win(t,E('c3',2)+.8,E('c3',3)-.1);hud([('THIS GAS','0.0002 kg per m³'),('AIR ON EARTH','1.2 kg per m³')],A,880)
    B=win(t,E('c3',3)+.7,E('c3',4)+.3);hud([('SPEED','2,200,000 km/h'),('PUSH OF THE GAS','700 × air pressure')],B,880)
    hud([('GAS DRAG','switched off')],win(t,q('c3',4,0)+.75,E('c4')+SH-.32,.4,.3),934)
def s_edge(t):
    u=t-(E('c4')-.3)
    if t<E('c4',2)-.25:
        r=2.9-.10*u;sun((r-1)*R0,camM(-90+4*ss(0,4,u)),46,20,.60,.16,pw=1.5,tm=t);return
    v=(t-E('c4',2)+.25);D=4.7;fv=np.exp(np.interp(ss(0,3.9,v),[0,1],[np.log(42),np.log(3.0)]));z=1500.;dip=np.degrees(np.arccos(R0/(R0+z-430)))
    sun(z,camM(-dip+.0-.12*ss(2,4,v)),fv,62,.62,.035,pw=2.0,tm=t)
    A=win(t,E('c4',2)+2.7,E('d1')-.45,.6,.3)
    if A>.01:
        H=500/(np.sqrt(2*R0*z))*540/np.tan(np.radians(fv/2));x=1400;y=560-H*.35;oline([[x,y],[x,y+H]],(1,1,1),2.2,A)
        for k in(0,1): oline([[x-14,y+k*H],[x+14,y+k*H]],(1,1,1),2.2,A)
        panel(x+30,y+H/2-44,440,92,.62*A);text('the whole edge: 500 km',x+46,y+H/2-36,34,'ib',tW,A);text('on a Sun 1.4 million km wide',x+46,y+H/2+8,20,'i',tG,A)
Hh,Kk,Tt,_t=TB.height()
def depthvals(d): return 1000/np.exp(np.interp(-d,Hh,Kk)),np.exp(np.interp(-d,Hh,Tt)) # sight m, K
TI=E('d2')
def fogcol(T,k=1.):
    c=TB.col(np.array(T,float));l=(c*[.2126,.7152,.0722]).sum();return c/l*(.20+.085*np.log10(max(l,1.)))*k
def s_hand(t):
    d=100+616*max(t-TI,0);d=min(d,1950+14*max(t-TI-3.0,0));m,T=depthvals(d)
    if d<900: l_=float(TB.lum(T));sun(-d,camM(2),60,62,(.20+.085*np.log10(max(l_,1.)))/l_,0,tm=t,pw=1.);fb.use();
    c=fogcol(T);w=ss(250,800,d)
    fb.use();add();fill(np.array([[0,0],[1920,0]],float),np.array([[0,1080],[1920,1080]],float),c*w,w)
    u=t-E('d1')+.4;x=ss(0,1.0,u);sg=max(m,1e-3)
    body(3,(.10+.02*np.sin(t*.7),-.235+.10*x+.006*np.sin(t*1.1),.60),rot(-34+4*np.sin(t*.6),-10+3*np.sin(t*.5),-4),fov=50,L=(0,-1,.4),sinA=1.,Lc=c*.75,amb=c*.28,fog=(1/sg,c))
    A=win(t,E('d1')+.3,E('d3')-.2,.5,.4);hud([('DEPTH',f'{d:,.0f} km'),('YOU CAN SEE',sightfmt(m))],A,880);note('real time  ·  gas drag switched off',win(t,TI-.2,TI+3.2))
LAMB=np.geomspace(.02,2e4,500) # nm
def s_uniform(t):
    a_=E('d3')-.2;b_=E('e1')-.3;u=(t-a_)/(b_-a_);x=np.interp(t,[a_,E('d3',3),E('d3',4),q('d3',4,1)-.5],[np.log(2030),np.log(4000),np.log(2.2e4),np.log(3.4e5)]);d=np.exp(x);T=float(at(1-d/R0,'T'));sg=float(at(1-d/R0,'l'))/100
    c=fogcol(T,1.0+.25*u);fb.use();ctx.clear(*c,1)
    A=win(t,a_-.2,b_-.3,.1,.3);hud([('DEPTH',f'{float(f"{d:.2g}"):,.0f} km'),('TEMPERATURE',f'{float(f"{T:.2g}"):,.0f} °C'),('YOU CAN SEE',sightfmt(sg) if sg<.0095 else sightfmt(sg))],A,826)
    B=win(t,E('d3',3)+.4,b_-.35,.7,.3)
    if B>.01:
        X,Y,Wd,Ht=1010,300,790,420;panel(X-50,Y-90,Wd+100,Ht+190,.80*B);lx=lambda l:X+Wd*(np.log(l)-np.log(LAMB[0]))/(np.log(LAMB[-1])-np.log(LAMB[0]))
        z=1.43878e7/(LAMB*T);p=LAMB**-4./np.expm1(np.minimum(z,600));p/=p.max()
        vis=np.linspace(380,720,24);vc=np.array([(max(0,1-abs(v-640)/90)+.35*max(0,1-abs(v-400)/40),max(0,1-abs(v-540)/75),max(0,1-abs(v-450)/65)) for v in vis])
        for i in range(23): LINES.append((np.array([[lx(vis[i]),Y],[lx(vis[i]),Y+Ht]]),vc[i]*.6*B,2.2,.55*B))
        oline(np.stack([lx(LAMB),Y+Ht-p*(Ht-20)],-1),(1,1,1),2.6,B);oline([[X,Y+Ht],[X+Wd,Y+Ht]],(.6,.65,.72),1.2,B)
        text('Where the light is',X-20,Y-76,30,'im',tW,B);text('visible',lx(520),Y+Ht+14,24,'im',tW,B,'m');text('X-rays',lx(.6),Y+Ht+14,24,'im',tCY,B,'m');text('curve drawn to the same height at every temperature',X-20,Y+Ht+58,20,'i',tG,B);text('infrared',lx(5000),Y+Ht+14,24,'im',tG,B,'m')
# --- floating
SC=.12/1080
OBJ=[(.531,'as dense as you','47%'),(.338,'as dense as iron','66%'),(.257,'as dense as gold','74%')]
def s_section_fall(t):
    a_=E('e1')-.3;u=t-a_;b_=E('e1',3)-.2;zoom=ss(b_-1.5-a_,b_-a_,u);R=430*np.exp(zoom*2.4);rr=1.12-(1.12-.62)*ss(.3,b_-a_,u);cy0=560
    cx,cy=960,cy0+0*u;fx,fy=960,cy0-430*.56 # zoom about the falling point
    cx=960;cy=fy*(1-zoom)+540*zoom+R*.56*1.
    if zoom==0: cy=cy0+0.
    cy=(cy0-430*.56)*(1-zoom)+540*zoom+R*.56
    SEC(fb,nz=nz,c=(cx,cy),R=float(R),tm=float(t),dim=.85,wave=0.,cor=1.)
    y=cy-R*rr;yy=np.linspace(cy-R*1.12,y,40);line(np.stack([np.full(40,cx),yy],-1),np.linspace(0,1,40)[:,None]*np.array([.8,.9,1.]),1.5);dots([[cx,y]],[26],[(1.4,1.5,1.7)]);dots([[cx,y]],[7],[(3,3,3)],3)
    A=win(t,a_+.4,b_-1.3);text('The Sun, cut in half',150,150,46,'c',tW,A)
    # density: dots packed by the real profile (log scale)
def s_float(t):
    ks=[(E('e1',3)-.6,.575),(E('e1',3)+1.2,.535),(E('e2')-.5,.531),(E('e2')+1.5,.338),(E('e2',1)-.3,.336),(E('e2',1)+1.8,.257),(E('e3')-.2,.257),(E('e3')+.6,.531),(E('e3')+1.0,.531),(E('f1')-.1,.03)]
    rc=float(kf(t,*ks));rc2=float(kf(t+.02,*ks));sp=min(abs(rc2-rc)/.02/.12,3.)
    MED(fb,nz=nz,rc=rc,sc=SC,tm=float(t),sp=float(sp));add()
    rg=np.random.default_rng(5);n=420;x=rg.random(n)*1920;r=rg.random(n)*.74-.05;z=rg.uniform(.5,1.6,n);yy=540-(r-rc)/SC*z;yy=(yy)%2600-700;xx=x+20*np.sin(t*.3+r*50);L=6+sp*120*z
    P=np.stack([np.stack([xx,yy-L/2],-1),np.stack([xx,yy],-1),np.stack([xx,yy+L/2],-1)],1);cc=np.array([1.,.85,.65])*(.10*z)[:,None];line(P,np.stack([cc*.0,cc,cc*.0],1),1.1*z[:,None])
    pull=ss(E('e3')+1.,E('f1')-.1,t);yo=lambda r0:(r0-rc)/SC/1080*2*np.tan(np.radians(20))*4.2
    lt=dict(fov=40,L=(0,-1,.0),sinA=.98)
    c0=np.array([1.25,.92,.62]);bob=.05*np.sin(t*1.3)
    ar=.531 if t<E('e3')+.95 else rc+.004
    if abs(ar-rc)<.12: body(0,(-.55+1.25*pull,yo(ar)+bob,4.2),rot(-66+7*np.sin(t*.8)+80*pull,122+5*np.sin(t*.5)+30*pull,6*np.sin(t*1.)),Lc=c0*.95,amb=c0*.22,t=t,k=2-1.6*pull,vis=.8,**lt)
    if abs(.338-rc)<.12: body(1,(-.55,yo(.338)+.03*np.sin(t*1.1),3.6),rot(10*np.sin(t*.4),20*np.sin(t*.3),5),Lc=c0*1.2,amb=c0*.28,**lt)
    if abs(.257-rc)<.12: body(2,(-.55,yo(.257)+.03*np.sin(t*1.2+1),3.4),rot(-16+5*np.sin(t*.6),32+6*np.sin(t*.4),7*np.sin(t*.9)),Lc=c0*.85,amb=c0*.30,**lt)
    A=win(t,E('e1',3)+.3,E('e3')+.9,.6,.5)
    for (r0,s,p),ta,nm in zip(OBJ,(E('e1',3)+.7,E('e2')+1.1,E('e2',1)+1.4),('You','Iron','Gold')):
        y=540-(r0-rc)/SC;b=A*ss(ta-.4,ta+.4,t)*float(abs(y-540)<620)
        if b>.01: oline([[1060,y],[1240,y]],(1,1,1),1.6,b*.8);text(nm,1270,y-64,70,'c',tW,b);text(f'{p} of the way to the center',1272,y+22,28,'i',(.90,.88,.85),b)
    note('fog cleared so you can see  ·  gas drag back on',win(t,E('e1',3)+.2,E('e3')))
# --- core
rk=np.random.default_rng(11);FT=np.sort(rk.uniform(120,160,90));FP=np.stack([rk.uniform(60,1860,90),rk.uniform(60,1020,90)],-1)
def sparks(t,k=1.):
    for a,p in zip(FT,FP):
        d=t-a
        if 0<=d<1.1:
            e=np.exp(-d*5)*k;dots([p],[30+90*d],[np.array([.7,.9,1.6])*e]);dots([p],[7],[np.array([3,3.4,4.5])*e])
            for j in range(3): an=a*77+j*2.1;v=np.array([np.cos(an),np.sin(an)]);line(np.array([p+v*(160*d),p+v*(160*d+26)]),np.array([1.,1.2,1.8])*np.exp(-d*3.5)*k,1.)
def s_core(t):
    u=t-(E('f1')-.15);COR(fb,nz=nz,tm=float(t),k=.27*ss(-.1,1.2,u)+.08);add();sparks(t,.7)
    c0=np.array([.85,1.0,1.35]);A4=win(t,E('f1',3)+.1,E('f2')-.25,.8,.4)
    if A4>.01:
        for k in range(12):
            a=k*np.pi/6+t*.05;v=np.array([np.cos(a),np.sin(a)]);L=(90+14*np.sin(t*3))*ss(0,1,A4);arrow(np.array([960,540])+v*np.array([310,310]),v*L,np.array([.7,.85,1.2])*A4,3.,20)
    body(0,(.0,.05*np.sin(t*.7),5.4),rot(20*np.sin(t*.23)-10,180+25*np.sin(t*.2),18*np.sin(t*.31)),fov=40,L=(0,.2,-1),sinA=1.,Lc=c0*.80,amb=c0*.30,k=3-.6*np.sin(t*.2)**2,t=t,vis=.9)
    A=win(t,E('f1',1)-.1,E('f1',3)-.1);text('15,000,000 °C',150,470,72,'c',tW,A)
    B=win(t,E('f1',2)+.2,E('f1',3)-.1);text('1 liter = 150 kg',1770,470,72,'c',tW,B,'r');cap_('gravity cancels out',win(t,E('f1',4)+1.8,E('f2')-.25),984,sz=52)
def s_heat(t):
    u=t-(E('f2',2)-.2);COR(fb,nz=nz,tm=float(t),k=.24);add();sparks(t,.35);c0=np.array([.85,.95,1.2]);w=ss(E('f2',3)-.3,E('f2',3)+.7,t)
    x=.86*w
    if w>.02:
        fl=1+.05*np.sin(t*5)+.03*np.sin(t*13);body(0,(-x*1.15,-.0,5.0),rot(0,180+16,0),fov=40,L=(0,0,-1),sinA=1.,Lc=(.02,.03,.05),amb=(.02,.03,.05),k=1,t=t,vis=0.,a=w,glow=np.array([.42,.58,1.3])*fl,rx=t*.8)
    body(0,(x*1.15,0,5.0),rot(0,180-16+4*np.sin(t*.4),0),fov=40,L=(-.5,.6,-.8),sinA=.7,Lc=c0*1.05,amb=c0*.22,k=1,t=t,vis=.9)
    X=540/np.tan(np.radians(20))*x*1.15/5.
    A=win(t,E('f2',3)+2.9,E('f3')-.3);text('18 watts',960-X-250,470,76,'c',tCY,A,'r');text('core gas, same size as you',960-X-250,560,26,'i',tG,A,'r')
    B=win(t,E('f2',4)+1.0,E('f3')-.3);text('100 watts',960+X+250,470,76,'c',tAM,B);text('you, sitting still',960+X+252,560,26,'i',tG,B)
def s_big(t):
    u=t-(E('f3')-.25);k=ss(.2,4.6,u);R=np.exp(np.log(1500)*(1-k)+np.log(400)*k);SEC(fb,nz=nz,c=(860,540),R=float(R),tm=float(t),dim=.95,wave=0.,cor=1.)
    A=win(t,E('f3',1)-.2,E('g1')-.25)
    if A>.01: earth(1560,540,400/109.2*1.0,a=A);text('Earth, to scale',1560,566,26,'i',tG,A,'m')
# --- light's way out
rw=np.random.default_rng(21);nE=1500;EL=rw.uniform(-1,1,(nE,3))*[9,6,9]
_st=[];p=np.zeros(3)
for i in range(60):
    v=rw.normal(size=3);v/=np.linalg.norm(v);p=p+v*rw.exponential(1.)*1.15+.0;_st.append(p.copy())
MP=np.vstack([np.zeros(3),np.array(_st)]);ML=np.r_[0,np.cumsum(np.linalg.norm(np.diff(MP,axis=0),axis=1))]
def s_micro(t):
    u=t-(E('g1')-.25);t0=E('g1',2);COR(fb,nz=nz,tm=float(t),k=.17);add()
    s=np.interp(t,[t0,t0+1.9,E('g1',3)+.3,E('g1',3)+1.4,E('g1',4),E('g1',5),E('g1',6),E('g2')],[0,ML[1],ML[1]+.001,ML[2],ML[3],ML[5],ML[8],ML[24]])
    n=np.searchsorted(ML,s,side='right');n=min(max(n,1),len(MP)-1);hd=MP[n-1]+(MP[n]-MP[n-1])*np.clip((s-ML[n-1])/(ML[n]-ML[n-1]),0,1)
    foc=np.array([np.interp(max(s-.0,0),ML,MP[:,k]) for k in range(3)]);fs=np.zeros(3)
    for j in range(8): ss_=np.interp(t-j*.12,[t0,t0+1.9,E('g1',3)+.3,E('g1',3)+1.4,E('g1',4),E('g1',5),E('g1',6),E('g2')],[0,ML[1],ML[1]+.001,ML[2],ML[3],ML[5],ML[8],ML[24]]);fs+=np.array([np.interp(ss_,ML,MP[:,k]) for k in range(3)])/8
    D=3.4+3.6*ss(E('g1',3),E('g2'),t);an=.2+t*.05;C=Cam(fs+D*np.array([np.sin(an),.25,np.cos(an)]),fs,40)
    J=EL+.05*np.sin(t*np.array([5.1,4.3,6.2])+EL[:,::-1]*40);J=np.vstack([J,MP[1:]]);xy,z=C(J);ok=z>.3;f=np.clip(2.6/z,0,3)*ok;dots(xy,.055*C.f/z,np.array([.25,.42,.9])*(f*.6)[:,None]);dots(xy,.018*C.f/z,np.array([.8,.95,1.3])*(f)[:,None],3)
    if t>t0-.4:
        P=np.vstack([MP[:n],hd]);xy,z=C(P)
        age=np.clip(1-(s-np.r_[ML[:n],s])/9.,.18,1)
        for wd,g in((9,.12),(2.4,1.6)): line(xy,np.array([1.,.86,.55])*g*age[:,None],wd)
        a=ss(t0-.4,t0,t);dots([xy[-1]],[70],[np.array([1.1,.95,.6])*a]);dots([xy[-1]],[9],[np.array([5,4.6,3.8])*a],3)
        for j in range(1,n):
            e=np.exp(-(s-ML[j])*1.4) if s>ML[j] else 0
            if e>.02: c,_z=C(MP[j]);dots([c],[80],[np.array([.6,.8,1.5])*e])
    A=win(t,t0+.7,E('g1',3)+.1)
    if A>.01: xy,_z=C(MP[:2]);m=xy.mean(0);text('0.05 mm',m[0],m[1]+26,34,'im',tAM,A,'m')
# a real 3-D walk through Model S, with free paths enlarged so it can be drawn
def mkwalk():
    r=M_['r'];l=M_['l']/(R0*1e5);ok=r<.985;K=1.7e10;lk=np.minimum(l[ok]*K,.05);r=r[ok]
    for seed in range(400):
        g=np.random.default_rng(seed);p=np.zeros(3);P=[p]
        while np.linalg.norm(p)<.985 and len(P)<9000:
            v=g.normal(size=3);v/=np.linalg.norm(v);e=g.exponential();L=np.interp(np.linalg.norm(p),r,lk);s=e*np.interp(np.linalg.norm(p+v*e*L*.5),r,lk);p=p+v*s;P.append(p)
        P=np.array(P)
        if 2500<len(P)<8900 and P[-1][0]>.45 and abs(P[-1][2])<.5 : return P
import os as _os
if not _os.path.exists('cache/walk.npy'): np.save('cache/walk.npy',mkwalk())
WK=np.load('cache/walk.npy');WM=np.maximum.accumulate(np.linalg.norm(WK,axis=1))
def s_walk(t):
    a_=E('g2')-.3;cx,cy,R=960,540,430
    SEC(fb,nz=nz,c=(cx,cy),R=float(R),tm=float(t),dim=.30,wave=0.,cor=1.);add()
    t0=E('g2')+1.3;d=t-t0
    if d>0:
        x=min(d/2.32,1.);fo=1-ss(2.9,3.4,d);L=x*R;dr=np.array([-.80,-.6]);P=np.array([cx,cy])+dr*np.linspace(0,L,20)[:,None];line(P,np.array([1.4,1.3,1.1])*(.25+.75*fo),2.2)
        if x<1: dots([P[-1]],[36],[(1.6,1.5,1.2)])
        else:
            y=(d-2.32)*R/2.32;line(np.array([cx,cy])+dr*np.linspace(R,R+y,12)[:,None],np.array([1.4,1.3,1.1])*(.25+.75*fo),2.2)
    text('Straight out',150,150,30,'im',tG,win(t,t0-.3,E('g3')-.35));text(f'{min(max(d,0),2.32):.1f} seconds',148,186,64,'c',tW,win(t,t0-.3,E('g3')-.35))
    t1=E('g2',1)-.1;v=np.clip((t-t1)/3.3,0,1);n=int(np.searchsorted(WM,v**.8*WM[-1])) if v>0 else 0;n=min(n,len(WK)-1)
    if n>1:
        c,s=np.cos(.15*(t-t1)*.0),0;P=np.array([cx,cy])+WK[:n+1,:2]*[R,-R];sh=.55+.45*np.clip(WK[:n+1,2]+.5,0,1)
        P2=P[::1];line(P2,np.array([1.,.72,.34])[None]*(.42*sh)[:,None],1.1);dots([P[-1]],[40],[(1.6,1.4,.9)]);dots([P[-1]],[6],[(5,5,4)],3)
        if v>=1: e=(t-t1-3.3)*R/2.32;D=WK[-1][:2]*[1,-1];D/=np.linalg.norm(D);line(np.array([P[-1],P[-1]+D*e]),(1.5,1.3,.9),2.2)
    A=win(t,t1+.3,E('g3')-.35);text('Zigzag',1770,150,30,'im',tAM,A,'r');text('tens of thousands',1770,186,64,'c',tW,A,'r');text('of years',1770,252,64,'c',tW,A,'r')
    note('steps drawn far larger than life',A)
NL=12;rb=np.random.default_rng(4);LY=[np.zeros(1)]
for j in range(NL-1): LY.append((np.repeat(LY[-1],2)+rb.normal(size=2**(j+1))*(.17 if j<6 else .11))*(1. if j<8 else .97))
LY=[np.sort(y)/max(abs(LY[-1]).max(),1)*.98 if 0 else y for y in LY];mx=abs(LY[-1]).max()
def s_relay(t):
    a_=E('g3')-.3;X0,X1=170,1420;rad=lambda x:np.clip((x-X0)/(X1-X0),0,1)
    fb.use();ctx.disable(moderngl.BLEND);SEC(fb,nz=nz,c=(X0-2200*.0-60,540),R=float(X1-X0+60),tm=float(t),dim=.20,wave=0.,cor=.8);add()
    u=np.interp(t,[E('g3')+.5,E('g3',2),E('g3',3),q('g3',3,1)-1.2,q('g3',3,1)+1],[0,2.2,5.2,11.4,13.2]);j=int(min(u,NL-1));fr=u-j
    xs=lambda j:X0+(X1-X0)*(j/(NL-1))**.9
    def ps(j): y=LY[j]/mx;return np.stack([np.full(len(y),xs(j))+(rb0.normal(size=len(y))*16*(j>0)),540+y*430],-1)
    rb0=np.random.default_rng(8);PS=[ps(k) for k in range(NL)]
    def cl(k): T=float(at(min(.985,(k/(NL-1))*.985),'T'));c=TB.col(np.array(T if k<NL-1 else 5772.));return c/max(c)*1.0
    for k in range(min(j,NL-1)):
        A_=np.repeat(PS[k],2,0);B_=PS[k+1];dim=(.75 if k<5 else .30 if k<8 else .10)*np.exp(-(u-k-1)*.16);line(np.stack([A_,(A_+B_)/2,B_],1),(cl(k)+cl(k+1))*.5*dim,1.2 if k<7 else .9)
        dots(PS[k],np.maximum(20-k,8),cl(k)*.25*np.exp(-(u-k-1)*.2))
    if j<NL-1:
        A_=np.repeat(PS[j],2,0);B_=PS[j+1];c=cl(j);h=A_+(B_-A_)*ss(.15,1,fr);line(np.stack([A_,(A_+h)/2,h],1),c*(.75 if j<5 else .3 if j<8 else .1),1.2);dots(h if fr>.15 else PS[j],34*.86**j+7,c*(1.8 if j<7 else 1.0));dots(PS[j],60*.85**j+8,c*1.6*np.exp(-fr*5))
    else:
        e=(u-j)*620+0;B_=PS[-1];dr=np.stack([np.ones(len(B_)),(B_[:,1]-540)/1500],-1);h=B_+dr*e;tl=B_+dr*max(e-260,0);line(np.stack([tl,(tl+h)/2,h],1),np.array([1.,.95,.85])*.42,.9);dots(h,5,np.array([1.,.95,.85])*.8)
    A=win(t,E('g3')+.3,E('g4')-.3);text('center',X0,950,28,'im',tCY,A,'m');text('edge of the fog',X1,985,28,'im',tAM,A,'m')
    text('1 X-ray',X0+20,440,44,'c',tCY,win(t,E('g3')+.4,E('g3',3)+1.4));text('thousands of rays of sunlight',1770,96,44,'c',tW,win(t,q('g3',3,1)-1.6,E('g4')-.3),'r')
def s_energy(t):
    SEC(fb,nz=nz,c=(1180,540),R=430.,tm=float(t*1.6),dim=.75,wave=1.,cor=1.);A=win(t,E('g4',1)+.3,E('h1')-.3);text('Energy',150,400,30,'im',tG,A);text('tens of millions',148,440,76,'c',tW,A);text('of years',148,520,76,'c',tW,A)
# --- neutrinos
rn=np.random.default_rng(6);NA=rn.uniform(0,2*np.pi,520);NP=rn.random(520);NR=rn.uniform(0,.2,520);NB=rn.uniform(0,2*np.pi,520)
def s_nu(t):
    a_=E('h1')-.3;cx,cy,R=960,540,330;SEC(fb,nz=nz,c=(cx,cy),R=float(R),tm=float(t),dim=.42,wave=0.,cor=1.);add();k=ss(E('h1',2)-.5,E('h1',2)+.6,t)
    if k>.01:
        s=((t*R/2.32*1.0/1400+NP)%1)*1400;v=np.stack([np.cos(NA),np.sin(NA)],-1);p0=np.array([cx,cy])+np.stack([np.cos(NB),np.sin(NB)],-1)*(NR*R)[:,None];h=p0+v*s[:,None];tl=p0+v*np.maximum(s-70,0)[:,None];b=k*np.clip(s/60,0,1)*np.exp(-s/900)
        line(np.stack([tl,(tl+h)/2,h],1),np.array([.35,.95,1.15])*np.stack([b*0,b*.45,b],1)[...,None],1.2)
    text('Neutrinos',960,952,60,'c',tCY,win(t,E('h1',2),E('h2')-.3),'m')
def streaks(t,n=700,v=1500,k=1.,wd=1.1):
    g=np.random.default_rng(9);x=(g.random(n)*2300+t*v*g.uniform(.95,1.05,n))%2300-200;y=g.random(n)*1080;b=g.uniform(.25,1,n)*k;P=np.stack([np.stack([x-90,y],-1),np.stack([x-45,y],-1),np.stack([x,y],-1)],1);line(P,np.array([.3,.85,1.05])*np.stack([b*0,b*.4,b],1)[...,None],wd)
def s_earth(t):
    u=t-(E('h2')-.3);black();sx=150;dots([[-40,540]],[700],[(.30,.26,.20)]);earth(1300,540,330+6*u,L=(-1,.12,.35),rot=.62+u*.004);streaks(t,520,1500,.65)
    text('8 minutes later',1300,960,36,'i',tG,win(t,E('h2')+.4,E('h2',1)-.3),'m')
def s_palm(t):
    u=t-(E('h2',1)-.3);black();dots([[1150,520]],[1100],[(.012,.02,.035)]);R=rot(-90+8,180+14+3*np.sin(t*.5),6)
    body(3,(.05,-.05,.50),R,fov=40,L=(-.8,.35,-.7),sinA=.45,Lc=(1.05,1.05,1.1),amb=(.05,.075,.11));streaks(t*1.,900,1700,.55)
    A=win(t,E('h2',1)+.5,E('h2',2)-.35);panel(110,412,560,160,.62*A);text('tens of billions',150,430,72,'c',tW,A);text('through your thumbnail, every second',152,518,28,'i',tG,A)
VX=[];gz=np.random.default_rng(17)
for k in range(5):
    p=gz.uniform(-1,1,3)*[7,7,7]-[0,0,9];d=np.array([(0.85,.5,.1),(-.4,.9,.15),(.35,.93,.0),(.95,.25,-.05),(-.15,.98,.2)][k]);VX.append((p,d/np.linalg.norm(d)))
VT=[E('h2',2)+x for x in(2.3,3.9,5.4,6.9,8.1)]
def s_tank(t):
    u=t-(E('h2',2)-.3);an=.18+u*.018;ro=np.array([3.-.15*u,-13.4,3.2-.14*u]);F=np.array([np.sin(an)*.9,1,-.30+.008*u]);F/=np.linalg.norm(F);X=np.cross(F,[0,0,1]);X/=np.linalg.norm(X);U=np.cross(X,F);cam=np.stack([X,U,F],1)
    ht=[float((t>v)*np.exp(-max(t-v,0)*1.15)) for v in VT];ctx.disable(moderngl.BLEND);fvv=74
    for n,v in(('ht',ht),('vx',[p for p,_ in VX]),('vd',[d for _,d in VX]),('vc',[(.5,.85,1.6)]*5)): TANK.p[n].write(np.array(v,'f4').tobytes())
    TANK(fb,nz=nz,ro=ro,cam=cam,f=float(540/np.tan(np.radians(fvv/2))),tm=float(t))
    # the astronaut drifts on the water, for scale (a person in a tank 39 m across)
    P=np.array([1.6,1.0,-5.93+.03*np.sin(t*1.2)])-ro;pc=cam.T@P
    Rb=np.array([[1,0,0],[0,0,1],[0,1,0]],float) # body xyz -> world: y(up body)->world y, z(front)->world z
    W=np.array([[1,0,0],[0,1,0],[0,0,1]],float);th=.9+.05*u;W=np.array([[np.cos(th),-np.sin(th),0],[np.sin(th),np.cos(th),0],[0,0,1]]);body(0,pc,cam.T@W,fov=fvv,L=cam.T@np.array([0,0,1.]),sinA=.8,Lc=(.62,.55,.45),amb=(.10,.09,.07),k=2,t=t,up=cam.T@np.array([0,0,1.]))
    A=win(t,E('h2',2)+1.,E('i1')-.4);panel(120,888,760,122,.62*A);text('Super-Kamiokande, Japan',150,900,46,'c',tW,A);text('50,000 tons of water, 1 km under a mountain',152,962,26,'i',tG,A)
def s_dawn(t):
    u=t-(E('i1')-.35);DAWN(fb,nz=nz,tm=float(u),sx=.20,sy=-.10+.012+.0052*u*1.0,k=1.);add();L=np.array([.32,.02+.01*u*.1,1.])
    body(0,(-.80,-.20,6.2),rot(0,8+2*np.sin(u*.2),0),fov=30,L=L,sinA=.16,Lc=(3.0,1.7,.75),amb=(.035,.04,.06),k=1.,t=u*.35,vis=.6)
    T0=q('i2',0,1)+.7;A=win(t,T0,DUR-.9,1.,.8);text('A ball of glowing fog.',960,200,84,'cb',(1,.985,.95),A,'m')
    text('Solar numbers: Model S, Christensen-Dalsgaard et al., Science 272 (1996)  ·  Neutrinos: Super-Kamiokande Collaboration, Phys. Rev. D (2024)',960,1010,21,'i',(.85,.84,.82),A*.9,'m')
CUTS=[(0,s_open,{}),(E('a2')-.3,s_helmet,{}),(E('a3')-.35,s_go,{}),(E('b1')-.35,s_grow,{}),(E('b2')-.1,s_corona,{}),(E('b2',3)-.25,s_probe,{}),(E('b2',4)-.2,s_cook,{}),(E('c1')-.45,s_simmer,{}),(E('c1',2)-.35,s_cells,{}),(E('c2')-.35,s_dive,{}),(TH,s_nothing,{}),(E('c4')-.3,s_edge,{}),(E('d1')-.4,s_hand,{}),(E('d3')-.2,s_uniform,{}),
 (E('e1')-.3,s_section_fall,{}),(E('e1',3)-.2,s_float,{}),(E('f1')-.15,s_core,{}),(E('f2',2)-.2,s_heat,{}),(E('f3')-.25,s_big,{}),(E('g1')-.25,s_micro,{}),(E('g2')-.3,s_walk,{}),(E('g3')-.3,s_relay,{}),(E('g4')-.3,s_energy,{}),(E('h1')-.3,s_nu,{}),(E('h2')-.3,s_earth,{}),(E('h2',1)-.3,s_palm,{}),(E('h2',2)-.3,s_tank,{}),(E('i1')-.35,s_dawn,{})]
CS=[c[0] for c in CUTS]
prev=ctx.texture((W,H),4,dtype='f2');pfb=ctx.framebuffer([prev]);mixp=Pass('uniform sampler2D s;uniform float a;void main(){o=vec4(texture(s,uv).rgb*a,a);}')
NOX={s_nothing} # hard cut
INO=[c[1] for c in CUTS].index(s_nothing)
def frame(t):
    QT.clear();PQ.clear();LINES.clear();X=.28;w=1.;n=int(round(t*30));T4=CS[INO+1]+SH
    go=lambda i:CUTS[i][1](t if i<=INO else t-SH)
    i=INO if TH-1e-6<=t<T4-1e-6 else max(j for j in range(len(CS)) if CS[j]<=(t if t<TH else t-SH)+1e-6)
    d=t-CS[i]-(SH if i>INO else 0)
    if i>0 and d<X and CUTS[i][1] not in NOX:
        w=ss(0,1,d/X);go(i-1);ctx.copy_framebuffer(pfb,fb);QT.clear();PQ.clear();LINES.clear()
    go(i)
    if w<1: fb.use();add();mixp(fb,s=prev,a=float(1-w))
    fade=float(ss(0,.8,t)*(1-ss(DUR+SH-1.1,DUR+SH-.1,t)));bk=.085
    finish(n,fade=fade,bk=bk);flush2()
if __name__=='__main__':
    import sys,time
    ts=[float(x) for x in sys.argv[2:]] or [ (CS[i]+(CS[i+1] if i+1<len(CS) else DUR))/2 for i in range(len(CS))];ims=[]
    for t in ts: z=time.time();frame(t);im=read();ims.append(Image.fromarray(im).resize((960,540),Image.LANCZOS));print(round(t,2),round(time.time()-z,2),flush=True)
    n=len(ims);S=Image.new('RGB',(1920,540*((n+1)//2)))
    for i,m in enumerate(ims): S.paste(m,(i%2*960,i//2*540))
    S.save(sys.argv[1])
