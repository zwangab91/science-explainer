from eng import *
COM='''
uniform vec3 cp;uniform mat3 R;uniform vec2 j;uniform float foc,wt,t,A0,A1,A2,A3,A4,expo_;
float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);float r=0.;for(int k=0;k<8;k++){vec3 o_=vec3(k&1,(k>>1)&1,k>>2);vec3 w=mix(1.-f,f,o_);r+=w.x*w.y*w.z*h3(i+o_);}return r;}
float bx(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float smax(float a,float b,float k){return -smin(-a,-b,k);}
float cyl(vec3 p,float r,float h,float e){vec2 d=vec2(length(p.xz)-r+e,abs(p.y)-h+e);return min(max(d.x,d.y),0.)+length(max(d,0.))-e;}
float cap(vec3 p,vec3 a,vec3 b,float r){vec3 pa=p-a,ba=b-a;return length(pa-ba*clamp(dot(pa,ba)/dot(ba,ba),0.,1.))-r;}
float D_(float nh,float a2){float d=nh*nh*(a2-1.)+1.;return a2/(3.1416*d*d);}
int mat;
float map(vec3 p);vec3 lit(vec3 p,vec3 n,vec3 v,vec3 alb,vec3 f0,float r,float cc);
'''
MAIN='''
vec3 nrm(vec3 p,float e){vec2 k=vec2(1,-1);return normalize(k.xyy*map(p+k.xyy*e)+k.yyx*map(p+k.yyx*e)+k.yxy*map(p+k.yxy*e)+k.xxx*map(p+k.xxx*e));}
float sha(vec3 p,vec3 l,float mx,float k){float s=1.,q=.02;for(int i=0;i<SHN;i++){float d=map(p+l*q);s=min(s,k*d/q);q+=clamp(d,.02,.35);if(s<.01||q>mx)break;}s=clamp(s,0.,1.);return s*s*(3.-2.*s);}
float ao(vec3 p,vec3 n){float s=0.,w=1.;for(int i=1;i<5;i++){float d=.045*float(i*i)*.55;s+=w*(d-map(p+n*d));w*=.6;}return clamp(1.-2.2*s,0.,1.);}
float sq(vec3 d,vec3 c,vec3 u,vec3 v,vec2 s,float e){float z=dot(d,c);if(z<=0.)return 0.;vec2 q=vec2(dot(d,u),dot(d,v))/z;return smoothstep(s.x+e,s.x-e,abs(q.x))*smoothstep(s.y+e,s.y-e,abs(q.y));}
vec3 env(vec3 d,float r){vec3 c=mix(vec3(.018,.020,.028),vec3(.050,.058,.080),d.y*.5+.5);float e=.04+r*.9;
 vec3 a=normalize(vec3(-.55,.75,.35)),b=normalize(vec3(.85,.35,.25)),g=normalize(vec3(-.2,.35,-.95));
 c+=vec3(1.,.93,.84)*2.6*sq(d,a,normalize(cross(vec3(0,1,0),a)),normalize(cross(a,cross(vec3(0,1,0),a))),vec2(.55,.32),e)/(1.+r*2.);
 c+=vec3(.55,.72,1.)*1.6*sq(d,b,normalize(cross(vec3(0,1,0),b)),vec3(0,1,0),vec2(.16,.8),e)/(1.+r*2.);
 c+=vec3(.7,.8,1.)*.9*sq(d,g,normalize(cross(vec3(0,1,0),g)),vec3(0,1,0),vec2(.9,.10),e)/(1.+r*2.);return c;}
vec3 lit(vec3 p,vec3 n,vec3 v,vec3 alb,vec3 f0,float r,float cc){
 vec3 L[3]=vec3[3](normalize(vec3(-.55,.75,.40)),normalize(vec3(.85,.40,.25)),normalize(vec3(-.2,.45,-.9)));vec3 K[3]=vec3[3](vec3(1.,.93,.84)*2.7,vec3(.55,.72,1.)*.9,vec3(.7,.8,1.)*.8);
 float s=sha(p+n*.004,L[0],4.,10.),o_=ao(p,n);vec3 c=vec3(0);
 for(int i=0;i<3;i++){float nl=max(dot(n,L[i]),0.);vec3 h=normalize(L[i]+v);float nh=max(dot(n,h),0.),vh=max(dot(v,h),0.);float sh=i==0?s:mix(1.,o_,.7);
  c+=K[i]*nl*sh*(alb/3.14*2.2+(f0+(1.-f0)*pow(1.-vh,5.))*min(D_(nh,max(r*r*r*r,.0004)),18.)*.25/(.3+.7*max(dot(n,v),.05))*.5);}
 vec3 rf=reflect(-v,n);float fr=pow(1.-max(dot(n,v),0.),5.);float ro_=o_*mix(1.,s,.35);
 c+=alb*mix(vec3(.05,.045,.045),vec3(.11,.13,.17),n.y*.5+.5)*o_*1.7+env(rf,r)*(f0+(max(vec3(1.-r),f0)-f0)*fr)*ro_;
 if(cc>0.)c+=env(rf,.03)*(.04+.7*fr)*cc*ro_;
 return c;}
void main(){vec2 q=(gl_FragCoord.xy-vec2(960,540)+j)/foc;vec3 rd=normalize(vec3(q,1.)*R),ro=cp;float th=NEAR;float d=1.;int i=0;for(;i<STN;i++){d=map(ro+rd*th);if(d<.0006*th)break;th+=d*STP;if(th>FAR)break;}
 vec3 c;if(th>FAR)c=back(rd);else{vec3 p=ro+rd*th;map(p);int m=mat;vec3 n=nrm(p,max(.0007*th,.0008));c=shade(p,n,-rd,m,th);float f=smoothstep(FOG0,FOG1,length(p.xz-FC));c=mix(c,back(rd),f);}
 c+=over(ro,rd,th);
 if(isnan(c.x+c.y+c.z)||isinf(c.x+c.y+c.z))c=vec3(0);o=vec4(clamp(c,0.,30.)*wt,0.);}'''
class March:
    def __init__(s,body,near=1.,far=20.,stn=90,stp=.9,shn=22,fog=(5.,11.),fc=(0,0)):
        d=f'#define NEAR {near:.3f}\n#define FAR {far:.3f}\n#define STN {stn}\n#define STP {stp:.3f}\n#define SHN {shn}\n#define FOG0 {fog[0]:.3f}\n#define FOG1 {fog[1]:.3f}\n#define FC vec2({fc[0]:.3f},{fc[1]:.3f})\n'
        s.P=Pass(d+COM+body+MAIN)
    def __call__(s,cam,w=1.,t=0.,A=(0,0,0,0,0),aa=2):
        if w<.003: return
        A=list(A)+[0]*5;add();js=[(-.25,.12),(.25,-.12)] if aa==2 else [(0,0)] if aa==1 else [(-.125,-.375),(.375,-.125),(-.375,.125),(.125,.375)]
        for j in js: s.P(fb,j=j,cp=cam.pos,R=cam.R,foc=cam.f,wt=float(w)/len(js),t=float(t),A0=float(A[0]),A1=float(A[1]),A2=float(A[2]),A3=float(A[3]),A4=float(A[4]))
def begin(): fb.use();ctx.clear(0,0,0,0)
# ---------------- lab: chip in its holder, copper coil, kilogram
LAB='''
const float PI=3.14159265;
// A0: number of chips shown (1 or 3)  A1: coil amount  A2: field glow  A3: kilogram  A4 unused
float chipmat;
float chip(vec3 p){ // ceramic holder 1.3 wide, gold pads, silicon sliver, wires
 float b=bx(p-vec3(0,.05,0),vec3(.66,.05,.50),.012);float bound=bx(p-vec3(0,.13,0),vec3(.68,.15,.52),0.);if(bound>.12)return bound+.02;
 float d=b;mat=1;vec3 q=p;float w=smax(d,-bx(p-vec3(0,.115,0),vec3(.40,.05,.23),.01),.01);d=w;
 float s=bx(p-vec3(0,.082,0),vec3(.33,.017,.155),.002);if(s<d){d=s;mat=2;}
 // pads: on the holder, 6 long side each, 1 each short end
 vec3 a=vec3(abs(p.x),p.y,abs(p.z));float ix=clamp(floor(p.x/.17+.5),-1.,1.);vec3 u=vec3(p.x-ix*.17,p.y-.1015,a.z-.345);float pd=bx(u,vec3(.045,.004,.075),.003);
 pd=min(pd,bx(vec3(a.x-.525,p.y-.1015,p.z),vec3(.085,.004,.05),.003));
 // pads on the sliver
 u=vec3(p.x-ix*.17,p.y-.1005,a.z-.118);pd=min(pd,bx(u,vec3(.022,.003,.020),.002));pd=min(pd,bx(vec3(a.x-.285,p.y-.1005,p.z),vec3(.022,.003,.055),.002));
 if(pd<d){d=pd;mat=3;}
 // bond wires: arcs in the plane x=const, from sliver pad to holder pad
 {vec2 g=vec2((a.z-.21)/.095,(p.y-.105)/.085);float r=length(g);float e=(r-1.)*.087;float wv=length(vec2(e,p.x-ix*.17+ix*.0*a.z))-.0045;if(p.y<.103)wv=max(wv,.103-p.y);if(wv<d){d=wv;mat=3;}
  g=vec2((a.x-.40)/.105,(p.y-.105)/.085);r=length(g);e=(r-1.)*.09;for(int k=0;k<1;k++){wv=length(vec2(e,abs(p.z)-.022))-.0045;if(p.y<.103)wv=max(wv,.103-p.y);if(wv<d){d=wv;mat=3;}}}
 return d*.92;}
float map(vec3 p){float d=p.y;int m=0;
 if(A0<1.5){float c=chip(p);if(c<d){d=c;m=mat;}}
 else{float i=clamp(floor(p.x/1.75+.5),-1.,1.);vec3 q=p;q.x-=i*1.75;float c=chip(q);if(c<d){d=c;m=mat;}}
 if(A1>.01){ // cut-away copper coil: stack of rings round the holder, open at the front
  float R0=1.65;float r=length(p.xz);float k=clamp(floor((p.y)/.21),0.,10.);vec2 g=vec2(r-R0,p.y-.105-k*.21-(1.-A1)*3.6);float c=length(g)-.098;g=vec2(r-R0-.2,p.y-.105-k*.21-(1.-A1)*3.6);c=min(c,length(g)-.098);
  float cut=p.z-.18;c=max(c,cut);if(c<d){d=c;m=5;}}
 if(A3>.01){vec3 q=p-vec3(1.45,.42+(1.-A3)*3.,-.35);float c=cyl(q,.40,.42,.025);if(c<d){d=c;m=6;}}
 mat=m;return d;}
vec3 back(vec3 d){return vec3(.006,.008,.013);}
vec3 shade(vec3 p,vec3 n,vec3 v,int m,float th){vec3 q=p;float id=0.;if(A0>1.5){id=clamp(floor(p.x/1.75+.5),-1.,1.);q.x-=id*1.75;}
 if(m==0){float g=ns(vec3(p.x*1.2,p.z*11.,1.))*.6+ns(vec3(p.x*5.,p.z*46.,4.))*.4;return lit(p,n,v,mix(vec3(.018,.013,.011),vec3(.055,.034,.024),g),vec3(.04),.38+.15*g,0.);}
 if(m==1){float g=ns(p*90.);return lit(p,n,v,vec3(.62,.60,.57)*(.9+.12*g),vec3(.04),.45,.35);}
 if(m==2){ // sliver: mesa outline, scratches, specks
  vec2 u=q.xz;float bar=max(abs(u.x)-.30,abs(u.y)-.062);float ix=clamp(floor(u.x/.17+.5),-1.,1.);bar=min(bar,max(abs(u.x-ix*.17)-.010,abs(u.y)-.125));float e=smoothstep(.0035,.0,abs(bar)),in_=smoothstep(.002,-.002,bar);
  vec3 f0=id<-.5?vec3(.30,.33,.40):id>.5?vec3(.16,.22,.20):A0>1.5?vec3(.40,.31,.27):vec3(.30,.33,.40);float nn=ns(vec3(u*130.,2.))*.5+ns(vec3(u*37.,5.))*.5;float sp=smoothstep(.80,.9,ns(vec3(u*210.,7.)));
  vec3 al=mix(vec3(.02,.026,.045),vec3(.035,.05,.10),in_);if(id>.5&&A0>1.5)al=mix(vec3(.10,.15,.12),vec3(.035,.05,.045),in_);if(id==0.&&A0>1.5)al=mix(vec3(.055,.035,.03),vec3(.10,.055,.035),in_);
  vec3 m2=normalize(n+vec3(nn-.5,0,ns(vec3(u*40.,9.))-.5)*.10);vec3 c=lit(p,n.y>.5?m2:n,v,al,f0,.16+.25*nn,0.);
  if(n.y>.5)c+=e*vec3(.25,.40,.75)*.35+sp*vec3(.35,.28,.22)*.35;return c;}
 if(m==3)return lit(p,n,v,vec3(.10,.06,.015),vec3(1.,.72,.32),.22+.1*ns(p*60.),0.);
 if(m==5){float g=ns(vec3(atan(p.x,p.z)*30.,p.y*40.,1.));vec3 c=lit(p,n,v,vec3(.06,.028,.014),vec3(.96,.52,.30),.24+.12*g,0.);if(n.z>.95)c=lit(p,n,v,vec3(.16,.075,.04),vec3(.96,.55,.34),.4,0.);return c*1.1;}
 float g=ns(vec3(atan(p.x-1.45,p.z+.35)*3.,p.y*260.,1.));return lit(p,n,v,vec3(.03),vec3(.74,.75,.78)*(.92+.1*g),.13+.08*g,0.);}
vec3 over(vec3 ro,vec3 rd,float th){ // field threading the coil, running downwards
 if(A2<.01)return vec3(0);float s=0.;for(int i=0;i<26;i++){float fi=float(i);float a=fi*2.39996,r=.26*sqrt(fi+.5)*.98;vec2 c=r*vec2(cos(a),sin(a));vec2 oc=ro.xz-c;float aa=dot(rd.xz,rd.xz)+1e-5,q=clamp(-dot(oc,rd.xz)/aa,.1,th);vec3 p=ro+rd*q;float d=length(p.xz-c);float w=max(.007,.8/foc*q);float pu=.35+.65*pow(.5+.5*sin(p.y*4.+t*3.+fi*2.1),3.);s+=(exp(-d*d/(w*w))+.02/(1.+d*d/(w*w)/30.))*pu*smoothstep(3.6,1.6,p.y)*smoothstep(0.,.12,p.y);}
 return vec3(.42,.20,1.)*s*A2*.7;}
'''
lab=March(LAB,near=.5,far=16.,stn=110,shn=24,fog=(3.6,8.5))
# ---------------- doughnut <-> mug
DON='''
#define CY (mix(.99,.848,smoothstep(.0,.75,A2)*.999)*(1.-.30*A0)*(1.-.22*A1))
// A0: squash  A1: stretch  A2: body grows  A3: cup is hollowed  A4: icing -> glaze
float map(vec3 p){float d=p.y;int m=0;vec3 q=p-vec3(0,CY,0);float b=length(q)-2.6;if(b>.3){mat=0;return min(d,b);}
 q.y/=1.-.30*A0;q.x/=1.+.18*A0+.35*A1;q.y/=1.-.22*A1;
 vec3 u=q-vec3(-.62*A2,.0,0);float R0=mix(.62,.46,A2),r0=mix(.36,.125,A2);
 float to=length(vec2(length(u.xy*vec2(mix(1.,1.1,A2),1.))-R0,u.z))-r0;
 float e=to;
 if(A2>.001){float br=mix(.05,.66,A2),bh=mix(.05,.80,A2);vec3 c=q-vec3(mix(.62,.42,A2),mix(.0,-.04,A2),0);float cy=cyl(c,br,bh,mix(.05,.07,A2));e=smin(to,cy,.10);
  if(A3>.001){float dp=1.52*A3;vec3 h=c-vec3(0,bh-dp*.5+.02+.2,0);float ho=cyl(h,br-.085,dp*.5+.2,.10*min(1.,A3*2.));e=smax(e,-ho,.05);}}
 m=1;e*=.62;if(e<d){d=e;}else m=0;mat=m;return d;}
vec3 back(vec3 d){return mix(vec3(.030,.020,.028),vec3(.012,.012,.022),smoothstep(-.1,.5,d.y));}
vec3 shade(vec3 p,vec3 n,vec3 v,int m,float th){
 if(m==0)return lit(p,n,v,vec3(.16,.085,.105),vec3(.04),.35,.25);
 vec3 q=p-vec3(0,CY,0);float k=1.-A4;float an=atan(q.y,q.x),rr=length(q.xy);
 // icing on the front half, dough behind
 float edge=.02+.05*sin(an*7.)+.035*sin(an*11.+1.);float ic=smoothstep(-.012,.012,q.z-edge-.0);
 float g=ns(p*26.);vec3 dough=mix(vec3(.50,.25,.085),vec3(.66,.40,.17),g*.6+.4*smoothstep(.12,.0,abs(q.z)));
 vec3 pink=vec3(.86,.24,.40);vec3 al=mix(dough,pink,ic);float ro_=mix(.62,.22,ic);
 // sprinkles
 if(k>.01&&ic>.5){vec2 a=vec2(an*4.3,rr*7.5);for(int i=-1;i<=1;i++)for(int l=-1;l<=1;l++){vec2 c=floor(a)+vec2(i,l);float h=h3(vec3(c,3.)),h2=h3(vec3(c,8.)),hh=h3(vec3(c,5.));vec2 z=a-c-vec2(.25+.5*h,.25+.5*h2);float w=hh*6.28;vec2 e=vec2(cos(w),sin(w));z-=e*clamp(dot(z,e),-.20,.20);float s=length(z)-.075;if(hh>.25){vec3 sc=h<.25?vec3(.95,.93,.88):h<.5?vec3(.10,.55,.85):h<.75?vec3(.98,.70,.10):vec3(.20,.70,.35);al=mix(al,sc,k*smoothstep(.03,-.01,s));al*=1.-.25*k*smoothstep(.10,.03,s)*smoothstep(-.02,.03,s);}}}
 vec3 mug=vec3(.80,.20,.36);al=mix(al,mug,A4);ro_=mix(ro_,.2,A4);return lit(p,n,v,al,vec3(.045),ro_,mix(ic*.7,1.,A4));}
vec3 over(vec3 ro,vec3 rd,float th){return vec3(0);}
'''
don=March(DON,near=2.,far=16.,stn=120,stp=1.,shn=26,fog=(4.,9.))
