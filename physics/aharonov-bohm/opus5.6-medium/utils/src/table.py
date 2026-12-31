from eng import *
from lab import COMMON
from scipy.special import ellipk,ellipe
import contourpy
a0=.45
_u=np.arange(0,70,.025);_r=np.linspace(1e-3,14,740)
def _pre():
    U,Rr=np.meshgrid(_u+.0125,_r,indexing='ij');k2=4*a0*Rr/((a0+Rr)**2+U**2);k=np.sqrt(k2)
    A=np.sqrt(a0/Rr)/(np.pi*k)*((1-k2/2)*ellipk(k2)-ellipe(k2));F=np.cumsum(Rr*A,0)*.025;return np.vstack([np.zeros((1,len(_r))),F])
F_=_pre()
from scipy.interpolate import RegularGridInterpolator as RGI
_F=RGI((np.r_[_u,_u[-1]+.025],_r),F_,bounds_error=False,fill_value=None)
def Fu(u,r): return np.sign(u)*_F(np.stack([np.minimum(np.abs(u),69.9),np.broadcast_to(np.clip(r,1e-3,14),np.shape(u))],-1))
def flux(x,r,L): return Fu(x+L/2,r)-Fu(x-L/2,r)
def B(x,z,L):
    r=abs(z);e=.02;Br=-(flux(np.array(x+e),np.array(r),L)-flux(np.array(x-e),np.array(r),L))/(2*e)/r;Bx=(flux(np.array(x),np.array(r+e),L)-flux(np.array(x),np.array(r-e),L))/(2*e)/r
    return np.array([np.ravel(Bx)[0],np.ravel(Br)[0]*np.sign(z)])
XC=np.linspace(-15,15,360);RC=np.r_[np.linspace(.01,.6,26),np.linspace(.64,13.,190)]
_X,_R=np.meshgrid(XC,RC)
LV=a0*a0/2*np.array([.02,.06,.12,.2,.3,.42,.56,.72,.88])
def lines(L):
    f=flux(_X,_R,L);g=contourpy.contour_generator(XC,RC,f);return [l for v in LV for l in g.lines(v)]
CP=np.array([(x,z) for z in(1.95,-1.95) for x in(-4.3,-1.45,1.45,4.3)]);BE=np.array([0,.0022])
class Needles:
    def __init__(s,Lf,t0,t1):
        dt=1/120;s.t0=t0;s.dt=dt;n=int((t1-t0)/dt);th=None;om=np.zeros(8);o=[]
        for i in range(n):
            if i%6==0:
                L=Lf(t0+i*dt);Bv=np.array([B(x,z,L) for x,z in CP])+BE;m=np.hypot(*Bv.T);an=np.arctan2(Bv[:,0],Bv[:,1])
                if th is None: th=an.copy()
            # restoring rate saturated so the needles stay readable; equilibrium direction is exact
            om+=dt*(-26*np.clip(m/.006,.35,1)*np.sin(th-an)-3.2*om);th=th+om*dt;o.append(th.copy())
        s.a=np.array(o)
    def __call__(s,t): return s.a[int(np.clip((t-s.t0)/s.dt,0,len(s.a)-1))]
P=Pass(COMMON+'''uniform vec3 cp;uniform mat3 R;uniform vec2 j;uniform float foc,wt,L,sweep,on,win,t,amb;uniform float nd[8];uniform vec2 cps[8];
const float A=.45;
const vec3 L0=vec3(-6.,9.,5.),L1=vec3(8.,7.,-2.);
vec3 lamp(vec3 p,vec3 n,vec3 v,float r,vec3 alb,vec3 f0){vec3 c=vec3(0);for(int i=0;i<2;i++){vec3 l=(i==0?L0:L1)-p,K=(i==0?vec3(.80,.88,1.)*150.:vec3(1.,.72,.46)*95.);float d2=dot(l,l);l/=sqrt(d2);float nl=max(dot(n,l),0.);if(nl<=0.)continue;vec3 h=normalize(l+v);float nh=max(dot(n,h),0.),vh=max(dot(v,h),0.);
 c+=K/d2*nl*(alb/3.14+(f0+(1.-f0)*pow(clamp(1.-vh,0.,1.),5.))*D_(nh,r*r*r*r)*.25/(.25+.75*max(dot(n,v),.05)));}return c*amb;}
vec3 envm(vec3 d){float a=smoothstep(.55,.97,dot(d,normalize(vec3(-.5,.75,.45)))),b=smoothstep(.75,.97,dot(d,normalize(vec3(.75,.6,-.2))));return (vec3(.015,.02,.03)*(1.+d.y)+a*vec3(.5,.58,.75)+b*vec3(.7,.45,.26))*amb;}
void main(){vec2 q=(gl_FragCoord.xy-vec2(960,540)+j)/foc;vec3 rd=normalize(vec3(q,1.)*R),ro=cp,v=-rd;float th=-ro.y/rd.y;if(th<0.)th=1e9;vec3 p=ro+rd*th,n=vec3(0,1,0),c;int id=0;int ci=-1;
 float hl=L*.5;
 // magnet: cylinder along x
 float a=dot(rd.yz,rd.yz),b=dot(ro.yz,rd.yz),cc=dot(ro.yz,ro.yz)-A*A,d=b*b-a*cc;bool inside=false;float t0=0.,t1=0.;
 if(d>0.){t0=(-b-sqrt(d))/a;vec3 e=ro+rd*t0;float az=atan(e.z,e.y);bool w=win>0.&&abs(az)<.85&&abs(e.x)<1.9*win;if(t0>0.&&t0<th&&abs(e.x)<hl){if(!w){th=t0;p=e;n=vec3(0,e.yz/A);id=1;}else{inside=true;float ri=A*.86,di=b*b-a*(dot(ro.yz,ro.yz)-ri*ri);if(di>0.){t1=(-b+sqrt(di))/a;th=t1;p=ro+rd*t1;n=-vec3(0,p.yz/ri);id=2;}else{th=t0;p=e;n=vec3(0,e.yz/A);id=1;}}}}
 for(int k=0;k<2;k++){float s=k==0?-1.:1.;float tc=(s*hl-ro.x)/rd.x;vec3 e=ro+rd*tc;if(tc>0.&&tc<th&&dot(e.yz,e.yz)<A*A&&e.y>0.&&dot(vec3(s,0,0),rd)<0.){th=tc;p=e;n=vec3(s,0,0);id=3;}}
 // compasses
 const float RR=.62,HH=.17;
 for(int i=0;i<8;i++){vec2 o_=ro.xz-cps[i];float tt=(HH-ro.y)/rd.y;vec2 e=o_+rd.xz*tt;if(tt>0.&&tt<th&&dot(e,e)<RR*RR){th=tt;p=ro+rd*tt;n=vec3(0,1,0);id=4;ci=i;}
  float a2=dot(rd.xz,rd.xz),b2=dot(o_,rd.xz),c2=dot(o_,o_)-RR*RR,d2=b2*b2-a2*c2;if(d2>0.){float ts=(-b2-sqrt(d2))/a2;vec3 g=ro+rd*ts;if(ts>0.&&ts<th&&g.y<HH&&g.y>0.){th=ts;p=g;n=vec3((g.xz-cps[i])/RR,0).xzy;id=5;ci=i;}}}
 if(id==0){float g=ns(vec3(p.x*.7,p.z*9.,1.))*.6+ns(vec3(p.x*2.5,p.z*38.,4.))*.4;float g2=ns(vec3(p.x*.5,p.z*2.,7.));vec3 alb=mix(vec3(.030,.018,.012),vec3(.085,.047,.028),g*.7+g2*.3);
  float ao=1.;float dx=max(abs(p.x)-hl,0.),dz=max(abs(p.z)-A,0.);ao*=1.-.75*exp(-(dx*dx+dz*dz)*9.);vec2 sd=normalize(vec2(-.25,-.35));vec2 pp=p.xz-vec2(.16,-.14);
  ao*=1.-.45*exp(-pow(max(abs(p.z+.45)-.35,0.),2.)*9.)*smoothstep(hl+.3,hl-.2,abs(p.x-.2));
  for(int i=0;i<8;i++){float r=length(p.xz-cps[i]-vec2(.10,-.10));ao*=1.-.7*smoothstep(RR+.22,RR-.08,r);}
  vec3 m=normalize(vec3((g-.5)*.02,1,(g-.5)*.10));c=lamp(p,m,v,.38,alb,vec3(.04))*ao+envm(reflect(rd,m))*.05*ao;}
 else if(id==1||id==3){float x=p.x;bool coil=x<sweep;float f=fract(x/.075+atan(p.z,p.y)/6.283)*2.-1.;vec3 cu=vec3(.96,.50,.28);
  if(coil&&id==1){vec3 m=normalize(n*sqrt(max(1.-f*f*.86,.02))+vec3(f*.93,0,0));float o_=1.-pow(abs(f),6.)*.8;c=(lamp(p,m,v,.27,cu*.05,cu)*.75+envm(reflect(rd,m))*cu)*o_+cu*.01;}
  else{vec3 al=x<0.?vec3(.42,.42,.44):vec3(.50,.022,.02);c=lamp(p,n,v,.32,al,vec3(.05))+envm(reflect(rd,n))*.07;if(coil&&id==3)c=cu*.03+vec3(.62,.22,1.)*on*.7;}
  c*=.35+.65*smoothstep(0.,.35,p.y);c+=vec3(1.,.75,.5)*exp(-pow((x-sweep)/.05,2.))*1.5*step(abs(sweep),hl-.01);}
 else if(id==2){float f=fract(p.x/.075)*2.-1.;c=vec3(.06,.028,.016)*(1.-f*f)+vec3(.62,.22,1.)*on*.05;}
 else if(id==4){vec2 e=p.xz-cps[ci];float r=length(e);vec3 br=vec3(.88,.62,.30);if(r>.53){float f=(r-.575)/.045;vec3 m=normalize(vec3(e/r*f*.8,1.2).xzy);c=lamp(p,m,v,.28,br*.05,br)*.7+envm(reflect(rd,m))*br;}
  else{vec3 al=vec3(.62,.60,.55);float an=atan(e.x,e.y);float tk=abs(fract(an/6.28318*16.+.5)-.5)/16.*6.283*r;al*=1.-.85*smoothstep(.012,.006,tk)*smoothstep(.41,.42,r)*smoothstep(.51,.50,r);
   float A_=nd[ci];vec2 u=vec2(sin(A_),cos(A_)),w=vec2(u.y,-u.x);vec2 sh=e-vec2(.035,-.035);float s1=abs(dot(sh,w))-.075*(1.-abs(dot(sh,u))/.44);al*=1.-.5*smoothstep(.03,-.02,s1);
   float l=dot(e,u),s=abs(dot(e,w))-.075*(1.-abs(l)/.44);float M=smoothstep(.006,-.006,s);vec3 nc=l>0.?vec3(.62,.02,.015):vec3(.10,.11,.13);al=mix(al,nc*(dot(e,w)>0.?1.25:.8),M);if(r<.045)al=br*.8;
   al*=.55+.45*smoothstep(.53,.44,r);c=lamp(p,n,v,.5,al,vec3(.03));float gl=smoothstep(.75,.98,dot(reflect(rd,normalize(vec3(e*.25,1.).xzy)),normalize(vec3(-.35,.8,.5))));c+=vec3(.6,.7,.85)*gl*.06*amb;}}
 else if(id==5){vec3 br=vec3(.88,.62,.30);c=lamp(p,n,v,.3,br*.05,br)*.7+envm(reflect(rd,n))*br*.8;c*=.4+.6*smoothstep(0.,.1,p.y);}
 if(inside&&on>0.)c+=strands(ro.yxz,rd.yxz,max(t0,0.),th,A*.86,t,.7/foc)*on*.8;
 if(th>50.)c=vec3(0);c*=smoothstep(26.,9.,length(p.xz));if(isnan(c.x+c.y+c.z)||isinf(c.x+c.y+c.z))c=vec3(0);o=vec4(clamp(c,0.,60.)*wt,0.);}''')
def draw(cam,w,t,L,sweep,on,win_,nd,la=1.,aa=2,amb=1.):
    if w<.003: return
    add();js=((-.25,-.25),(.25,.25)) if aa==2 else ((0,0),)
    P.p['nd'].write(np.asarray(nd,'f4').tobytes());P.p['cps'].write(CP.astype('f4').tobytes())
    for j in js: P(fb,j=j,cp=cam.pos,R=cam.R,foc=cam.f,wt=float(w)/len(js),L=float(L),sweep=float(sweep),on=float(on),win=float(win_),t=float(t),amb=float(amb))
    if la>.003:
        for l in lines(L):
            l=l[::3] if len(l)>60 else l
            if len(l)<4: continue
            for s in(1,-1):
                q3=np.stack([l[:,0],np.full(len(l),.03),s*l[:,1]],1);xy,z=cam(q3);out_=(np.abs(l[:,1])>a0*1.02)|(np.abs(l[:,0])>L/2)
                pu=.6+.4*np.sin(np.r_[0,np.cumsum(np.hypot(*np.diff(l,axis=0).T))]*3.2+t*4.)
                line(xy,np.array([.62,.25,1.])[None]*(la*w*.75*out_*pu)[:,None],cam.px(z)*.014)
