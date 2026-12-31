from eng import *
D=np.load('cache/laser.npz');A=D['A'];nA=len(A)
T3=ctx.texture3d((1536,64,nA),1,D['T'].astype('f2').tobytes(),dtype='f2');T3.filter=(moderngl.LINEAR,)*2;T3.repeat_x=T3.repeat_y=T3.repeat_z=False
TW=tex(1536,nA,1,'f4',D['W'].astype('f4').tobytes())
def ai(a): return float((np.log(A[0]/a)/np.log(A[0]/A[-1])*(nA-1)+.5)/nA)
def spot(a): return float(np.interp(-np.log(a),-np.log(A),D['fw']))
P=Pass('''uniform vec3 cp;uniform mat3 R;uniform vec2 j;uniform float foc,a,s,t,on,wt,gain;uniform sampler3D T;uniform sampler2D W;
const float ZW=8.;const vec3 G=vec3(.04,1.,.20);
float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);float r=0.;for(int k=0;k<8;k++){vec3 o_=vec3(k&1,(k>>1)&1,k>>2);vec3 w=mix(1.-f,f,o_);r+=w.x*w.y*w.z*h3(i+o_);}return r;}
float wall(float x){return texture(W,vec2(x/12.+.5,s)).r;}
// steel blade: box between lo,hi ; returns t and normal
float box(vec3 ro,vec3 rd,vec3 lo,vec3 hi,out vec3 n){vec3 i=1./rd,a_=(lo-ro)*i,b=(hi-ro)*i,m=min(a_,b),M=max(a_,b);float t0=max(m.x,max(m.y,m.z)),t1=min(M.x,min(M.y,M.z));n=-sign(rd)*step(m.yzx,m)*step(m.zxy,m);return(t0<t1&&t0>0.)?t0:1e9;}
vec3 lamp(vec3 p,vec3 n,vec3 rd,float ro_,vec3 alb,vec3 f0){ // two soft lab lights
 vec3 c=vec3(0);vec3 L[2]=vec3[2](vec3(-7,8,-6),vec3(6,9,3));vec3 K[2]=vec3[2](vec3(.55,.75,1.)*9.,vec3(1.,.72,.5)*5.);
 for(int i=0;i<2;i++){vec3 l=L[i]-p;float d2=dot(l,l);l/=sqrt(d2);float nl=max(dot(n,l),0.);vec3 h=normalize(l-rd);float nh=max(dot(n,h),0.),a2=ro_*ro_;float d=nh*nh*(a2-1.)+1.;c+=K[i]/d2*nl*(alb+f0*a2/(d*d)*.35);}
 return c;}
vec3 fromwall(vec3 p,vec3 n){vec3 c=vec3(0);for(int i=0;i<9;i++){float x=(float(i)-4.)*1.1;vec3 l=vec3(x,0,ZW-.05)-p;float d2=dot(l,l)+.3;float w=(wall(x)+wall(x+.36)+wall(x-.36))/3.;c+=G*w*max(dot(n,l),0.)/(d2*sqrt(d2));}return c*gain*.55;}
vec3 wallc(vec3 p,float soft){float y=p.y;float v=exp(-2.*y*y/(.045+soft));vec3 c=G*wall(p.x)*v*gain*4.5;
 float gl=0.;for(int i=0;i<7;i++){float x=(float(i)-3.)*1.3;gl+=wall(x)/(1.+3.*dot(p.xy-vec2(x,0),p.xy-vec2(x,0)));}c+=G*gl*.045*gain;
 float tx=.92+.08*ns(p*vec3(9,9,1));c+=vec3(.021,.026,.036)*tx*exp(-.03*dot(p.xy-vec2(-1,1.5),p.xy-vec2(-1,1.5)))*1.3;return c;}
void main(){vec2 q=(gl_FragCoord.xy-vec2(960,540)+j)/foc;vec3 rd=normalize(vec3(q,1.)*R),ro=cp;float th=1e9;int id=0;vec3 n=vec3(0),nn;float t1;
 float g=a*.5;
 t1=box(ro,rd,vec3(-2.1,-.62,-.05),vec3(-g,.62,.05),nn);if(t1<th){th=t1;n=nn;id=1;}
 t1=box(ro,rd,vec3(g,-.62,-.05),vec3(2.1,.62,.05),nn);if(t1<th){th=t1;n=nn;id=1;}
 for(int k=0;k<2;k++){float sx=k==0?-1.:1.;float c0=sx*(g+1.5);
  t1=box(ro,rd,vec3(c0-.4,-.7,.05),vec3(c0+.4,.5,.45),nn);if(t1<th){th=t1;n=nn;id=2;}
  t1=box(ro,rd,vec3(c0-.16,-1.6,.12),vec3(c0+.16,-.7,.42),nn);if(t1<th){th=t1;n=nn;id=2;}}
 t1=box(ro,rd,vec3(-.42,-.42,-9.),vec3(.42,.42,-4.6),nn);if(t1<th){th=t1;n=nn;id=2;}
 t1=(-1.6-ro.y)/rd.y;if(t1>0.&&t1<th){th=t1;n=vec3(0,1,0);id=3;}
 t1=(ZW-ro.z)/rd.z;if(t1>0.&&t1<th){th=t1;n=vec3(0,0,-1);id=4;}
 vec3 p=ro+rd*th,c=vec3(0);
 if(id==1){float br=.5+.5*ns(vec3(p.x*3.,p.y*160.,p.z*9.));c=lamp(p,n,rd,.32+.1*br,vec3(.05),vec3(.62,.64,.68)*(.7+.5*br));vec3 re=reflect(rd,n);c+=vec3(.05,.065,.09)*(.5+.5*br)*(.25+smoothstep(-.3,.9,re.y)+.6*pow(max(ns(re*2.+p*.3),0.),3.));float ed=min(.62-abs(p.y),abs(p.x)-g);c+=vec3(.22,.27,.34)*smoothstep(.035,.0,ed)*step(.5,abs(n.z));
   if(n.z<-.5){float r2=dot(p.xy,p.xy);c+=G*(exp(-2.*r2/.04)*5.+.10*exp(-r2*2.2))*on*(.8+.4*br);}else if(abs(n.x)>.5&&abs(p.x)<g+.01)c+=G*on*exp(-2.*p.y*p.y/.04)*1.2;c+=fromwall(p,n)*.6;}
 else if(id==2){c=lamp(p,n,rd,.45,vec3(.035),vec3(.10));c+=fromwall(p,n)*.35+vec3(.004,.005,.008);}
 else if(id==3){vec2 ho=abs(fract(p.xz/.5)-.5)*.5;float hole=smoothstep(.045,.06,length(ho));hole=mix(hole,1.,smoothstep(8.,22.,th));
  c=lamp(p,n,rd,.38,vec3(.03,.034,.042),vec3(.16))*mix(.25,1.,hole);
  vec3 rr=reflect(rd,n);float tw=(ZW-p.z)/rr.z;float fr=.045+.6*pow(1.-max(dot(-rd,n),0.),4.);if(rr.z>0.)c+=wallc(p+rr*tw,.22+.05*tw)*fr*mix(.3,1.,hole);
  c+=fromwall(p,n)*vec3(.35)*mix(.3,1.,hole);
  float sh=smoothstep(.0,.6,length(max(abs(p.xz-vec2(0,.1))-vec2(2.4,.2),0.)));c*=.45+.55*sh;}
 else if(id==4){c=wallc(p,0.);}
 if(th>40.)c=vec3(0);
 // light scattered by thin haze: beam sheet |y|<.2
 float ty=-ro.y/rd.y,hw=.24/max(abs(rd.y),.02);vec3 b=vec3(0);const int K=9;
 for(int i=0;i<K;i++){float tt=ty+hw*((float(i)+.5)/float(K)*2.-1.);if(tt<0.||tt>th)continue;vec3 e=ro+rd*tt;float v=exp(-2.*e.y*e.y/.04),I;
  if(e.z<0.)I=e.z>-4.6?exp(-2.*e.x*e.x/.04)*1.0:0.;else I=1.35*(1.-exp(-1.1*texture(T,vec3(e.x/12.+.5,e.z/ZW,s)).r))*gain;
  float hz=.55+.9*ns(e*vec3(1.6,1.6,1.1)+vec3(0,t*.12,-t*.2));b+=G*I*v*hz;}
 c+=b*2.*hw/float(K)*1.05*on;
 c=mix(c,c*vec3(.0),1.-1.);o=vec4(c*wt,0.);}''')
def draw(cam,a,t,w=1.,on=1.,gain=None):
    """a in mm"""
    add();g=(1.05-.35*np.clip(np.log(1/ max(a,.03))/np.log(33),0,1)) if gain is None else gain
    for jx,jy in ((-.25,-.25),(.25,.25)): P(fb,j=(jx,jy),cp=cam.pos,R=cam.R,foc=cam.f,a=a/10,s=ai(a*1e-3),t=float(t),on=float(on),wt=float(w)*.5,gain=float(g*on),T=T3,W=TW)
