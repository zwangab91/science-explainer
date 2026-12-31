from eng import *
from lab import COMMON
# ----- wave past a shielded ring: 2-D slice through the axis, angular-spectrum propagation (exact for free space)
LA=.22;kz0=2*np.pi/LA;NX=2048;XW=12.;_x=(np.arange(NX)+.5)/NX*2*XW-XW;ZL=(-4.,5.);NZ=480
R0,HW=1.35,.52 # centre radius, half width of coated ring
TH=.28
def _calc(phi):
    zz=np.linspace(*ZL,NZ);kx=2*np.pi*np.fft.fftfreq(NX,2*XW/NX);q=np.sqrt((kz0**2-kx**2).astype(complex));edge=.03
    open_=1/(1+np.exp(-(np.abs(np.abs(_x)-R0)-HW)/edge));hole=np.abs(_x)<R0
    m=open_*np.where(hole,np.exp(1j*phi),1.);f=np.fft.fft(m*np.exp(-(_x/7.5)**8));out_=[]
    for z in zz:
        if z<-TH: a=np.exp(1j*kz0*z)*np.ones(NX)
        elif z<TH: # inside the ring: wave squeezed through hole / round outside, phase builds up along the thickness
            u=(z+TH)/(2*TH);a=np.exp(1j*kz0*z)*open_*np.where(hole,np.exp(1j*phi*u),1.)
        else: a=np.fft.ifft(f*np.exp(1j*q*(z-TH)))*np.exp(1j*kz0*TH)
        out_.append(a[NX//4:3*NX//4:2])
    return np.stack([np.real(out_),np.imag(out_)],-1).astype('f2')
PW=[tex(NX//4,NZ,2,'f2',_calc(p).tobytes()) for p in(0.,np.pi)]
P=Pass(COMMON+'''uniform vec3 cp;uniform mat3 R;uniform vec2 j;uniform float foc,wt,nb,cu,op,t,amb,ph,shW,rev,pl,holeA,mixw,plA;uniform sampler2D W0,W1;
const float R0=1.35;
const vec3 L0=vec3(-5.,7.,-7.),L1=vec3(7.,2.,-4.),L2=vec3(2.,6.,6.);const vec3 CYA=vec3(.10,.62,1.);
vec3 lamp(vec3 p,vec3 n,vec3 v,float r,vec3 alb,vec3 f0){vec3 c=vec3(0);for(int i=0;i<3;i++){vec3 l=(i==0?L0:i==1?L1:L2)-p,K=(i==0?vec3(1.,.93,.85)*95.:i==1?vec3(.5,.68,1.)*50.:vec3(.7,.8,1.)*45.);float d2=dot(l,l);l/=sqrt(d2);float nl=max(dot(n,l),0.);vec3 h=normalize(l+v);float nh=max(dot(n,h),0.),vh=max(dot(v,h),0.);
 c+=K/d2*nl*(alb/3.14+(f0+(1.-f0)*pow(clamp(1.-vh,0.,1.),5.))*D_(nh,r*r*r*r)*.25/(.25+.75*max(dot(n,v),.05)));}return c*amb;}
vec3 envm(vec3 d){float a=smoothstep(.45,.97,dot(d,normalize(vec3(-.5,.65,-.6)))),b=smoothstep(.65,.97,dot(d,normalize(vec3(.8,.15,-.5)))),e=smoothstep(.75,.98,dot(d,normalize(vec3(.1,.9,.4))));return (vec3(.02,.027,.04)*(1.2+d.y)+a*vec3(.75,.72,.68)+b*vec3(.30,.45,.75)+e*vec3(.5,.55,.65))*amb;}
float ringd(vec3 p,vec2 h,float r){vec2 q=vec2(length(p.xy)-R0,p.z);vec2 d=abs(q)-h+r;return length(max(d,0.))+min(max(d.x,d.y),0.)-r;}
float sect(vec3 p,float w){float a=abs(atan(p.x,p.y)-.0);return (a-w)*length(p.xy)*.8;} // <0 inside the window (centred on top)
vec2 map(vec3 p){vec2 r=vec2(ringd(p,vec2(.30,.035),.03),1.);
 if(nb>.001){float d=ringd(p,mix(vec2(.30,.035),vec2(.43,.20),nb),mix(.03,.09,nb));d=max(d,-sect(p,op*.52));if(d<r.x)r=vec2(d,2.);}
 if(cu>.001){float d=ringd(p,mix(vec2(.43,.20),vec2(.52,.28),cu),.12);d=max(d,-sect(p,op*.80));if(d<r.x)r=vec2(d,3.);}return r;}
void sheet(vec3 ro,vec3 rd,float th,inout vec3 c){if(shW<=0.)return;float q=-ro.y/rd.y;if(q<=0.||q>th)return;vec3 p=ro+rd*q;if(abs(p.x)>5.2||p.z<-3.9||p.z>4.9)return;
 vec2 u=vec2(p.x/12.+.5,(p.z+4.)/9.);vec2 z=mix(texture(W0,u).rg,texture(W1,u).rg,mixw);float A=length(z),re=z.x*cos(ph)+z.y*sin(ph);float cr=pow(clamp(.5+.5*re/(A+1e-3),0.,1.),2.2);float E=smoothstep(5.2,3.2,abs(p.x))*smoothstep(-3.9,-2.6,p.z)*smoothstep(4.9,3.8,p.z)*smoothstep(rev,rev-.6,p.z);
 vec3 s=mix(CYA*.75,vec3(.55,.92,1.),cr*.7)*A*(.05+1.05*cr)*.60;float cov=clamp(A*.5,0.,.55)*E*shW;c=c*(1.-cov)+s*E*shW;}
void main(){vec2 q=(gl_FragCoord.xy-vec2(960,540)+j)/foc;vec3 rd=normalize(vec3(q,1.)*R),ro=cp,v=-rd,c;float th=1e9;
 c=vec3(.006,.008,.013)*amb*(1.+rd.y);
 if(pl>.0){float tt=(.6-ro.z)/rd.z;vec3 p=ro+rd*tt;float r=length(p.xy);bool hole=r<R0;float per=.62;float I=.5+.5*cos(6.28318*p.y/per+(hole?3.14159*mixw:0.));float sh=smoothstep(.50,.60,abs(r-R0));float g=.85+.3*ns(vec3(p.xy*38.,1.));float vg=smoothstep(4.6,3.2,abs(p.x))*smoothstep(2.32,2.05,abs(p.y));c+=CYA*mix(vec3(1.),vec3(1.8,1.35,1.),I*.5)*pow(I,1.6)*.85*pl*(hole?holeA:plA)*sh*vg*g;}
 // bounding slab for the march
 float a=-1.;{vec3 i=1./rd,lo=(vec3(-1.95,-1.95,-.35)-ro)*i,hi=(vec3(1.95,1.95,.35)-ro)*i,m=min(lo,hi),M=max(lo,hi);float t0=max(max(m.x,m.y),max(m.z,0.)),t1=min(M.x,min(M.y,M.z));
  if(t0<t1){float s=t0;for(int k=0;k<70;k++){vec2 d=map(ro+rd*s);if(d.x<.0012){a=d.y;break;}s+=d.x*.85;if(s>t1)break;}if(a>0.)th=s;}}
 if(a>0.){vec3 p=ro+rd*th;vec2 e=vec2(.0012,0);vec3 n=normalize(vec3(map(p+e.xyy).x-map(p-e.xyy).x,map(p+e.yxy).x-map(p-e.yxy).x,map(p+e.yyx).x-map(p-e.yyx).x));float an=atan(p.x,p.y);float gr=ns(p*vec3(26.))*.6+ns(p*vec3(70.))*.4;
  if(a<1.5){float fl=.5+.5*sin(an*14.-t*3.5);float ln=smoothstep(.35,.0,abs(fract(length(p.xy)*8.33)-.5));c=lamp(p,n,v,.34,vec3(.03),vec3(.62,.60,.58))*.6+envm(reflect(rd,n))*.45+vec3(.62,.22,1.)*(.18+1.5*ln*(.35+.65*fl));}
  else if(a<2.5){vec3 f=vec3(.40,.47,.58);n=normalize(n+(gr-.5)*.10);c=lamp(p,n,v,.36,vec3(.02),f)+envm(reflect(rd,n))*f;}
  else{vec3 f=vec3(.95,.50,.30);n=normalize(n+(gr-.5)*.14);c=lamp(p,n,v,.36,f*.05,f)*.9+envm(reflect(rd,n))*f;}
  float ao=clamp(.45+map(p+n*.12).x/.12*.55,0.,1.);c*=ao;
  // cyan bounce from the wave
  c+=CYA*shW*.05*max(0.,1.-abs(p.y)*1.2);}
 sheet(ro,rd,th,c);if(isnan(c.x+c.y+c.z)||isinf(c.x+c.y+c.z))c=vec3(0);o=vec4(clamp(c,0.,60.)*wt,0.);}''')
def draw(cam,w,t,nb=1.,cu=1.,op=1.,ph=0.,sheet=0.,rev=99.,pl=0.,hole=0.,mixw=1.,plA=1.,amb=1.,aa=2):
    if w<.003: return
    add();js=[(-.25,-.25),(.25,.25)] if aa==2 else [(-.125,-.375),(.375,-.125),(-.375,.125),(.125,.375)]
    for j in js: P(fb,j=j,cp=cam.pos,R=cam.R,foc=cam.f,wt=float(w)/len(js),nb=float(nb),cu=float(cu),op=float(op),t=float(t),amb=float(amb),ph=float(ph%(2*np.pi)),shW=float(sheet),rev=float(rev),pl=float(pl),holeA=float(hole),mixw=float(mixw),plA=float(plA),W0=PW[0],W1=PW[1])
