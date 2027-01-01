"""Everything seen through a camera. Every ray is followed back in time: a point at path length s sent its light at t = T - k*s (k=1: real light, k=0: 'measured', all at one moment).
In the moving object's own frame that ray is again a straight line, so the picture is exact for any distance."""
from eng import *
COM='''
#define PI 3.14159265
uniform vec3 cp;uniform mat3 cR;uniform float cf;uniform vec4 rect;uniform float tm;uniform int aa;
float h1(float n){return fract(sin(n)*43758.5453);}
float h2(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*no(p);p=p*2.03+7.1;a*=.5;}return s;}
'''
SALT=Pass(COM+'''
uniform int env;                 // 0 salt flat at dusk, 1 dark slate seen from above
uniform vec4 oa;uniform vec4 pa; // moving object: x0,y,z,half size ; beta, stretch g, delay k, arrival time T
uniform int ka;                  // 0 none, 1 die, 2 ball
uniform vec4 ob;uniform float yb;uniform int kb; // object at rest, turned by yb
uniform vec3 sun;uniform float alp;uniform float dusk;uniform float ghost;
vec3 sky(vec3 d){
  float e=max(d.y,0.),az=atan(d.x,-d.z);
  vec3 c=mix(vec3(1.25,.50,.20),vec3(.80,.32,.30),smoothstep(0.,.045,e));c=mix(c,vec3(.30,.20,.36),smoothstep(.03,.13,e));c=mix(c,vec3(.055,.085,.21),smoothstep(.10,.42,e));c=mix(c,vec3(.014,.026,.085),smoothstep(.35,1.,e));
  float sd=max(dot(d,sun),0.);c*=.40+.60*pow(max(dot(normalize(d.xz+1e-5),normalize(sun.xz)),0.),3.);
  c+=vec3(1.5,.55,.16)*pow(sd,900.)*.8+vec3(.9,.34,.12)*pow(sd,60.)*.35;
  c+=vec3(9.,4.6,1.7)*smoothstep(cos(.0062),cos(.0056),sd);
  float cl=fbm(vec2(az*9.,e*90.+az*3.));cl=smoothstep(.50,.80,cl)*smoothstep(.008,.05,e)*(1.-smoothstep(.12,.4,e));c=mix(c,vec3(1.35,.42,.28)*(.35+.65*pow(sd,8.)),cl*.55);
  float m=.010+.016*fbm(vec2(az*14.+3.,1.))+.004*no(vec2(az*160.,4.));float m2=.004+.011*fbm(vec2(az*22.+9.,5.));
  c=mix(c,vec3(.30,.13,.15)*(.35+.9*pow(sd,20.)),smoothstep(.0007,-.0007,d.y-m)*.80);c=mix(c,vec3(.085,.045,.075),smoothstep(.0006,-.0006,d.y-m2)*.9);
  return c*dusk;}
float cube(vec3 p,float r){vec3 q=abs(p)-(.5-r);return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
vec3 pip(vec3 p){ // -> distance to nearest pip centre in face plane, height over face
  vec3 a=abs(p);vec2 u;float h;int n;
  if(a.x>a.y&&a.x>a.z){u=p.zy;h=a.x;n=p.x>0.?2:5;}else if(a.y>a.z){u=p.xz;h=a.y;n=p.y>0.?6:1;}else{u=p.xy;h=a.z;n=p.z>0.?3:4;}
  float d=9.;const float g=.245;
  if(n==1||n==3||n==5)d=length(u);
  if(n>=2)d=min(d,min(length(u-vec2(g,g)),length(u+vec2(g,g))));
  if(n>=4)d=min(d,length(abs(u)-g));
  if(n==6)d=min(d,min(length(u-vec2(g,0)),length(u+vec2(g,0))));
  return vec3(d,h-.5,n);}
float die(vec3 p){float c=cube(p,.085);vec3 q=pip(p);float s=length(vec2(q.x,q.y-.055))-.105;return max(c,-s);}
bool hit(int kind,vec3 o,vec3 d,out float t,out vec3 p,out vec3 n){ // unit object, d unit
  t=0.;if(kind==2){float b=dot(o,d),c=dot(o,o)-.25,h=b*b-c;if(h<0.)return false;t=-b-sqrt(h);if(t<0.)return false;p=o+t*d;n=normalize(p);return true;}
  vec3 m=1./(d+vec3(1e-7)),k=abs(m)*.5,a=-m*o-k,b=-m*o+k;float tn=max(max(a.x,a.y),a.z),tf=min(min(b.x,b.y),b.z);if(tn>tf||tf<0.)return false;
  t=max(tn,0.);for(int i=0;i<44;i++){float s=die(o+d*t);if(s<.0006)break;t+=s;if(t>tf)return false;}
  p=o+d*t;vec2 e=vec2(.0015,0);n=normalize(vec3(die(p+e.xyy)-die(p-e.xyy),die(p+e.yxy)-die(p-e.yxy),die(p+e.yyx)-die(p-e.yyx)));return true;}
vec3 mat(int kind,vec3 p,vec3 n,vec3 d,out float gl){ // colour
  gl=1.;if(kind==1){vec3 q=pip(p);bool w=q.x<.090&&q.y<-.004;return w?vec3(.86,.84,.78):vec3(.56,.016,.022);}
  // ball: pole on the near side, stripes from pole to pole, a line half way
  float la=acos(clamp(p.z*2.,-1.,1.)),lo=atan(p.y,p.x);float s=step(.5,fract(lo/PI*3.));vec3 c=mix(vec3(.90,.86,.78),p.z>0.?vec3(.62,.035,.03):vec3(.02,.12,.42),s);
  if(la<.20||la>PI-.20)c=vec3(.95,.55,.06);if(abs(la-PI/2.)<.035)c=vec3(.02,.02,.025);return c;}
vec3 lit(int kind,vec3 p,vec3 nw,vec3 d,float hgt){
  float gl;vec3 c=mat(kind,p,nw,d,gl);float up=nw.y*.5+.5;vec3 r=reflect(d,nw);float F=.04+.96*pow(1.-max(-dot(d,nw),0.),5.);
  vec3 L,S;
  if(env==0){vec3 am=mix(vec3(.34,.20,.17),vec3(.20,.22,.40),up)*1.25;float s=max(dot(nw,sun),0.);vec3 K=normalize(vec3(-.45,.55,.72));
    L=am+vec3(2.6,1.25,.55)*s+vec3(1.05,.95,.98)*max(dot(nw,K),0.)*1.15;r.y=abs(r.y)+.002;S=min(sky(normalize(r))/max(dusk,.05),vec3(2.5))*F*1.2+vec3(1.,.93,.9)*pow(max(dot(reflect(d,nw),K),0.),180.)*1.4;L*=dusk;S*=dusk;}
  else{vec3 K=normalize(vec3(-.5,.75,-.45));L=vec3(.26,.30,.40)+vec3(1.15,1.08,1.0)*max(dot(nw,K),0.);S=vec3(1.)*pow(max(dot(r,K),0.),60.)*.5+vec3(.10,.12,.17)*F*4.;}
  return c*L+S;}
// nearest object along a ray that already has path length s0 from the camera
bool objs(vec3 o,vec3 d,float s0,out float s,out vec3 col){
  bool ok=false;s=1e9;float t;vec3 p,n;
  if(ka>0){float S=2.*oa.w,v=pa.x,g=pa.y,k=pa.z;vec3 q=vec3(g*(o.x-oa.x-v*(pa.w-k*s0)),o.yz-oa.yz)/S;vec3 e=vec3(g*(d.x+v*k),d.yz)/S;float l=length(e);
    if(hit(ka,q,e/l,t,p,n)){s=t/l;float a=asin(clamp(k*v,-.99999,.99999));vec3 m=n;if(k<.999)m=normalize(vec3(n.x*mix(g,1.,k),n.yz));vec3 nw=vec3(m.x*cos(a)+m.z*sin(a),m.y,-m.x*sin(a)+m.z*cos(a));col=lit(ka,p,nw,d,0.);ok=true;}}
  if(kb>0){float S=2.*ob.w,c=cos(yb),z=sin(yb);vec3 q=(o-ob.xyz)/S;q=vec3(c*q.x-z*q.z,q.y,z*q.x+c*q.z);vec3 e=vec3(c*d.x-z*d.z,d.y,z*d.x+c*d.z);
    if(hit(kb,q,e,t,p,n)&&t*S<s){s=t*S;vec3 nw=vec3(c*n.x+z*n.z,n.y,-z*n.x+c*n.z);col=lit(kb,p,nw,d,0.);ok=true;}}
  return ok;}
float edge(vec2 p){vec2 i=floor(p),f=fract(p);float a=9.,b=9.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y),o=vec2(h2(i+g),h2(i+g+31.7));float r=length(g+o-f);if(r<a){b=a;a=r;}else if(r<b)b=r;}return b-a;}
float sh(vec2 p,vec2 c,vec2 h,float s){vec2 a=(p-c+h)/s,b=(p-c-h)/s;vec2 u=1./(1.+exp(-2.2*a))-1./(1.+exp(-2.2*b));return u.x*u.y;}
vec3 trace(vec3 o,vec3 d){
  float s;vec3 c;bool ob_=objs(o,d,0.,s,c);float g=d.y<-1e-5?-o.y/d.y:1e9;
  if(ob_&&s<g)return c;
  if(g>1e8)return env==0?sky(d):vec3(0);
  vec3 p=o+d*g;
  if(env==1){float n=fbm(p.xz*3.),f=fbm(p.xz*vec2(38.,34.));vec3 b=vec3(.011,.0145,.022)*(.7+.5*n+.35*f);float r=length((p.xz-vec2(-.3,.6))*vec2(.8,1.));b*=.55+1.25*exp(-r*r*.16);
    if(ka>0){float w=oa.w;b*=1.-.80*sh(p.xz,vec2(oa.x+pa.x*pa.w+.20,oa.z+.17),vec2(w/pa.y,w),.13);}
    if(kb>0){float a=abs(cos(yb))+abs(sin(yb));b*=1.-.8*sh(p.xz,ob.xz+vec2(.2,.17),vec2(ob.w*a*.9),.2);}return b;}
  float far=clamp(g/220.,0.,1.);float e=edge(p.xz*vec2(.8,.8)+.15*fbm(p.xz*1.5));float rd=(1.-smoothstep(.015,.10,e))*(1.-far)*(1.-far);
  vec3 n=normalize(vec3((no(p.xz*5.+tm*.10)-.5)*.010+(no(p.xz*1.3)-.5)*.006,1.,(no(p.zx*5.+3.-tm*.08)-.5)*.010+(no(p.zx*1.3+9.)-.5)*.006));
  n=normalize(mix(n,vec3(0,1,0),.6*far));vec3 r=reflect(d,n);r.y=max(r.y,1e-4);float s2;vec3 rc;if(!objs(p+vec3(0,1e-3,0),r,g,s2,rc))rc=sky(r);
  float F=.35+.65*pow(1.-max(-d.y,0.),4.);vec3 base=vec3(.17,.13,.17)*dusk*(.75+.5*fbm(p.xz*6.));vec3 q=mix(base,rc*.86,F*(1.-.65*rd));q+=rd*vec3(.26,.15,.15)*dusk*.7;
  return mix(q,sky(normalize(vec3(d.x,.0015,d.z))),smoothstep(.75,1.,clamp(g/2500.,0.,1.)));}
void main(){vec2 px=gl_FragCoord.xy-rect.xy-rect.zw*.5;vec3 c=vec3(0);
  for(int i=0;i<aa;i++){vec2 j=aa==1?vec2(0):vec2(float(i)+.5,fract(float(i)*.618+.31)*float(aa))/float(aa)-.5;vec3 d=normalize(cR*vec3((px+j)/cf,1.));c+=min(trace(cp,d),vec3(12.));}
  o=vec4(c/float(aa)*alp,alp);}''')
def cam(pos,tgt,fov,h=H,up=(0,1,0)):
    pos=np.array(pos,float);f=np.array(tgt,float)-pos;f/=np.linalg.norm(f);r=np.cross(f,up);r/=np.linalg.norm(r)
    return dict(pos=pos,R=np.array([r,np.cross(r,f),f]),f=h/2/np.tan(np.radians(fov/2)),h=h)
def proj(c,P,rect=(0,0,W,H)):
    """world -> screen px (y down)"""
    x,y,w,h=rect;q=(np.asarray(P,float)-c['pos'])@c['R'].T;return np.stack([x+w/2+q[...,0]/q[...,2]*c['f'],y+h/2-q[...,1]/q[...,2]*c['f']],-1)
SUN=np.array([.035,.030,-1.]);SUN/=np.linalg.norm(SUN)
AA=int(os.environ.get('AA','4'))
def shoot(c,rect=(0,0,W,H),mov=None,rest=None,env=0,alpha=1.,dusk=1.,t=0.,sun=SUN,aa=None):
    """mov=(kind,x_at_tau0,y,z,half,beta,g,k,tau)  tau = moment the light now arriving left the object's centre distance; rest=(kind,x,y,z,half,yaw)"""
    x,y,w,h=rect;fb.use();ctx.scissor=(int(x),int(H-y-h),int(w),int(h))
    if alpha>=1: ctx.disable(moderngl.BLEND)
    else: add()
    k=dict(cp=c['pos'],cR=c['R'].T.T,cf=c['f'],rect=(x,H-y-h,w,h),tm=t,aa=aa or AA,env=env,alp=alpha,dusk=dusk,sun=sun,ka=0,kb=0,oa=(0,0,0,.5),pa=(0,1,0,0),ob=(0,0,0,.5),yb=0.)
    if mov:
        K,X,Y,Z,hf,b,g,kk,tau=mov;D=np.linalg.norm(c['pos']-np.array([X+b*tau,Y,Z]));k.update(ka=K,oa=(X,Y,Z,hf),pa=(b,g,kk,tau+kk*D))
    if rest: K,X,Y,Z,hf,ya=rest;k.update(kb=K,ob=(X,Y,Z,hf),yb=ya)
    # Pass() flattens matrices with .T.ravel(): give R transposed so that cR*v = R^T v
    k['cR']=c['R'].T
    SALT(fb,**k);ctx.scissor=None
def gam(b): return 1/np.sqrt(1-b*b)
