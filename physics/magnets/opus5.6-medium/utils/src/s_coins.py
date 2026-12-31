from gfx import *
F0,F1=53.8,84.2
NX,NY=81,47;rng=np.random.default_rng(21)
s=rng.choice([1,-1],(NY,NX));cy,cx=NY//2,NX//2
s[cy,cx]=-1
for a,b_ in((0,1),(0,-1),(1,0),(-1,0)):s[cy+a,cx+b_]=1
for a,b_,v in((1,1,-1),(1,-1,1),(-1,1,1),(-1,-1,-1),(0,2,-1),(0,-2,-1),(2,0,-1),(-2,0,1)):s[cy+a,cx+b_]=v
def sched(t):
    # (attempt rate per s, T)
    if t<66.5:return 0,1
    if t<69.6:return 2.4,.9
    if t<75.6:return 2.6,.9+7*smooth((t-69.6)/1.2)
    if t<76.9:return 3.2,.5
    if t<78.6:return 3.2,8
    return 2.4,3.2
FR=np.arange(int(F0*24)-1,int(F1*24)+3);ST=[];LF=[]
lf=np.full((NY,NX),-9.);cur=s.copy();done=False
for f in FR:
    t=f/24;r,T=sched(t)
    if t>=65.75 and not done:cur[cy,cx]=1;lf[cy,cx]=t;done=True
    if r:
        for par in(0,1):
            h=np.roll(cur,1,0)+np.roll(cur,-1,0)+np.roll(cur,1,1)+np.roll(cur,-1,1)
            m=((np.add.outer(np.arange(NY),np.arange(NX))&1)==par)&(rng.random(cur.shape)<r/24)&(t-lf>.42)
            new=np.where(rng.random(cur.shape)<1/(1+np.exp(-2*h/T)),1,-1)
            ch=m&(new!=cur);cur=np.where(ch,new,cur);lf=np.where(ch,t,lf)
    ST.append(cur.copy());LF.append(lf.copy())
X,Y=np.meshgrid(np.arange(NX)-cx,np.arange(NY)-cy);X=X.ravel()*1.;Y=Y.ravel()*1.;N=X.size
R=np.hypot(X,Y);HOP=rng.uniform(.5,1,N);J=rng.uniform(0,6.3,(3,N))
ISC=(X==0)&(Y==0);ISN=(np.abs(X)+np.abs(Y)==1)
_c=Prog('''float seg(vec2 p,vec2 a,vec2 b){vec2 q=p-a,r=b-a;return length(q-r*clamp(dot(q,r)/dot(r,r),0.,1.));}
float arrow(vec2 p){return min(seg(p,vec2(0,-.21),vec2(0,.21)),min(seg(p,vec2(0,.21),vec2(-.13,.07)),seg(p,vec2(0,.21),vec2(.13,.07))))-.034;}
float hgt(vec2 p){float a=smoothstep(.0,.018,arrow(p));float r=length(p);float rim=smoothstep(.355,.375,r);return a*.018+rim*.02;}
void main(){vec3 V=normalize(eye-wp),N=normalize(wn);bool top=ln.z>.6,bot=ln.z<-.6;float side=lp.z;
 vec3 base=side>0.?vec3(1.,.46,.075):vec3(.05,.20,.92);float ro=.27;vec3 em=vec3(0);
 if(top||bot){vec2 g=vec2(hgt(lp.xy+vec2(.004,0))-hgt(lp.xy-vec2(.004,0)),hgt(lp.xy+vec2(0,.004))-hgt(lp.xy-vec2(0,.004)))/.008;
  vec3 tx=normalize(dFdx(wp)),ty;vec3 X=e.xyz; // spare
  float a=c.w;vec3 ex=vec3(1,0,0),ey=vec3(0,cos(a),sin(a));N=normalize(N-(ex*g.x+ey*g.y)*.8);
  float in_=smoothstep(.012,-.006,arrow(lp.xy));base=mix(base,base*.25+vec3(1.,.95,.85)*.0,in_*0.);em=mix(vec3(0),(side>0.?vec3(1.,.80,.42):vec3(.45,.72,1.)),in_)*.55;ro=mix(ro,.5,in_);}
 vec3 col=pbr(N,V,base,.72,ro,1.)*1.05+base*.05+em*e.x;col+=base*e.y*.9;col*=e.z;F=fin(col);}''')
_t=Prog('''uniform float heat;float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
void main(){vec3 V=normalize(eye-wp);vec2 q=fract(wp.xy+.5)-.5;float r=length(q);float ao=mix(.25,1.,smoothstep(.40,.62,r));
 vec3 col=pbr(vec3(0,0,1),V,vec3(.018,.021,.03),0.,.42,ao);
 float n=ns(wp.xy*.7+vec2(0,-t*.9))*.6+ns(wp.xy*1.9+vec2(t*.5,-t*1.7))*.4;col+=heat*vec3(1.,.16,.02)*(.10+1.5*n*n*n)*.62;F=fin(col);}''')
prof=[(0,-.055),(.40,-.055),(.435,-.03),(.435,.03),(.40,.055),(0,.055)]
co=Inst(_c,*lathe(prof,30,40),N);pl=Inst(_t,*plane(70,-.075),1);pl.cast=False;pl.set((0,0,0,1),[(0,0,0)],(1,1,1,1),(1,1,1,1));ov=Ov()
def frame(t):
    i=max(0,min(len(ST)-1,int(round(t*24))-FR[0]));st=ST[i].ravel();x=np.clip((t-LF[i].ravel())/.40,0,1);x=x*x*(3-2*x)
    ang=np.where(st>0,0,math.pi)-math.pi*(1-x)
    z=np.sin(math.pi*x)*(.42+.35*HOP)
    heat=smooth((t-68.6)/1.2)*(1-smooth((t-75.4)/1.0))+smooth((t-76.8)/.6)*(1-smooth((t-78.4)/.8))
    z=z+heat*.05*np.abs(np.sin(t*17+J[0]));ang=ang+heat*.09*np.sin(t*21+J[1])
    # arrival wave: coins tumble in
    a=np.clip((t-54.0-R*.055)/.75,0,1);ar=1-(1-a)**3
    z=z+(1-ar)*5;ang=ang+(1-ar)*5
    foc=smooth((t-63.4)/.8)*(1-smooth((t-66.3)/.8))
    gz=win(t,59.75,60.9,.25);bz=win(t,60.95,62.4,.25)
    ex=np.ones((N,4));k=np.cos(ang)
    ex[:,2]=1-foc*.86*~(ISC|ISN)-.75*gz*(k<0)-.75*bz*(k>=0)
    ex[:,1]=.10*foc*ISN+.35*foc*ISC*win(t,64.6,66.4,.3)+.12*gz*(k>0)+.25*bz*(k<0)
    ex[:,3]=np.where(a>0,1,1e-4)
    z=z+foc*(ISC*.30+ISN*.12)
    # camera
    A=smooth((t-62.3)/1.7);B_=smooth((t-66.4)/2.4);C_=smooth((t-79.0)/4.6)
    d=13.5-6.6*A+7.0*B_+C_**2*34;el=math.radians(50+6*A-8*B_+41.9*C_);az=-.16+.10*math.sin((t-54)*.13)+.0
    az*=1-C_
    d-=.9*smooth((t-54)/6)
    eye=np.array((d*math.cos(el)*math.sin(az),-d*math.cos(el)*math.cos(az),d*math.sin(el)));tg=(0,0,.05)
    q=np.stack([np.sin(ang/2),0*ang,0*ang,np.cos(ang/2)],1)
    col=np.ones((N,4));col[:,3]=ang
    co.set(q,np.stack([X,Y,z],1),col,ex)
    scene([pl,co],eye,tg,34,light=(-.45,.35,.8),fogd=.045,fog0=d+1,warm=heat*.8,shc=(0,0,0),shr=min(11+d*.55,30),t=t,heat=heat*(1-.0*foc),up=(0,math.sin(el*1.),math.cos(el)) )
    ov.clear();f=win(t,75.0,78.9,.4)
    if f>0:
        g=smooth((t-75.0)/.7)*-.0;kx=-.85*smooth((t-75.9)/.7)+1.7*smooth((t-76.9)/.6)
        c=ov.c;gr=cairo.LinearGradient(0,800,0,1080);gr.add_color_stop_rgba(0,0,0,0,0);gr.add_color_stop_rgba(1,0,.005,.02,.92*f);c.set_source(gr);c.rectangle(0,800,W,280);c.fill()
        y=960;ov.line([(W/2-330,y),(W/2+330,y)],5,(.5,.56,.7),.7*f);ov.line([(W/2,y-14),(W/2,y+14)],3,(.7,.75,.9),.7*f)
        ov.dot(W/2+kx*330,y,17,UIG if kx<0 else (1,.36,.16),f)
        ov.text(W/2-370,y+14,'AGREEMENT',40,UIG,f*(1-.55*(kx>.3)),1,track=5);ov.text(W/2+370,y+14,'NOISE',40,(1,.45,.25),f*(1-.55*(kx<-.3)),0,track=5)
    f=win(t,79.0,83.6,.5)
    if f>0:
        c=ov.c;gr=cairo.LinearGradient(0,0,0,300);gr.add_color_stop_rgba(0,0,.005,.02,.9*f);gr.add_color_stop_rgba(1,0,0,0,0);c.set_source(gr);c.rectangle(0,0,W,300);c.fill()
        ov.text(W/2,150,'THE ISING MODEL',58,UIW,f,.5,track=14)
    return post(focus=np.linalg.norm(eye-np.array(tg)),dof=20*(1-C_),maxr=11,bloom=.05,expo=.74,ov=ov.done(),seed=int(t*24))
