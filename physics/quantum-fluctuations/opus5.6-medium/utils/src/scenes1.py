from eng import *
from warp import W as WP,M as MP,R as RR
def prov(s,a=1):text(s,-1.70,-.94,23,a*.8,(.80,.84,.90),320,al='l')
import json
T=json.load(open('t_old.json'));P=json.load(open('p_old.json'))
AM=np.array([1.0,.50,.16]);BLU=np.array([.22,.55,1.0]);WH=np.array([1,.97,.92])
TA=(1,.72,.42);TB=(.62,.82,1)
rng=np.random.default_rng(11)
# ---------- BOX
BOX=FS(CAMG+'''uniform float key,heat,dial,ang,rimL;uniform vec3 mpos;uniform float my;
float bx(vec3 p,vec3 b){vec3 q=abs(p)-b;return length(max(q,0))+min(max(q.x,max(q.y,q.z)),0);}
float bf(vec3 p,vec3 b,float e){p=abs(p)-b;vec3 q=abs(p+e)-e;return min(min(length(max(vec3(p.x,q.y,q.z),0))+min(max(p.x,max(q.y,q.z)),0),length(max(vec3(q.x,p.y,q.z),0))+min(max(q.x,max(p.y,q.z)),0)),length(max(vec3(q.x,q.y,p.z),0))+min(max(q.x,max(q.y,p.z)),0));}
float cap(vec3 p,vec3 a,vec3 b,float r){vec3 pa=p-a,ba=b-a;return length(pa-ba*clamp(dot(pa,ba)/dot(ba,ba),0,1))-r;}
vec3 ml(vec3 p){p-=mpos;float s=sin(my),c=cos(my);p.xz=vec2(c*p.x-s*p.z,s*p.x+c*p.z);return p;}
float mt(vec3 p){vec3 q=ml(p);float d=bx(q,vec3(.5,.33,.12))-.04;float w=bx(q-vec3(0,.03,.16),vec3(.43,.24,.02))-.012;return max(d,-w);}
vec2 map(vec3 p){vec2 r=vec2(bf(p-vec3(0,1.2,0),vec3(1.05),.022)-.006,1);
 float b=bx(p-vec3(0,.065,0),vec3(1.16,.055,1.16))-.01;if(b<r.x)r=vec2(b,2);
 float a=min(cap(p,vec3(0,.1,0),vec3(0,1.15,0),.016),min(cap(p,vec3(-.36,1.15,0),vec3(-.05,1.15,0),.02),cap(p,vec3(.05,1.15,0),vec3(.36,1.15,0),.02)));a=min(a,length(p-vec3(0,1.15,0))-.055);if(a<r.x)r=vec2(a,3);
 float m=mt(p);if(m<r.x)r=vec2(m,4);
 vec3 e=mpos+vec3(-.2,-.33,-.1);float k=min(cap(p,vec3(.95,.03,.95),vec3(1.05,.02,1.35),.018),cap(p,vec3(1.05,.02,1.35),e,.018));if(k<r.x)r=vec2(k,5);return r;}
vec3 nr(vec3 p){vec2 e=vec2(.0012,0);float d=map(p).x;return normalize(vec3(map(p+e.xyy).x-d,map(p+e.yxy).x-d,map(p+e.yyx).x-d)+1e-7);}
vec3 envm(vec3 d){float s=smoothstep(.42,.75,d.y)*smoothstep(.75,.3,abs(d.x))*smoothstep(-.6,.1,d.z+.2);vec3 c=key*vec3(1,.93,.84)*s*2.2+key*vec3(.02,.024,.03);
 c+=rimL*vec3(.25,.5,1)*smoothstep(.93,.99,dot(d,normalize(vec3(-.8,.35,-.6))))*2.5;c+=rimL*vec3(.02,.035,.06)*(d.y*.5+.5);return c;}
vec3 dialc(vec2 q){vec2 c=q-vec2(0,-.17);float r=length(c),a=atan(c.x,c.y);vec3 col=vec3(.95,.70,.40)*.62;float ink=0;
 ink=max(ink,smoothstep(.004,.0015,abs(r-.30))*step(abs(a),.9));
 float k=a/.15;float ti=abs(k-round(k))*.15*r;float big=mod(abs(round(k)),3.)<.5?1.:0.;ink=max(ink,smoothstep(.0045,.002,ti)*step(.30,r)*step(r,.325+.02*big)*step(abs(round(k)),6.));
 vec2 z=(q-vec2(0,.215));float ze=abs(length(z*vec2(1.5,1))-.021);ink=max(ink,smoothstep(.0055,.003,ze));
 col*=1-ink*.93;vec2 dn=vec2(sin(ang),cos(ang));
 float al=dot(c,dn),pe=abs(c.x*dn.y-c.y*dn.x);float sh=smoothstep(.014,.0,abs((c.x-.012)*dn.y-(c.y+.012)*dn.x))*step(.02,al)*step(al,.3);col*=1-.35*sh;
 float nd=smoothstep(.0055,.003,pe)*step(-.03,al)*step(al,.315);col=mix(col,vec3(.75,.06,.01),nd);col=mix(col,vec3(.02),smoothstep(.034,.03,r));
 col*=.55+.45*smoothstep(.55,.05,length(q-vec2(0,.05)));return col*smoothstep(.432,.426,abs(q.x))*smoothstep(.238,.232,abs(q.y-.03));}
vec3 shade(vec3 p,vec3 rd,float m){vec3 n=nr(p);vec3 L=normalize(vec3(.1,5,1.6)-p);float d=max(dot(n,L),0);vec3 rf=reflect(rd,n);float fr=pow(1-max(dot(n,-rd),0),4);
 vec3 al=vec3(.03);float sp=.5;if(m==1.){al=vec3(.05);sp=.9;}if(m==2.){al=vec3(.025);sp=.35;}if(m==3.){al=vec3(.35,.16,.07);sp=.9;}if(m==4.){al=vec3(.045,.042,.04);sp=.4;}if(m==5.){al=vec3(.015);sp=.3;}
 float ao=clamp(map(p+n*.1).x/.1,0.,1.);vec3 c=al*(d*key*2.2+rimL*.10*vec3(.5,.7,1)*(n.y*.5+.6))*ao+envm(rf)*sp*(.25+.75*fr)*ao;
 c+=heat*vec3(1,.13,.02)*(m==2.?.12:m==1.?.22:0.)*(1.2-.4*p.y);
 if(m==4.){vec3 q=ml(p);if(q.z>.12&&abs(q.x)<.45&&abs(q.y-.03)<.255)c=dialc(q.xy)*dial+envm(rf)*.04;}
 else c+=dial*al*vec3(1,.8,.5)*.6/(1+8*dot(p-mpos,p-mpos));return c;}
float march(vec3 ro,vec3 rd,float tm,int n,out float m){float t=0;m=0;vec3 iv=1/rd;vec3 bmin=vec3(-1.25,0,-1.25),bmax=vec3(2.6,2.4,2.6);vec3 a=(bmin-ro)*iv,b=(bmax-ro)*iv;vec3 lo=min(a,b),hi=max(a,b);float t0=max(max(lo.x,max(lo.y,lo.z)),0),t1=min(min(hi.x,min(hi.y,hi.z)),tm);if(t0>t1)return -1.;t=t0;
 for(int i=0;i<n;i++){vec2 d=map(ro+rd*t);if(d.x<.0009*t+.0003){m=d.y;return t;}t+=d.x;if(t>t1)break;}return -1.;}
vec3 glass(vec3 ro,vec3 rd,float tm){vec3 o2=ro-vec3(0,1.2,0),iv=1/rd,k=abs(iv)*1.04;vec3 a=-o2*iv-k,b=-o2*iv+k;float tn=max(a.x,max(a.y,a.z)),tf2=min(b.x,min(b.y,b.z));vec3 c=vec3(0);if(tn>tf2||tf2<0)return c;
 vec3 n=-sign(rd)*step(a.yzx,a.xyz)*step(a.zxy,a.xyz);float f=.045+.955*pow(1-abs(dot(n,rd)),5);if(tn>0&&tn<tm){vec3 r=reflect(rd,n);c+=envm(r)*f+vec3(.004,.007,.01)*(rimL+key);}
 vec3 n2=-sign(rd)*step(b.xyz,b.yzx)*step(b.xyz,b.zxy);if(tf2<tm)c+=envm(reflect(rd,n2))*(.045+.955*pow(1-abs(dot(n2,rd)),5))*.7;return c;}
vec3 fl(vec3 p){float d=length(p.xz-vec2(.2,.4));vec3 c=vec3(.028,.027,.027)*key*exp(-d*d*.045)*1.6+vec3(.004,.007,.012)*rimL*exp(-d*d*.03);
 float ao=clamp(bx(p-vec3(0,.065,0),vec3(1.16,.055,1.16))/.45,0,1);vec3 q=p-mpos;ao*=clamp(length(q.xz)/.8,.15,1);c*=.25+.75*ao;c+=dial*vec3(1,.75,.45)*.035*exp(-dot(q.xz-vec2(.1,.45),q.xz-vec2(.1,.45))*3.);c+=heat*vec3(1,.12,.02)*.035*exp(-d*d*.35);return c;}
void main(){vec3 ro=eye,rd=ray();float m;float tf0=rd.y<0?-ro.y/rd.y:60.;float t=march(ro,rd,min(tf0,40.),90,m);vec3 col;
 if(t>0){vec3 p=ro+rd*t;col=shade(p,rd,m);dep(p);col+=glass(ro,rd,t);}
 else if(rd.y<0&&tf0<40){vec3 p=ro+rd*tf0;col=fl(p)*smoothstep(16,5,length(p.xz));dep(p);
  if(length(p.xz)<5.){vec3 r=vec3(rd.x,-rd.y,rd.z);float m2;float t2=march(p+vec3(0,.002,0),r,20,45,m2);float f=.10+.7*pow(1-abs(rd.y),5);vec3 g=glass(p,r,t2>0?t2:50);if(t2>0)g+=shade(p+r*t2,r,m2);col+=g*f*smoothstep(5.,3.,length(p.xz));}
  col+=glass(ro,rd,tf0);}
 else{col=glass(ro,rd,50);gl_FragDepth=1;}
 o=vec4(col,1);}''')
G=1400;g0=np.c_[rng.uniform(-.98,.98,G),rng.uniform(.2,2.18,G),rng.uniform(-.98,.98,G)];gph=rng.uniform(0,6.28,(G,3,3));gfr=rng.uniform(.5,1.8,(G,3,3));gd=rng.uniform(0,1,G)
nn=rng.normal(size=20000)
def needle(t):  # independent readings joined smoothly, clearly random
    x=t*6;i=int(np.floor(x));f=x-i;f=f*f*(3-2*f);a=nn[i+100]*(1-f)+nn[i+101]*f
    y=t*17;j=int(np.floor(y));g=y-j;b=nn[j+9000]*(1-g)+nn[j+9001]*g
    return .19*a+.05*b
def box(t,mode='open'):
    M=np.array([1.55,.385,1.75])
    if mode=='open':
        q=key(t,[(0,(-1.5,1.7,6.9,.32,1.08,0,33)),(9.3,(-.6,1.5,5.7,.36,1.05,0,33)),(15.0,(1.15,.78,4.3,1.38,.50,1.4,30)),(22.3,(1.35,.62,3.35,1.52,.43,1.6,28))]) if t>9.3 else np.array([-1.5,1.7,6.9,.32,1.08,0,33])+(np.array([-.6,1.5,5.7,.36,1.05,0,33])-np.array([-1.5,1.7,6.9,.32,1.08,0,33]))*(t/9.3)**1.0
        pump=ss(P['box2'][0]+.2,P['box2'][1]+.2,t);k=1-.985*ss(P['box2'][1]+.3,P['box2'][1]+1.4,t);heat=1-ss(P['box2'][2]+.1,P['box2'][2]+1.5,t)
        dial=ss(11.3,12.0,t)*(1 if t>11.75 else (.35+.65*(np.sin(t*90)>0)));amp=ss(12.0,12.6,t);inten=ss(0,1.5,t)
    elif mode=='f1':
        u=(t-103)/6.5;q=np.array([.9,1.5,6.0,.3,1.05,0,33])*(1-ss(0,1,u))+np.array([.1,1.3,2.6,0,1.15,0,33])*ss(0,1,u);pump=1;k=.02;heat=0;dial=1;amp=1;inten=1
    else:
        u=ss(227,233,t)*.8+.2*np.clip((t-226)/13,0,1);q=np.array([-.6,1.6,6.8,.4,1.0,0,33])*(1-u)+np.array([1.38,.60,3.2,1.53,.42,1.6,28])*u;pump=1;k=.02;heat=0;dial=1;amp=1;inten=1
    cam=Cam(q[:3],q[3:6],q[6]);state(False,True);c.enable(mg.DEPTH_TEST);c.depth_func='<='
    BOX(**cam.u_(),key=float(k*inten),heat=float(heat*inten*(.16+.4*ss(6.3,7.6,t))),dial=float(dial*.72),ang=float(needle(RR.t)*amp),rimL=float(inten*(2.8 if mode=='f1' else .9)),mpos=M,my=.10)
    if pump<.999:
        d=np.sin(gph[:,0]+gfr[:,0]*t)*.05+np.sin(gph[:,1]+gfr[:,1]*t*1.7)*.03;p=g0+d
        u=np.clip((pump*1.6-gd*.6),0,1)[:,None];p=p*(1-u**2)+np.array([-.85,2.5,-.85])*u**2;p=np.clip(p,[-1,.13,-1],[1,2.6,1])
        C=(np.array([1,.8,.55])*.55)*(1-u)*(k*.9+.1)*inten;points(cam,p,C,.028)
    if mode=='open':
        for i,(s,a) in enumerate(zip(('air','light','heat'),P['box2'])):
            pass
# ---------- BOWL
BOWL=FS(CAMG+'''uniform vec3 mb;uniform float mr,ma,ca,li,spin;uniform vec4 cl;uniform float flash;
float bw(vec3 p){float r=length(p.xz);float f=(p.y-.22*r*r)/sqrt(1+.1936*r*r);float d=max(abs(f+.045)-.045,r-1.75);float ft=max(abs(r-.5)-.05,abs(p.y+.12)-.08);return min(d,ft)-.008;}
vec3 nr(vec3 p){vec2 e=vec2(.0015,0);float d=bw(p);return normalize(vec3(bw(p+e.xyy)-d,bw(p+e.yxy)-d,bw(p+e.yyx)-d)+1e-7);}
vec3 envm(vec3 d){float s=smoothstep(.55,.7,d.y)*smoothstep(.62,.5,abs(d.x+.25));return li*(vec3(1,.94,.86)*s*2.6+vec3(.012,.018,.028)*(1+d.y)+vec3(.3,.5,.9)*smoothstep(.9,.98,dot(d,normalize(vec3(.8,.3,-.6))))*1.3);}
float erfa(float x){float a=.147,y=x*x,l=log(1-min(1-1e-7,1-exp(-y*(1.412+a*y)/(1+a*y)))+1e-30);return sign(x)*sqrt(1-exp(-y*(1.412+a*y)/(1+a*y)));}
float gi(vec3 ro,vec3 rd,float tm){vec3 s=vec3(cl.y,cl.z,cl.y);vec3 a=(ro-vec3(0,cl.x,0))/s,b=rd/s;float A=dot(b,b),Bb=dot(a,b),C=dot(a,a);float t0=-Bb/A;float q=exp(-.5*(C-Bb*Bb/A));float k=sqrt(A*.5);return q*sqrt(3.14159/2/A)*(erfa((tm-t0)*k)+erfa(t0*k));}
void main(){vec3 ro=eye,rd=ray();float tm=60;vec3 col=vec3(0);float t=0;bool hit=false;float b=dot(ro-vec3(0,.3,0),rd);float dd=dot(ro-vec3(0,.3,0),ro-vec3(0,.3,0))-3.9;float h=b*b-dd;
 if(h>0){h=sqrt(h);t=max(-b-h,0.);float te=-b+h;for(int i=0;i<90;i++){float d=bw(ro+rd*t);if(d<.0008*t){hit=true;break;}t+=d*.9;if(t>te)break;}}
 float tfl=rd.y<0?(-.2-ro.y)/rd.y:1e3;
 if(hit){tm=t;vec3 p=ro+rd*t,n=nr(p);float r=length(p.xz);vec3 L=normalize(vec3(-.9,5,.9)-p);float d=max(dot(n,L),0);float sh=1;float ts=.03;for(int i=0;i<22;i++){float q=bw(p+L*ts);sh=min(sh,9*q/ts);if(sh<.02||ts>2.5)break;ts+=max(q,.03);}sh=clamp(sh,0,1);
  float fr=.05+.95*pow(1-max(dot(n,-rd),0),5);vec3 al=vec3(.035,.045,.06);float ring=smoothstep(.012,.004,abs(fract(r*4.)-.5)/4.);al*=1+.0*ring;
  if(mr>0){vec3 q=p-mb;float o2=length(q);sh*=mix(1,smoothstep(mr*.9,mr*2.2,length(cross(q,L))),ma*step(0,dot(-q,-L)*-1.+1e-3+1));}
  float gz=.5+.5*sin(r*46+2.*sin(atan(p.z,p.x)*3.));al*=.75+.25*gz*smoothstep(1.7,.3,r)+.15;col=al*d*sh*li*mix(1.5,.55,smoothstep(1.3,.2,r))+al*li*.10+envm(reflect(rd,n))*fr*.35*(.35+.65*sh);col+=li*vec3(.5,.6,.75)*.10*smoothstep(.03,.0,abs(r-1.74))*step(.5,p.y);
  vec3 cc=vec3(0,cl.x,0);vec3 v=cc-p;float dl=length(v);col+=ca*vec3(.2,.5,1)*(.10*max(dot(n,v/dl),0.)/(.08+dl*dl))*(.4+fr*3.);
  if(ma>0){vec3 w=mb-p;float e=length(w);col+=ma*vec3(1,.45,.12)*.012*max(dot(n,w/e)+.2,0.)/(.02+e*e);}
  dep(p);}
 else if(tfl<60){vec3 p=ro+rd*tfl;tm=tfl;float r=length(p.xz);col=vec3(.022,.023,.026)*li*exp(-r*r*.05)*(.12+.88*smoothstep(.5,2.6,length(p.xz-vec2(.35,-.3))));dep(p);}
 else gl_FragDepth=1;
 if(ma>0&&mr>0){vec3 q=ro-mb;float b=dot(q,rd),k=b*b-dot(q,q)+mr*mr;if(k>0){float ts=-b-sqrt(k);if(ts>0&&ts<tm){vec3 p=ro+rd*ts,n=(p-mb)/mr;vec3 L=normalize(vec3(-.9,5,.9)-p);float d=max(dot(n,L),0),fr=.05+.95*pow(1-max(dot(n,-rd),0),4);
   vec3 lp=n;float s=sin(spin),c=cos(spin);lp.xy=vec2(c*lp.x-s*lp.y,s*lp.x+c*lp.y);float sw=.5+.5*sin(lp.x*6+3*sin(lp.y*4+lp.z*3));
   vec3 back=pow(max(dot(refract(rd,n,.67),L),0.),6.)*vec3(1,.5,.15)*2.;vec3 m=mix(vec3(.75,.24,.04),vec3(1,.55,.2),sw)*(d*.9+.18)*li+back*li*.6+envm(reflect(rd,n))*fr+vec3(1,.42,.1)*.12;col=mix(col,m,ma);tm=mix(tm,ts,step(.5,ma));if(ma>.5)dep(p);}}}
 if(ca>0){float g=gi(ro,rd,tm);col+=ca*(vec3(.10,.36,1)*g*1.0/cl.y*.36+vec3(.45,.75,1)*g*g*.5/(cl.y*cl.y)*.13);}
 o=vec4(col,1);}''')
SX=.36;SY=.13;CY=.23
def bowl(cam,marble=None,mr=.17,ma=1,ca=0,sig=(SX,SY),cy=CY,li=1,spin=0):
    state(False,True);c.depth_func='<='
    BOWL(**cam.u_(),mb=marble if marble is not None else (0,9,0),mr=float(mr),ma=float(ma if marble is not None else 0),ca=float(ca),cl=(cy,sig[0],sig[1],0),li=float(li),spin=float(spin),flash=0.)
def ball_a(t):
    r=1.32;u=max(t-27.0,0);e=np.exp(-1.25*u)*(1-ss(3.2,4.4,u));w=5.6*u/(1+.0*u);x=-r*e*np.cos(w);z=r*.45*e*np.sin(w);
    sh=ss(P['ball2'][0]+.3,P['ball2'][1],t);mr=.17*(1-sh)+.045*sh;q=np.hypot(x,z);y=.22*q*q+.008+mr*1.03
    q2=key(t,[(24.8,(.5,3.6,5.2,0,.25,0,34)),(31.5,(-.3,3.0,4.6,0,.22,0,34)),(36.2,(-.15,1.9,2.5,0,.15,0,34)),(39.4,(0,1.8,2.4,0,.15,0,34))])
    cam=Cam(q2[:3],q2[3:6],q2[6]);cl=ss(36.2,37.6,t);s=.05+(.24-.05)*cl
    bowl(cam,(x,y,z),mr,1-ss(36.3,37.2,t),cl*1.0,(s,s*.42),.06+.09*cl,ss(24.8,26,t),-x/.17)
def clouds2(t,sg,x0=.86,y0=.05,sc=.17,a=1.):
    pass
CL=FS('''uniform vec4 a,b;uniform float k,cut;void main(){vec2 q=(uv*2-1)*vec2(16./9.,1);vec3 c=vec3(0);for(int i=0;i<2;i++){vec4 g=i==0?a:b;vec2 d=(q-g.xy)/g.zw;float e=exp(-.5*dot(d,d));float n=k*pow(.17*.17/(g.z*g.w),.5);c+=n*(vec3(.08,.32,1)*e*.75+vec3(.6,.82,1)*e*e*e*.35);}o=vec4(c,1);}''')
sp1=rng.normal(size=(2600,2));sp2=rng.normal(size=(2600,2))
def pair(cen1,cen2,s1,s2,h,a):
    state(True,False);CL(a=(*cen1,s1,h),b=(*cen2,s2,h),k=float(a),cut=0.)
    for sp,ce,s in((sp1,cen1,s1),(sp2,cen2,s2)):
        p=sp*[s,h]+ce;points(None,np.c_[p[:,0]*9/16,p[:,1],np.zeros(len(p))],np.array([.35,.6,1])*.16*a,3.2,depth=False,mn=1.)
def bracket(x,y,h,s,a,col):
    lines([[x,y-h]],[[x,y+h]],col*a,3.2)
def squeeze(t):
    s=key(t,[(41.7,[0]),(44.0,[.8]),(45.0,[.8]),(46.3,[0.]),(46.75,[0.]),(47.7,[.92])])[0];s=float(s);h=.115
    s1=.15*np.exp(-s);s2=.15*np.exp(s);a=ss(39.1,40.3,t);x=.84
    pair((-x,.06),(x,.06),s1,s2,h,a)
    for cx,s_ in((-x,s1),(x,s2)):
        g=AM*1.3 if cx<0 else BLU*1.5;m=2.35*s_+.03
        for q in(-1,1):bracket(cx+q*m,.06,.27,0,a,g);lines([[cx+q*m,.33]],[[cx+q*(m-.035),.33]],g*a,3.2);lines([[cx+q*m,-.21]],[[cx+q*(m-.035),-.21]],g*a,3.2)
    text('where it is',-x,-.42,52,ss(39.8,40.6,t),TA);text('how it’s moving',x,-.42,52,ss(40.1,40.9,t),TB)
    text('pinned down',-x,.5,36,ss(.6,1,s)*a);text('unsettled',x,.5,36,ss(.6,1,s)*a)
# looks
NL=600
lx=np.random.default_rng(1).normal(size=(NL,2))   # one fixed seed, no selection, no clipping
lt=np.r_[[71.75,75.25,76.2,77.05,77.7,78.2,78.6],np.zeros(NL-7)];n=NL-7;lt[7:]=78.8+3.6*(np.linspace(0,1,n+1)[1:])**.55
BW=.1;bins=np.round(lx[:,0]*SX/BW).astype(int);slot=np.zeros(NL,int);cnt={}
for i in range(NL):slot[i]=cnt.get(bins[i],0);cnt[bins[i]]=slot[i]+1
DY=.015;Y0=.98
def ball_b(t):
    q=key(t,[(48.4,(0,1.8,2.4,0,.12,0,34)),(58.5,(-.6,2.1,3.0,0,.12,0,34)),(70.4,(.6,2.5,3.7,0,.25,0,34)),(77,(.25,2.6,4.4,0,.5,0,34)),(80.5,(0,2.7,5.6,0,.86,0,34)),(85,(0,2.5,5.3,0,.86,0,34))])
    cam=Cam(q[:3],q[3:6],q[6]);cl=ss(52.7,54.4,t)
    last=t-lt[lt<=t][-1] if (lt<=t).any() else 9
    dip=1.;
    if t<78.7:dip=1-.75*np.exp(-last*2.2) if last<9 else 1.
    else:dip=.75
    s=.05+(SX-.05)*cl
    bowl(cam,(0,.008+.06,0),.055,1-ss(52.7,53.5,t),cl*dip,(s,.05+(SY-.05)*cl),.07+(CY-.07)*cl,1)
    f=env(t,49.8,53.0,.4,.6)
    if f>0:
        text('exactly here?',.36,-.00,42,env(t,50.2,53.1,.4,.5),TA,al='l');text('exactly still?',.36,-.13,42,env(t,51.2,53.1,.4,.5),TA,al='l')
        v=np.array([0,.07,0]);an=np.linspace(0,6.283,50);R=.13+.5*(1-ss(49.8,50.8,t));ring=v+np.outer(np.cos(an),cam.r)*R+np.outer(np.sin(an),cam.u)*R;poly(ring,AM*f*(1 if t<52.6 else .5),2.4,cam)
    text('possible places',-.0,-.89,46,env(t,56.0,59.2,.6,.6),TB);text('the cloud: steady',0,-.89,46,env(t,65.8,68.0,.5,.4),TB);text('the answer: different each time',0,-.89,46,env(t,68.2,71.2,.5,.5),TA)
    gh=env(t,60.6,65.75,.5,.35)
    if gh>0:
        def gp(z):
            z=np.asarray(z);r=.42*np.sin(6.1*z)+.16*np.sin(13.7*z+1);q=.30*np.sin(7.9*z+.6)+.14*np.sin(17.3*z);return np.c_[r,.10+.22*(r*r+q*q),q]
        tl=t-np.linspace(0,.42,40);poly(gp(tl),AM[None]*(1.5*gh*np.linspace(1,0,40)[:,None]**1.5),5,cam);points(cam,gp([t]),(AM*4.5*gh)[None],.16,depth=False)
        text('secretly rattling?',0,-.89,46,env(t,61.3,65.9,.5,.4),TA)
        x_=ss(64.2,64.7,t)
        if x_>0:lines([[-.42,-.89]],[[-.42+.84*x_,-.89]],np.array([1,.9,.8])*1.3*gh,4)
    prov('computed: position in the lowest-energy state of a bowl-shaped trap, 600 simulated looks',env(t,72,84.4))
    m=lt<=t
    if m.any():
        u=t-lt[m];hold=np.where(np.arange(m.sum())<7,.75,.12);v=np.clip((u-hold)/.7,0,1);v=(v*v*(3-2*v))[:,None]
        a=np.c_[lx[m,0]*SX,CY+.05*np.sin(lx[m,1]*5)+.2*((lx[m,0]*SX)**2),lx[m,1]*SX*.6];b=np.c_[bins[m]*BW,Y0+slot[m]*DY,np.zeros(m.sum())]
        fl=np.exp(-u*4)[:,None];C=AM*(1.3+5*fl*(np.arange(m.sum())<7)[:,None]);points(cam,a*(1-v)+b*v,C,.040+.12*fl[:,0]*(np.arange(m.sum())<7),depth=False)
    g=ss(81.0,82.0,t)
    if g>0:
        x=np.linspace(-1.15,1.15,120);y=Y0-.02+NL*BW*DY*np.exp(-.5*(x/SX)**2)/(SX*2.5066);k=int(119*g)+1;poly(np.c_[x,y,x*0][:k],BLU*2.2,3,cam)
        text('the quantum fluctuation',.56,.45,42,ss(81.4,82.2,t),TB,al='l')
# ---------- HELIUM
A_=np.load('atoms.npz');AR,HE=A_['ar'],A_['he']
JAR=FS(CAMG+'''uniform float a;uniform vec2 xs;void main(){vec3 rd=ray();vec3 c=vec3(0);for(int i=0;i<2;i++){float X=i==0?xs.x:xs.y;vec2 q=eye.xz-vec2(X,0),d=rd.xz;float A=dot(d,d),B=dot(q,d),C=dot(q,q)-1.99;float h=B*B-A*C;if(h<0)continue;h=sqrt(h);for(int k=0;k<2;k++){float t=(-B+(k==0?-h:h))/A;vec3 p=eye+rd*t;if(p.y<-.22||p.y>2.6)continue;vec3 n=vec3((p.x-X)/1.41,0,p.z/1.41);n=normalize(n);float f=pow(max(1-abs(dot(n,rd)),0.),3.5);vec3 r=reflect(rd,k==0?n:-n);
 float sb=smoothstep(.03,.0,abs(n.x+.72))*.5+smoothstep(.02,0.,abs(n.x-.8))*.25;c+=vec3(.55,.7,.9)*(f*.55+(k==0?sb*.35:0.))*smoothstep(2.6,2.3,p.y)+vec3(.6,.75,.95)*.5*smoothstep(.02,.0,abs(p.y-2.58))*(.3+f)+vec3(.6,.75,.95)*.35*smoothstep(.03,.0,abs(p.y+.2))*(.3+f);}}
 o=vec4(c*a,0);}''')
def helium(t,mont=False):
    f=(t-84.0)*30;f=np.clip(f,0,AR.shape[0]-1.01);i=int(f);w=f-i;ar=AR[i]*(1-w)+AR[i+1]*w;he=HE[i]*(1-w)+HE[i+1]*w
    if mont:
        f=(t-224.0)*30+500;i=int(f);w=f-i;he=HE[i]*(1-w)+HE[i+1]*w;q=np.array([2.2,1.5,5.0-.2*(t-224),2.2,1.05,0,34])
    else:q=key(t,[(83.6,(-2.2,1.5,7.6,-2.2,1.0,0,34)),(90.9,(-2.2,1.3,6.9,-2.2,1.0,0,34)),(93.4,(0,1.4,8.8,0,.95,0,34)),(103,(0,1.3,8.1,0,.95,0,34))])
    cam=Cam(q[:3],q[3:6],q[6]);o=np.array([2.2,0,0])
    if not mont:points(cam,ar-o,np.array([.85,.36,.10]),.44,1)
    hv=1 if mont else float(ss(91.0,92.4,t))
    if hv>0:points(cam,he+o,np.array([.13,.34,.75]),.36*hv+.001,1);points(cam,he+o,BLU*.05*hv,1.15,0)
    state(True,False);JAR(**cam.u_(),a=1.,xs=(-2.2 if not mont else 500,2.2 if hv>0 else 500))
    if mont:return
    TT=87-3*ss(85.8,87.15,t)-84*ss(89.7,92.6,t);s=f'{TT:.0f} K' if TT>=1 else 'near 0 K'
    a=env(t,85,103,.6,.6);v=ss(91.2,93.4,t)
    prov('illustration: motion exaggerated',a);text(s,-1.62,.86,56,a,(.95,.95,.92),300,al='l');text('argon' ,-.0*(1-v)-.80*v,-.79,42,a,TA);text('helium',.80,-.79,42,ss(92.6,93.6,t)*a,TB)
    text('still liquid',.80,-.91,34,env(t,97.0,103,.5,.6),TB);text('locked solid',-.80,-.91,34,env(t,97.0,103,.5,.6),TA)
