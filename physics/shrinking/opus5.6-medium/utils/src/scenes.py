from film import *
import film as X
Q=q
# ---------- Schwarzschild deflection, exact, for the black hole shot
from scipy.integrate import quad
def _defl(b):
    r=np.roots([1,0,-b*b,2*b*b]);r0=max(r[np.abs(r.imag)<1e-9].real);f=lambda u:2*u*0+2/np.sqrt(np.maximum((1/b**2-(1/r0-u*u)**2*(1-2*(1/r0-u*u)))/(u*u),1e-30));return 2*quad(f,1e-9,np.sqrt(1/r0),limit=200)[0]-np.pi
if os.path.exists('cache/defl.npy'): _T=np.load('cache/defl.npy')
else: _b=5.1962+10**np.linspace(-4,3,512);_T=np.array([_defl(b) for b in _b]);np.save('cache/defl.npy',_T)
dft=ctx.texture((512,1),1,_T.astype('f4').tobytes(),dtype='f4');dft.filter=(moderngl.LINEAR,)*2;dft.repeat_x=False
BH=Pass('''uniform sampler2D d;uniform float m,t,amp,fl;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
vec3 sky(vec2 a){vec2 g=a*9.;vec2 f=abs(fract(g)-.5);vec2 w=fwidth(g)*1.3;w=clamp(w,.004,.3);float l=max(smoothstep(.5-w.x-.012,.5,f.x),smoothstep(.5-w.y-.012,.5,f.y))*clamp(.05/max(w.x,w.y),0.,1.);vec3 c=vec3(.12,.24,.62)*l*.55;vec2 i=floor(a*70.),k=fract(a*70.)-.5;float s=step(.965,h(i));c+=s*exp(-dot(k,k)*60.)*vec3(.7,.8,1.)*.9*clamp(.08/max(w.x,w.y),0.,1.);return c*exp(-dot(a,a)*1.1);}
void main(){vec2 q=(uv-.5)*vec2(1,9./16.)/1.6;float th=length(q);vec3 c;if(m<.002){c=sky(q);}else{float b=th*60./m;if(b<5.1962){o=vec4(0,0,0,1);return;}float x=(log(b-5.1962)/2.302585+4.)/7.;float al=x>1.?4./b:texture(d,vec2(x*(511./512.)+.5/512.,.5)).r;float be=th-al;c=abs(be)>2.6?vec3(0):sky(q/th*be);
float e=(b-5.1962);c+=vec3(1.,.62,.28)*(1.5*exp(-e*5.)+.10*exp(-e*.9));}o=vec4(c*amp+vec3(1.,.8,.55)*fl*exp(-th*th*(70.)),1);}''')
def ladder3(cam,lit,a,far=16.,n1=34,cur=None):
    fb.use();add()
    ys=np.arange(0,n1+1.);P=np.stack([np.zeros_like(ys),-ys,np.zeros_like(ys)],1);z=cam(P)[1];inv=((P-cam.pos)@cam.R.T)[:,2]>.35
    for k in range(n1+1):
        if not inv[k]: continue
        f=np.exp(-(z[k]/far)**2)*a;L=ss(-.5,.5,lit-k);col=np.array([1.,.55,.18])*1.5*L+np.array([.30,.42,.75])*.42*(1-L);p=cam(np.array([[-.9,-k,0],[.9,-k,0]],float))[0];w=np.clip(.030*cam.px(z[k]),.9,16);line(np.linspace(p[0],p[1],8),col*f,w);
    y=np.linspace(0,-n1,n1*8+1)
    for sx in(-.9,.9):
        S_=np.stack([np.full_like(y,sx),y,np.zeros_like(y)],1);m=((S_-cam.pos)@cam.R.T)[:,2]>.35;xy,zz=cam(S_[m]);
        if len(xy)>2: L=ss(-.5,.5,lit+y[m])[:,None];line(xy,(np.array([1.,.55,.18])*.9*L+np.array([.30,.42,.75])*.32*(1-L))*np.exp(-(zz/far)**2)[:,None]*a,np.clip(.022*cam.px(zz),.9,12))
def title(t):
    a=win(t,14.2,18.75,.9,.5)
    k=win(t,12.4,18.9,1.4,.5)
    if k>0: ladder3(Cam((.0,2.2-.9*(t-12.4)*.35,2.1),(0,-5.5-.5*(t-12.4),-.2),52),3.5+0*t,k*(.6-.32*a),9.)
    if a>0:
        fb.use();add();v=np.array([[[0,330],[1920,330]],[[0,540],[1920,540]],[[0,750],[1920,750]]],float);al=[0,.72*a,0]
        for i in range(2): fill(v[i],v[i+1],(0,0,0),0) if 0 else None
        text('What If I Kept Shrinking?',960,575,124,'c',tW,a,'m',tr=1.5)
def mark(n,s,x,y,col,a): text(s,x,y,27,'i',col,a)
def recap(t):
    a=win(t,232.0,241.0,.8,.45)
    if a<=0: return
    fb.use();add();x=700;y0=70;sp=27.6;b0=Q('j1',1);nl=float(np.interp(t,[b0-.1,b0+2.0],[0,18]))
    for k in range(35):
        y=y0+k*sp;L=ss(-.5,.5,nl-k+.4);col=np.array([1.,.55,.18])*1.25*L+np.array([.30,.42,.75])*.32*(1-L);line(np.array([[x,y],[x+92,y]]),col*a,2.2)
        if k: 
            for s in(0,92): line(np.array([[x+s,y-sp],[x+s,y]]),col*a*.7,1.6)
    for k,s in((0,'your hand'),(4,'a living cell'),(5.3,'the limit of ordinary light'),(7.7,'DNA'),(9,'an atom'),(13.3,'its nucleus'),(13.8,'a proton'),(18,'the deepest any experiment has seen')):
        L=float(ss(-.5,.5,nl-k+.4));yy=y0+k*sp+(-6 if k==13.3 else 10 if k==13.8 else 0);text(s,x+130,yy+9,27,'im' if k==18 else 'i',tAM if k==18 else tW,a*L)
    d=float(ss(0,.7,t-Q('j1',2)))*a;text('dark',x+130,y0+26*sp+14,54,'ci',(.55,.66,.95),d);text('the Planck length',x+130,y0+34*sp+9,27,'i',(.55,.66,.95),d);yb=y0+18.6*sp;line(np.array([[x+112,yb],[x+112,y0+33.4*sp]]),np.array([.30,.42,.75])*.8*d,1.4)
    text('18 rungs explored',x-40,y0+9*sp+9,32,'im',tAM,a*float(ss(17,18,nl)),'r');text('16 rungs unknown',x-40,y0+26*sp+9,32,'im',(.55,.66,.95),d,'r')
def deep(t):
    # descent below the last explored rung
    a=win(t,192.7,210.7,1.0,.6)
    if a<=0: return
    u=float(kf(t,(194.6,18.),(202.0,34.)));k=float(ss(201.6,204.5,t))
    cam=Cam((2.3,-u+2.0,4.6),(.55+.95*k,-u-.9+.75*k,0),46);ladder3(cam,18,a,13.)
    p=cam(np.array([[-.9,-u,0],[.9,-u,0]]))[0];fb.use();add();dots([(p[0]+p[1])/2],70,np.array([.5,.7,1.])*.35*a);dots([(p[0]+p[1])/2],13,np.array([.8,.9,1.])*1.8*a)
    n=int(round(u));an=a*win(t,194.2,206);text(f'rung {n}',p[1][0]+46,p[1][1]-4,46,'im',tW,an);pten(-(n+1),p[1][0]+46,p[1][1]+44,34,(.62,.74,1.),an)
    if t<196.4: text('no experiment has seen much below here',p[1][0]+46,p[1][1]+88,26,'i',tAM,a*win(t,194.0,196.2,.4,.3))
    g=win(t,Q('i2',1)+2.4,210.6,.6,.5)
    if g>0:
        c=np.array([1330.,560.]);R=230;fb.use();add();an_=np.linspace(np.pi*1.0,0,80);line(c+R*np.stack([np.cos(an_),-np.sin(an_)],1),np.array([.6,.7,.95])*.8*g,2.4)
        for i in range(9): z=np.pi*(1-i/8);d=np.array([np.cos(z),-np.sin(z)]);line(np.array([c+d*(R-(26 if i%4==0 else 14)),c+d*(R-4)]),np.array([.7,.8,1.])*g,1.8)
        f=float(ss(0,2.2,t-Q('i2',1)-3.6));z=np.pi*(1-f*1.0);z=np.clip(z,.06,np.pi-.06);d=np.array([np.cos(z),-np.sin(z)]);line(np.linspace(c,c+d*(R-40),6),np.array([1.,.5,.15])*1.8*g,4.);dots([c],20,np.array([1.,.6,.25])*g,3)
        text('E',c[0]-R,c[1]+36,34,'ib',tG,g,'m');text('F',c[0]+R,c[1]+36,34,'ib',tG,g,'m');text('one particle',c[0],c[1]+104,38,'im',tW,g,'m');text('≈ a full tank of gasoline',c[0],c[1]+154,38,'im',tAM,g,'m');text('about 2 billion joules',c[0],c[1]+200,27,'i',tG,g,'m')
def hole(t):
    a=win(t,209.9,220.3,.8,.8)
    if a<=0: return
    t1=Q('i3',0,1)-.75;m=float(1.0*ss(0,2.6,t-t1)) if t>t1 else 0;fl=float(np.exp(-max(t-t1,0)*2.2)*(t>t1)*3+ .5*ss(210.6,t1,t)**2*(t<=t1));m*=1+.05*(t-t1)
    ctx.disable(moderngl.BLEND);BH(fb,d=dft,m=float(m),t=float(t),amp=float(a*(1-.0*fl)),fl=fl*a);add();fb.use()
    if t<t1+.3: # a probing wave packed into a smaller and smaller spot, with an ever shorter wavelength
        u=(t-210.3)/(t1-210.3);R0=760*(1-ss(0,1,u))**1.25+7;lam=R0/5.5;n=int(R0/lam)
        for k in range(7): 
            r_=R0*(1-k/7.);ring(np.array([960.,540.]),r_,(1.,.62,.28),a*(.25+.75*u)*(1-k/9.)*.8*(1-ss(t1-.05,t1+.3,t)),1.6)
    text('what our best theories suggest; far beyond any experiment',960,1000,26,'i',tG,win(t,213.4,219.6)*.95,'m')
GRD=Pass('''uniform float a,z,mel,t;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
void main(){vec2 p=(uv-.5)*vec2(16,9);vec2 w=vec2(n(p*.9+t*.4),n(p*.9+9.-t*.35))-.5;p+=w*mel*2.6+(vec2(n(p*4.-t),n(p*4.+5.+t))-.5)*mel*1.2;float c=0.;for(int i=0;i<3;i++){float s=exp2(mod(z+float(i),3.)-1.);float f=smoothstep(0.,.8,mod(z+float(i),3.))*(1.-smoothstep(2.2,3.,mod(z+float(i),3.)));vec2 g=p/s;vec2 q=abs(fract(g)-.5);float e=(.5-max(q.x,q.y))*s;c+=f*(exp(-e*e*(900.-860.*mel))*.6);}
o=vec4(vec3(.10,.20,.50)*c*a*(1.-.8*mel),0);}''')
def planck(t):
    a=win(t,219.7,232.6,.8,.7)
    if a<=0: return
    s2=Q('i4',2);mel=float(ss(s2-.2,s2+2.4,t));z=float(.55*min(t-219.7,s2-219.7)+.55*np.clip(t-s2,0,1.6)*(1-.31*np.clip(t-s2,0,1.6)));GRD(fb,a=a*.9,z=z,mel=mel,t=float(t));fb.use();add()
    k=a*(1-float(ss(s2-.3,s2+.7,t)));e=win(t,219.9,223.2,.6,.6)*a
    text('The Planck length',960,500,92,'c',tW,e,'m');pw=text;x=960
    if e>0: text('1.6 × ',x-52,585,44,'i',tAM,e,'r');pten(-35,x-48,585,44,tAM,e,'l',unit=' meters')
    s=k*float(ss(222.6,223.6,t))
    if s>0:
        fb.use();add();R=265;c1,c2=np.array([800.,520.]),np.array([1120.,520.]);dots([c1],R*1.0,np.array([1.,.45,.15])*.16*s,3);dots([c2],R*1.0,np.array([.2,.5,1.])*.16*s,3);ring(c1,R,(1.,.55,.2),s*1.1,2.);ring(c2,R,(.35,.65,1.),s*1.1,2.)
        text('gravity',c1[0]-95,532,44,'c',tAM,s,'m');text('quantum physics',c2[0]+115,532,38,'c',tCY,s,'m');h=s*float(ss(0,.6,t-Q('i4',1)-3.3));text('?',960,560,120,'c',tW,h,'m');text('no tested theory for both at once',960,875,30,'i',tW,h,'m')
    text('smaller?',960,565,110,'ci',(.75,.84,1.),win(t,s2+.7,232.4,.9,.8),'m',tr=2)
def wave(W,t):
    a=win(t,Q('d2',2)-.3,Q('d3')+1.0,.8,.8)
    if a<=0: return
    px=500e-9/W*1920;x=np.linspace(-60,1980,900);y=560+min(px*.20,150)*np.sin((x-960)/px*TAU-t*2.4);fb.use();add();env=np.exp(-((x-960)/900)**4)
    line(np.stack([x,y],1),np.array([.35,1.,.50])*(env*a*1.3)[:,None],3.2);line(np.stack([x,y],1),np.array([.3,1.,.45])*(env*a*.16)[:,None],18)
    yb=560+min(px*.2,150)+58;c=np.array([.6,1.,.72])*a;xa,xb=960-px/2,960+px/2;line(np.array([[xa,yb],[xb,yb]]),c,1.6);line(np.array([[xa,yb-10],[xa,yb+10]]),c,1.4);line(np.array([[xb,yb-10],[xb,yb+10]]),c,1.4);text('one wave of green light: 0.5 micrometer',960,yb+46,28,'im',(.72,1.,.80),a,'m')
def labels(W,t):
    Wn=W*1e9
    a=win(t,Q('c1',2)+.1,43.7,.4,.4)
    if a>0: P=np.array(X.PORE)/100-0;p=np.array([960+P[0]/W*1920,540-P[1]/W*1920]);lab('sweat pore',p,p+[-190,-110],a)
    V=lambda:View(Wn,(0,0,0),.16*np.sin(t*.05)+.05,.12*np.cos(t*.04)+.04,.25*np.sin(t*.025))
    a=win(t,Q('d1',1)+.3,Q('d1',2)+.2,.5,.4)
    if a>0: p=V().px(G.CC+np.array([4500.,2300,0]))[0];lab('one living skin cell',p,[1370,250],a)
    a=win(t,Q('d1',2)+1.,67.2,.4,.4)
    if a>0: p=V().px(G.NC)[0];text('nucleus',p[0],p[1]+14,46,'im',tW,a,'m')
    for i,(s,o) in enumerate((('X-rays',.1),('electrons',.95),('particle colliders',1.7))): text(s,960+(-330,0,350)[i],965,36,'im',tW,win(t,Q('d3',1)+o,Q('d3',2)+1.0,.35,.6),'m')
    text('invented colors',960,965,36,'ci',tAM,win(t,Q('d3',2)+.75,Q('e1')+.6,.4,.5),'m')
    a=win(t,Q('e1')+.9,93.6,.5,.5)
    if a>0:
        v=V();p=v.px(np.array(X.LD))[0];lab('DNA',p,[1300,215],a,tAM);p=v.px(np.array(X.LH))[0];lab('protein spool',p,[1360,830],win(t,Q('e1')+2.0,93.6,.5,.5),(.72,.74,1.))
    text('atom positions measured with X-rays (PDB 1KX5)',1828,60,22,'i',tG,win(t,96.2,102.6),'r')
    a=win(t,Q('f1',1)-.2,Q('f1',2)+.2,.4,.4);lab('carbon atom',(1010,500),(1330,300),a)
    a=win(t,Q('f1',3)+.4,114.5,.5,.5);text('electron cloud, calculated',960,975,26,'i',tG,a,'m')
    a=win(t,Q('g1',2)-.1,147.6,.5,.5)
    if a>0:
        v=View(W*1e15,nuc_center(W,t) if W<2e-14 else (0,0,0),*angles(t));N=nucl(t);i=PI;p=v.px(N[i])[0];lab('proton',p+[20,-20],[1350,235],a,tAM);j=X.NI;p=v.px(N[j])[0];lab('neutron',p,[1390,800],win(t,Q('g1',2)+.7,147.6,.5,.5),(.68,.78,1.))
    a=win(t,Q('g2',1)+.5,Q('g2',2)+4.6,.4,.5)
    if a>0:
        v=View(W*1e15,nuc_center(W,t),*angles(t));
        for i in range(3): p=v.px(quarks(t)[i]+nucl(t)[PI])[0];text(('up quark','down quark','up quark')[i],p[0]+26,p[1]-22,25,'im',tW,a*(1 if W<4.2e-15 else 0))
    a=win(t,Q('g2',2)+1.6,163.6,.6,.5)
    if a>0:
        x0,x1,y=560.,1560.,960.;b=float(ss(0,1.2,t-Q('g2',3)+.1));fb.use();add();fill(np.array([[x0,y],[x0+10,y]]),np.array([[x0,y+26],[x0+10,y+26]]),np.array(AM)*1.1*a,0.)
        if b>0: fill(np.array([[x0+13,y],[x0+13+(x1-x0-13)*b,y]]),np.array([[x0+13,y+26],[x0+13+(x1-x0-13)*b,y+26]]),np.array([.75,.18,.36])*.8*a,0.)
        text('masses of the three quarks: about 1%',x0,y-18,27,'im',tAM,a);text('energy: about 99%',x1,y-18,27,'im',(1.,.62,.72),a*b,'r')
    a=win(t,Q('h2',2)+.2,186.5,.5,.6)
    if a>0:
        R=.84e-18/W*1920;c=np.array([960.,540.]);fb.use();add();ring(c,R,(1.,.7,.35),a*.8,1.7,dash=22);y=max(540-R-18,80);text('one thousandth of a proton’s width',960,y,28,'im',tAM,a*float(1-ss(500,640,R)),'m')
    text('the nucleus is drawn larger than life here, and the haze dimmed, so you can see it',960,880,25,'i',tG,win(t,121.6,130.6),'m')
    text('the dot is drawn large enough to see; no size has ever been measured',960,880,25,'i',tG,win(t,Q('h2',1),191.8),'m')
def frame(t):
    W=Wt(t);dark=12.4<t<18.6 or 193.9<t<240.95
    if dark: fb.use();ctx.disable(moderngl.BLEND);ctx.clear(.0045,.006,.015,0);add()
    else: scene(W,t,ex=1-float(win(t,240.9,246,.1,.1)))
    b=win(t,67.6,79.6,2.2,1.3);sat=1-win(t,77.6,86.6,1.2,1.3)
    if W<2e-4 and not dark and (b>0 or sat<1): post(sig=106e-9/W*1920*b,sat=sat,tint=(.86,.95,1.08))
    # fades around the title, the ladder and the return
    f=1.
    if t<20: f=float(1-ss(11.6,12.4,t)) if t<15 else float(ss(18.6,19.3,t))
    if t<2: f=float(ss(0,1.4,t))
    if 192<t<194.5: f=float(1-ss(192.7,193.9,t))
    if 240.9<t<242: f=float(ss(240.9,241.3,t))
    if f<1 and not dark: fb.use();add();v=np.array([[[0,0],[1920,0]],[[0,1080],[1920,1080]]],float);fill(v[0],v[1],(0,0,0),1-f)
    title(t);deep(t);hole(t);planck(t);recap(t)
    h=max(win(t,Q('b2')-.2,193.4,.8,.8),win(t,241.0,246.8,.4,.8))
    if h>0: fb.use();add();shadeL(.80*h);hud(W,h,t);sbar(W,h if t<193.5 else 0)
    if not dark: wave(W,t);labels(W,t)
    e=win(t,247.9,253,.8,.1);text('Every size shown is to scale, except the',1828,940,22,'i',tG,e*.9,'r');text('dots for quarks and the distant nucleus',1828,972,22,'i',tG,e*.9,'r');text('DNA structure: PDB 1KX5 (Davey et al., 2002)',1828,1004,22,'i',tG,e*.9,'r');text('Quark size limit: ZEUS (2016)',1828,1036,22,'i',tG,e*.9,'r')
    g=win(t,Q('j2',1)-.2,253,1.,.1)
    if g>0: u=bl(W,.05,.3);p=np.array([[960-.050*u/W*1920,540-.024*u/W*1920]]);fb.use();add();dots(p,60,np.array([1.,.75,.4])*.55*g*(.8+.2*np.sin(t*2.4)));dots(p,9,np.array([1.,.9,.7])*1.6*g)
    expo=1.;fd=1-float(ss(DUR-1.5,DUR-.1,t))
    finish(int(t*FPS),expo,fd,bk=.040);flush2()
import eng
def flush2():
    fxaa();eng.flush()
