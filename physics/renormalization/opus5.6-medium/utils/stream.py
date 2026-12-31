from core import *
from scipy.ndimage import gaussian_filter,zoom
from sims import *
WAT=Pass('''uniform sampler2D hm,bed,noi;uniform vec3 cp;uniform mat3 R;uniform float F,t,amp,dep,cau;
const vec3 sun=normalize(vec3(-.42,.38,.95));
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*texture(noi,p).r;p=p*2.03+.37;a*=.5;}return s;}
float env_in(vec2 p){return smoothstep(-3.4,-1.4,p.x)*smoothstep(10.4,8.4,p.x);}
float H(vec2 p){return amp*texture(hm,vec2((p.x+3.5)/14.,(p.y+3.5)/7.)).r*env_in(p);}
vec2 rip(vec2 p,float px){ // ambient ripples carried by the stream
 vec2 g=vec2(0);for(int i=0;i<7;i++){float a=1.9+float(i)*.62+sin(float(i)*7.)*.5;vec2 d=vec2(cos(a),sin(a)*.8);float k=5.+float(i)*2.7;float w=sqrt(k)*1.5;vec2 q=p-vec2(.55*t,0);float ph=dot(q,d)*k-w*t*.6+5.*texture(noi,q*.045+float(i)*.13).r*6.28;g+=d*cos(ph)*.036*texture(noi,q*.03+float(i)*.31).r/(1.+pow(k*px,2.)*3.);}return g;}
float rdiv(vec2 p){float g=0.;for(int i=0;i<7;i++){float a=1.9+float(i)*.62+sin(float(i)*7.)*.5;vec2 d=vec2(cos(a),sin(a)*.8);float k=5.+float(i)*2.7;float w=sqrt(k)*1.5;vec2 q=p-vec2(.55*t,0);float ph=dot(q,d)*k-w*t*.6+5.*texture(noi,q*.045+float(i)*.13).r*6.28;float ex=k*d.x*.05,ey=k*d.y*.05;g-=sin(ph)*k*(d.x*d.x*sin(ex)/ex+d.y*d.y*sin(ey)/ey)*.036*texture(noi,q*.03+float(i)*.31).r/(1.+pow(k*.01,2.)*3.);}return g;}
vec2 grad(vec2 p,float e){return vec2(H(p+vec2(e,0))-H(p-vec2(e,0)),H(p+vec2(0,e))-H(p-vec2(0,e)))/(2.*e);}
float lap(vec2 p){float e=.07;return (H(p+vec2(e,0))+H(p-vec2(e,0))+H(p+vec2(0,e))+H(p-vec2(0,e))-4.*H(p))/(e*e);}
vec3 sky(vec3 d){float u=max(d.z,0.);vec3 c=mix(vec3(.86,.93,1.),vec3(.23,.45,.82),pow(u,.55));float cl=smoothstep(.42,.75,fb(d.xy/(u+.25)*.11+.2));c=mix(c,vec3(1.25,1.2,1.12),cl*.75);
 float tr=smoothstep(.0,.05,(.30+.42*fb(vec2(atan(d.x,d.y)*.35,.1)))-u-.02);float lf=fb(d.xz*1.7);c=mix(c,vec3(.035,.075,.03)*(.5+2.2*lf),tr);c+=vec3(1.,.9,.7)*28.*pow(max(dot(d,sun),0.),1800.);return c;}
bool cyl(vec3 o,vec3 d,out float s){float a=dot(d.xy,d.xy),b=dot(o.xy,d.xy),c=dot(o.xy,o.xy)-.25,q=b*b-a*c;s=1e9;if(q<0.)return false;s=(-b-sqrt(q))/a;return s>1e-3;}
vec3 wood(vec3 p,vec3 v,bool dry){vec3 n=vec3(p.xy*2.,0);float th=atan(p.y,p.x);float g=fb(vec2(th*.55,p.z*.055)),g2=texture(noi,vec2(th*1.9,p.z*.035+.3)).r,cr=smoothstep(.60,.70,texture(noi,vec2(th*1.1+.2,p.z*.02)).r);
 vec3 c=mix(vec3(.17,.105,.06),vec3(.46,.33,.21),g*1.1);c*=.65+.6*g2;c*=1.-.65*cr;float wet=smoothstep(.34,.12,p.z+.12*g2);c*=mix(1.,.42,wet);c=mix(c,c*vec3(.7,1.,.55),smoothstep(.2,-.2,p.z)*.7);
 n=normalize(n+vec3(-n.y,n.x,0)*(g2-.5)*.9);float l=max(dot(n,sun),0.);vec3 r=c*(l*2.3+.42+.2*n.z)+c*vec3(.3,.4,.5)*max(-n.y,0.)*.35;if(dry)r+=wet*pow(max(dot(reflect(v,n),sun),0.),24.)*.5;return r;}
vec3 top(vec3 p){float r=length(p.xy);float g=sin(r*95.+6.*texture(noi,p.xy*.2).r)*.5+.5;vec3 c=mix(vec3(.30,.19,.11),vec3(.56,.41,.26),.35+.4*g);c*=1.-.6*smoothstep(.44,.5,r);c*=1.-.6*smoothstep(.62,.7,texture(noi,vec2(atan(p.y,p.x)*.7,r*.1)).r)*r*2.;return c*(max(sun.z,0.)*2.1+.4);}
const float TOP=1.5;
bool post(vec3 o,vec3 d,out float s,out vec3 c){float a;c=vec3(0);bool h=false;s=1e9;if(cyl(o,d,a)){vec3 p=o+d*a;if(p.z<TOP&&p.z>-.02){s=a;c=wood(p,d,true);h=true;}}
 if(d.z<0.&&o.z>TOP){float b=(TOP-o.z)/d.z;vec3 p=o+d*b;if(b<s&&length(p.xy)<.5){s=b;c=top(p);h=true;}}return h;}
void main(){vec2 q=(gl_FragCoord.xy-vec2(960,540))/F;vec3 d=normalize(R*vec3(q,1));float s;vec3 c;
 if(!post(cp,d,s,c)){float w=-cp.z/d.z;vec3 p=cp+d*w;float px=w/F/max(-d.z,.15);
  vec2 g=grad(p.xy,.035)+rip(p.xy,px*2.);float r0=length(p.xy);g+=normalize(p.xy)*(-.10*exp(-(r0-.5)*14.)); // meniscus
  vec3 n=normalize(vec3(-g,1));float cs=max(dot(-d,n),0.);float fr=.02+.98*pow(1.-cs,5.);vec3 r=reflect(d,n);r.z=abs(r.z);
  float s2;vec3 rc;if(!post(vec3(p.xy,.001),r,s2,rc))rc=sky(r);
  vec3 rf=refract(d,n,1./1.333);float L=dep/-rf.z;vec3 b=vec3(p.xy,0)+rf*L;float s3;vec3 bc;
  if(cyl(vec3(p.xy,0),rf,s3)&&s3<L){vec3 h=vec3(p.xy,0)+rf*s3;bc=wood(h,rf,false)*.5;L=s3;}
  else{vec2 u=vec2((b.x-3.)/16.+.5,b.y/9.+.5);bc=pow(texture(bed,u).rgb,vec3(2.2))*1.35;
   vec3 sr=refract(-sun,vec3(0,0,1),1./1.333);vec2 sp=b.xy-sr.xy/-sr.z*dep; // where the light entered
   vec2 e=vec2(.05,0);float div=rdiv(sp);
   float ca=1./max(1.-cau*dep*.25*(-lap(sp)-div*.8)*1.,.28);bc*=mix(1.,clamp(ca,.35,3.2),.85);
   float sh=0.;{vec2 o=sp;vec2 dd=-normalize(sun.xy);vec2 v=o;float al=dot(v,dd),pe=length(v-al*dd);float ln=TOP*length(sun.xy)/sun.z;sh=smoothstep(.53,.44,pe)*step(-.1,al)*smoothstep(ln+.5,ln+.35,al);float u2=length(b.xy);sh=max(sh,.6*smoothstep(.75,.5,u2));}bc*=1.-.62*sh;}
  vec3 ab=exp(-L*vec3(.42,.17,.24));vec3 wc=bc*ab+vec3(.012,.055,.05)*(1.-ab.r);
  c=mix(wc,rc,clamp(fr*1.25,0.,1.));float sg=pow(max(dot(r,sun),0.),900.);c+=vec3(1.,.93,.8)*sg*3.;
  s=w;}
 c*=1.;float fg=smoothstep(12.,30.,s);c=mix(c,vec3(.55,.68,.75),fg*.7);c=pow(c,vec3(1.42))*.56;o=vec4(c,1);}''')
_n=np.random.default_rng(5)
def _noise(n=1024):
    a=np.zeros((n,n));k=np.fft.fftfreq(n)*n;K=np.hypot(*np.meshgrid(k,k));f=np.fft.fft2(_n.standard_normal((n,n)));a=np.real(np.fft.ifft2(f*np.exp(-(K/40)**2)*(K>3)));a=(a-a.mean())/a.std();return np.clip(.5+a*.2,0,1).astype('f4')
import os
_nt=tex(1024,1024,1,'f4',_noise().tobytes(),True);_nt.build_mipmaps();_nt.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR)
def _bed():
    im=Image.open('cache/bed.png').convert('RGB').transpose(Image.FLIP_TOP_BOTTOM);t=ctx.texture(im.size,3,im.tobytes());t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);t.anisotropy=8;ctx.gc_mode=None;return t
_b=[None];_hm=tex(1680,840,1,'f4')
def cam(t,pos,tgt,fov=36): return Cam(pos,tgt,fov,(0,0,1))
def water(field,tm,c,t,amp=.42,dep=.95,cau=1.):
    """field: Field with density; tm time in D/U"""
    if _b[0] is None:_b[0]=_bed()
    h=field.rho(tm);h=gaussian_filter(h,1.1);h=zoom(h,(840/h.shape[0],1680/h.shape[1]),order=3,mode='nearest',grid_mode=True);h=gaussian_filter(h,4);_hm.write(h.astype('f4').tobytes())
    fb.use();ctx.disable(moderngl.BLEND);R=np.array([c.R[0],c.R[1],c.R[2]]).T
    WAT.p['R'].write(R.T.astype('f4').tobytes())
    WAT(fb,hm=_hm,bed=_b[0],noi=_nt,cp=c.pos,F=c.f,t=float(t),amp=float(amp),dep=float(dep),cau=float(cau));add()
