// Exact Schwarzschild views from and around a neutron star. Lengths in metres.
#include <cmath>
#include <cstring>
#include <vector>
#include <algorithm>
using namespace std;
typedef double D;
static const D PI=3.14159265358979323846;
struct V{D x,y,z;V(D a=0,D b=0,D c=0):x(a),y(b),z(c){}};
static inline V operator+(V a,V b){return V(a.x+b.x,a.y+b.y,a.z+b.z);}static inline V operator-(V a,V b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V operator*(V a,D s){return V(a.x*s,a.y*s,a.z*s);}static inline V operator*(V a,V b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline D dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline V cross(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline D len(V a){return sqrt(dot(a,a));}static inline V nrm(V a){return a*(1/len(a));}
static inline D cl(D x,D a,D b){return x<a?a:x>b?b:x;}static inline D mx(D a,D b){return a>b?a:b;}static inline D ss(D a,D b,D x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
extern "C" struct P{int W,H,mode,proj; // mode 0 ground, 1 outside, 2 city ; proj 1 fisheye
 D R,rs;          // star radius, Schwarzschild radius
 D cx,cy,cz;      // camera, ground mode: metres above ground at origin ; outside mode: cy=r (radial is +y)
 D yaw,pitch,roll,fov; D spin,dspin;int nblur; D sky,star,ground,tint,grid; D figx,figz,figh;int fig,pose; D coin[4];
 D rot,sptheta,spot,poles; D fexp,reflect; D dim; D dash;};
static const float*TX;static int TW,TH;static const D*ST;static int NS;static float BB[2048][3];
extern "C" void init(const float*t,int w,int h,const D*s,int n,const float*b){TX=t;TW=w;TH=h;ST=s;NS=n;memcpy(BB,b,sizeof BB);}
static void bb(D T,D*o){D x=(log(T)-log(200.))/(log(2e7)-log(200.))*2047;x=cl(x,0,2046);int i=x;D f=x-i;for(int c=0;c<3;c++)o[c]=BB[i][c]*(1-f)+BB[i+1][c]*f;}
// ---------- geodesic tables: angle from outward radial at camera -> swept angle (sky) or hit angle (surface)
enum{NT=3000};static D aC,skyA[NT],skyP[NT],surA[NT],surP[NT];static D tR=-1,tS=-1,tC=-1;
static bool shoot(D r,D R,D rs,D a,D&phi){D f=sqrt(1-rs/r),u=1/r,v=-u*f/tan(a),uR=1/R;D h=2e-4;D x=0;
  for(int i=0;i<6000;i++){D k1=v,l1=-u+1.5*rs*u*u,a2=u+.5*h*k1,k2=v+.5*h*l1,l2=-a2+1.5*rs*a2*a2,a3=u+.5*h*k2,k3=v+.5*h*l2,l3=-a3+1.5*rs*a3*a3,a4=u+h*k3,k4=v+h*l3,l4=-a4+1.5*rs*a4*a4;
    D un=u+h/6*(k1+2*k2+2*k3+k4),vn=v+h/6*(l1+2*l2+2*l3+l4);
    D tg=un<=0?0:un>=uR&&vn>0?uR:-1;
    if(tg>=0){// cubic Hermite root
      D lo=0,hi=1;for(int k=0;k<30;k++){D m=.5*(lo+hi),m2=m*m,m3=m2*m;D y=(2*m3-3*m2+1)*u+(m3-2*m2+m)*h*v+(-2*m3+3*m2)*un+(m3-m2)*h*vn;if(tg==0?y>0:y<uR)lo=m;else hi=m;}phi=x+h*lo;return tg==0;}
    u=un;v=vn;x+=h;h=min(.01,h*1.08);}phi=x;return false;}
extern "C" void table(D rc,D R,D rs){if(rc==tC&&R==tR&&rs==tS)return;tC=rc;tR=R;tS=rs;
  D lo=1e-6,hi=PI-1e-6,p;for(int i=0;i<52;i++){D m=.5*(lo+hi);if(shoot(rc,R,rs,m,p))lo=m;else hi=m;}aC=lo;
  for(int i=0;i<NT;i++){D s=(i+.5)/NT;D q=1-(1-s)*(1-s)*(1-s);skyA[i]=aC*q;shoot(rc,R,rs,skyA[i],skyP[i]);D w=(i+.5)/NT;surA[i]=aC+(PI-aC)*w*w*w*.999999;shoot(rc,R,rs,surA[i],surP[i]);}}
extern "C" D crit(){return aC;}
static inline D skyphi(D a){D q=cl(a/aC,0,1);D s=(1-cbrt(1-q))*NT-.5;if(s<0)return skyP[0]*a/skyA[0];if(s>NT-1.001)s=NT-1.001;int i=s;D f=(a-skyA[i])/(skyA[i+1]-skyA[i]);return skyP[i]+(skyP[i+1]-skyP[i])*f;}
static inline D surphi(D a){D w=cbrt(cl((a-aC)/(PI-aC),0,1)/.999999)*NT-.5;w=cl(w,0,NT-1.001);int i=w;D f=(a-surA[i])/(surA[i+1]-surA[i]);return surP[i]+(surP[i+1]-surP[i])*f;}
extern "C" D q_sky(D a){return skyphi(a);} extern "C" D q_sur(D a){return surphi(a);}
extern "C" D q_inv(D p){int lo=0,hi=NT-1;if(p>skyP[NT-1])return -1;if(p<skyP[0])return skyA[0]*p/skyP[0];while(hi-lo>1){int m=(lo+hi)/2;if(skyP[m]<p)lo=m;else hi=m;}return skyA[lo]+(skyA[hi]-skyA[lo])*(p-skyP[lo])/(skyP[hi]-skyP[lo]+1e-18);}
// ---------- noise
static inline D hs(int x,int y,int z=0){unsigned n=x*374761393u+y*668265263u+z*2147483647u*3u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffffff)/16777216.;}
static D vn(D x,D y,int s=0){int i=floor(x),j=floor(y);D a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return (hs(i,j,s)*(1-a)+hs(i+1,j,s)*a)*(1-b)+(hs(i,j+1,s)*(1-a)+hs(i+1,j+1,s)*a)*b;}
static D fbm(D x,D y,int o,int s=0){D a=0,w=.5,n=0;for(int i=0;i<o;i++){a+=w*vn(x,y,s+i);n+=w;w*=.5;D t=x*1.6+y*1.2;y=-x*1.2+y*1.6;x=t;}return a/n;}
static D sn(V w,D f,int o,int s){D ax=w.x*w.x,ay=w.y*w.y,az=w.z*w.z;ax*=ax;ay*=ay;az*=az;D t=ax+ay+az;return (ax*fbm(w.y*f+9,w.z*f+5,o,s)+ay*fbm(w.x*f+3,w.z*f+7,o,s+3)+az*fbm(w.x*f+1,w.y*f+8,o,s+5))/t-.5;}
static void vor(D x,D y,D&f1,D&f2,D&id){int i=floor(x),j=floor(y);f1=f2=9;for(int b=-1;b<=1;b++)for(int a=-1;a<=1;a++){D px=i+a+hs(i+a,j+b,7)-x,py=j+b+hs(i+a,j+b,9)-y,d=sqrt(px*px+py*py);if(d<f1){f2=f1;f1=d;id=hs(i+a,j+b,11);}else if(d<f2)f2=d;}}
// ---------- astronaut SDF
static int POSE;static D CO[4];
static inline D smin(D a,D b,D k){D h=mx(k-fabs(a-b),0)/k;return min(a,b)-h*h*k*.25;}
static inline D caps(V p,V a,V b,D r1,D r2){V pa=p-a,ba=b-a;D h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(pa-ba*h)-(r1+(r2-r1)*h);}
static inline D rbox(V p,V c,V b,D r){V q(fabs(p.x-c.x)-b.x+r,fabs(p.y-c.y)-b.y+r,fabs(p.z-c.z)-b.z+r);return len(V(mx(q.x,0),mx(q.y,0),mx(q.z,0)))+min(mx(q.x,mx(q.y,q.z)),0.)-r;}
static inline D elli(V p,V c,V r){V q=p-c;D k0=len(V(q.x/r.x,q.y/r.y,q.z/r.z)),k1=len(V(q.x/r.x/r.x,q.y/r.y/r.y,q.z/r.z/r.z));return k0*(k0-1)/(k1+1e-9);}
static inline D torusY(V p,V c,D R,D r){V q=p-c;D a=sqrt(q.x*q.x+q.z*q.z)-R;return sqrt(a*a+q.y*q.y)-r;}
static D body(V p,int*m){ // material: 0 suit 1 visor 2 pack 3 boot 4 accent 5 metal 6 glove 7 coin
  D s=p.x>0?1:-1;V q(fabs(p.x),p.y,p.z);D d=1e9;int id=0;
  auto U=[&](D e,int i){if(e<d){d=e;id=i;}};
  V kn(.125,.50,.03),an(.13,.13,-.005),hp(.10,.93,0);
  D leg=smin(caps(q,hp,kn,.125,.098),caps(q,kn,an,.097,.088),.05);
  D tor=smin(rbox(q,V(0,1.24,0),V(.235,.25,.155),.13),elli(q,V(0,.97,0),V(.20,.15,.145)),.09);
  V sh(.255,1.42,0),el(.345,1.17,-.02),ha(.355,.93,.07);
  if(POSE==1&&s>0){sh=V(.255,1.42,0);el=V(.33,1.19,.10);ha=V(.27,1.055,.36);}
  D arm=smin(caps(q,sh,el,.092,.078),caps(q,el,ha,.076,.062),.04);
  D fold=0;D s0=min(leg,min(tor,arm));if(s0<.06)fold=.0045*sin(74*p.y+5*sin(9*p.x+7*p.z)+3*s)*exp(-40*(q.y-.5)*(q.y-.5))+.004*sin(80*p.y+30*p.z)*exp(-60*(q.y-1.17)*(q.y-1.17))+.0035*sin(60*p.y+8*sin(8*p.x))*exp(-60*(q.y-.88)*(q.y-.88))+.0025*sin(23*p.x+31*p.y+17*p.z)*sin(19*p.y-13*p.x);
  D suit=smin(smin(leg,tor,.07),arm,.05)+fold;U(suit,0);
  D st=fabs(q.y-.70)<.028||(q.y>1.255&&q.y<1.30&&q.x>.245)?1:0;if(st>0&&id==0)id=4;
  U(smin(rbox(q,V(.13,.055,.045),V(.068,.06,.155),.04),caps(q,V(.13,.1,-.01),V(.13,.22,-.005),.092,.097),.04),3);
  U(rbox(p,V(0,1.27,-.255),V(.225,.33,.115),.05),2);
  U(rbox(p,V(0,1.645,-.25),V(.15,.05,.085),.03),2);
  if(p.z<-.34&&id==2){if(fabs(p.x)<.14&&fabs(p.y-1.36)<.12)id=5;}
  V hc(0,1.70,.01);D hel=len(p-hc)-.158;U(hel,1);
  { // hard shell covers back and top of the helmet
    D shl=len(p-hc)-.168;D cut=(p.z-hc.z)*.94+(-(p.y-hc.y))*.22-.045;U(max(shl,cut),0);}
  U(torusY(p,V(0,1.545,.0),.135,.024),5);
  U(torusY(q-ha,V(0,.065,0),.052,.012)*.9,5);
  D gl=smin(elli(q,ha+V(0,-.05,.01),V(.045,.07,.055)),caps(q,ha+V(-.015,-.03,.035),ha+V(-.03,-.075,.06),.02,.016),.025);
  if(POSE==1&&s>0){gl=smin(elli(q,ha+V(-.005,-.015,.055),V(.042,.034,.07)),smin(caps(q,ha+V(.02,-.02,.10),ha+V(.0,-.055,.135),.017,.013),caps(q,ha+V(-.035,-.02,.06),ha+V(-.012,-.058,.118),.017,.013),.012),.025);}
  U(gl,6);
  if(id==0||id==1){D ho=caps(q,V(.14,1.18,-.2),V(.205,1.12,.10),.017,.017);U(smin(ho,caps(q,V(.205,1.12,.10),V(.10,1.24,.158),.017,.017),.03),5);U(rbox(p,V(0,1.25,.165),V(.10,.07,.03),.015),2);}
  if(m)*m=id;return d;}
static D coinD(V p){V q=p-V(CO[0],CO[1],CO[2]);D c=cos(CO[3]),s=sin(CO[3]);D y=q.y*c-q.z*s,z=q.y*s+q.z*c;D a=sqrt(q.x*q.x+z*z)-.0125,b=fabs(y)-.0010;return min(mx(a,b),0.)+sqrt(mx(a,0)*mx(a,0)+mx(b,0)*mx(b,0))-.0004;}
static D scene(V p,int*m){D d=body(p,m);if(CO[1]>0){D c=coinD(p);if(c<d){d=c;if(m)*m=7;}}return d;}
// ---------- sky
struct Ctx{const P*p;bool lazy=false;V F,Rr,U;D g;D tk[3];D k;D cs,sn;D Re;D gc[3];};
static inline void toGal(const Ctx&c,V d,V&o,D da){D a=c.p->spin+da,C=cos(a),S=sin(a);D x=d.x*C+d.z*S,z=-d.x*S+d.z*C;o=V(x,z,-d.y);}
static inline V fromGal(const Ctx&c,V g,D da){D a=c.p->spin+da,C=cos(a),S=sin(a);D x=g.x,z=g.y;return V(x*C-z*S,-g.z,x*S+z*C);}
static void tex(V g,D*o){D lon=atan2(g.y,g.x),lat=asin(cl(g.z,-1,1));D x=(.5-lon/(2*PI))*TW-.5,y=(.5-lat/PI)*TH-.5;y=cl(y,0,TH-1.001);if(x<0)x+=TW;int xi=x,yi=y;D fx=x-xi,fy=y-yi;xi%=TW;int x2=(xi+1)%TW;
  for(int c=0;c<3;c++)o[c]=(TX[(yi*TW+xi)*3+c]*(1-fx)+TX[(yi*TW+x2)*3+c]*fx)*(1-fy)+(TX[((yi+1)*TW+xi)*3+c]*(1-fx)+TX[((yi+1)*TW+x2)*3+c]*fx)*fy;}
static const D AMB[3]={1.25,.70,.22};
static inline void tintit(D t,D psi,D*o){if(t<=0||psi<=PI/2)return;D l=.25*o[0]+.55*o[1]+.2*o[2];D k=t*ss(PI/2,PI/2+.012,psi);for(int c=0;c<3;c++)o[c]=o[c]*(1-k)+l*1.25*AMB[c]*k;}
static void skydir(const Ctx&c,V d,D*o){ // d local unit, radial=+y
  D a=acos(cl(d.y,-1,1));if(a>aC)a=aC;D ph=skyphi(a);D h=sqrt(d.x*d.x+d.z*d.z)+1e-15;V e(sin(ph)*d.x/h,cos(ph),sin(ph)*d.z/h);o[0]=o[1]=o[2]=0;
  int n=c.p->nblur>1?8:1;for(int i=0;i<n;i++){V g;toGal(c,e,g,n>1?c.p->dspin*((i+.5)/n-.5):0);D t[3];tex(g,t);for(int k=0;k<3;k++)o[k]+=t[k]/n;}
  for(int k=0;k<3;k++)o[k]=(o[k]+.0004)*c.p->sky*c.tk[k];
  D psi=fmod(ph,2*PI);if(psi>PI)psi=2*PI-psi;tintit(c.p->tint,ph>PI?0:ph,o);
  if(c.p->dash>0&&ph<PI){D w=fabs(ph-PI/2);D az=atan2(d.z,d.x)/(2*PI)*90;D on=ss(.0,.12,fabs(az-floor(az)-.5)-.12);D l=c.p->dash*on*(1-ss(.004,.008,w));o[0]+=l*.9;o[1]+=l*.62;o[2]+=l*.3;}}
// ---------- ground
static inline D lineaa(D x,D w,D fp){D d=fabs(x-floor(x+.5));D e=mx(fp,w*.5);return cl((w+e-d)/(e*1.)+0.,0,1)*min(1.,w/(e))*1.;}
static void groundcol(const Ctx&c,D x,D z,D dist,D cosv,D fp,D*o){ // emissive crust: dim plates, brighter where hotter deeper layers show in the seams
  D L=c.p->ground;D m=0,n=0,hot=0;D k=1-ss(.10,1.6,fp);
  if(k>0){D f1,f2,id;D wx=.55*(fbm(x*1.1,z*1.1,3,31)-.5),wz=.55*(fbm(x*1.1,z*1.1,3,41)-.5);vor(x*.85+wx,z*.85+wz,f1,f2,id);D e=f2-f1;D w0=.010,ew=mx(w0,fp*.85*1.2);
    D seam=exp(-e*e/(2*ew*ew))*min(1.,w0/ew*1.6);D halo=exp(-e*e/(2*.07*.07))*.22*(1-ss(.05,.4,fp));D pw=ss(.35,.65,fbm(x*.7,z*.7,2,51));hot=(seam*2.6+halo)*(.25+.75*pw)*k;
    m=(id-.5)*.20*k;m+=(fbm(x*7,z*7,4,5)-.5)*.75*(1-ss(.02,.22,fp));m+=(fbm(x*45,z*45,2,15)-.5)*.35*(1-ss(.003,.02,fp));}
  D k2=1-ss(3,30,fp);if(k2>0)n=(fbm(x*.13,z*.13,4,17)-.5)*.8*k2;
  D v=L*mx(.2,1+m+n);o[0]=v*.40+L*hot*.85;o[1]=v*.64+L*hot*.95;o[2]=v*1.0+L*hot*1.05;}
static void spheregrid(const Ctx&c,V s,D fp,D amt,D*o){D lat=asin(cl(s.x,-1,1))*180/PI/15+.5,lon=atan2(s.z,s.y)*180/PI/15+.5;D w=.018,f=fp*180/PI/15;D cl1=cos(asin(cl(s.x,-1,1)))+1e-3;
  D g=mx(lineaa(lat,w,f),lineaa(lon,w/cl1,f/cl1)*(cl1>.12));o[0]+=amt*g*.25;o[1]+=amt*g*.55;o[2]+=amt*g*1.0;}
static bool ground(const Ctx&c,V ro,V d,D*o,D&dist,V&hp){const P*p=c.p;D K=1/c.Re;D y=ro.y,b=d.y; // y + s b + s^2 K/2 =0
  D s=-1;if(fabs(K)<1e-12){if(b<0)s=-y/b;}else{D q=b*b-2*K*y;if(q>=0){if(K>0){if(b<0)s=2*y/(-b+sqrt(q));}else s=(b<0||1)?2*y/(-b+sqrt(q)):-1;}}
  if(s>0&&s<.02*p->R){dist=s;hp=ro+d*s;hp.y=0;D cosv=sqrt(mx(1e-6,b*b-2*K*y));D pix=s/c.k; D fp=pix/mx(cosv,.02);groundcol(c,hp.x,hp.z,s,cosv,sqrt(fp*pix)*.5+fp*.25,o);
    if(p->grid>0){D r=p->R;V sp(hp.x/r,1,hp.z/r);spheregrid(c,nrm(sp),fp/r,p->grid,o);}
    if(p->reflect>0){D F=.75*pow(1-cosv,5);if(F>.02){V up(d.x,cosv,d.z);up=nrm(up);D t[3];skydir(c,up,t);for(int k=0;k<3;k++)o[k]+=(F-.02)*t[k]*p->reflect;}}
    return true;}
  D a=acos(cl(b,-1,1));if(a<=aC)return false;D ph=surphi(a);dist=ph*p->R;D h=sqrt(d.x*d.x+d.z*d.z)+1e-12;V sp(sin(ph)*d.x/h,cos(ph),sin(ph)*d.z/h);
  D L=p->ground;D n=(fbm(sp.x*9+sp.y*3,sp.z*9-sp.y*4,4,17)-.5)*.35;o[0]=L*.52*(1+n);o[1]=L*.73*(1+n);o[2]=L*(1+n);
  if(p->grid>0){D e=1e-4;D dp=fabs(surphi(min(a+e,PI-1e-3))-ph)/e/c.k;spheregrid(c,sp,mx(dp,1/c.k),p->grid,o);}
  hp=sp;return true;}
static D ao(V p,V n){D o=0,w=1;for(int i=1;i<=4;i++){D h=.03*i*i*.6+.01;o+=mx(h-scene(p+n*h,0),0)*w;w*=.55;}return cl(1-3.2*o,0,1);}
static bool figure(const Ctx&c,V ro,V d,D tmax,D*o,D&th){const P*p=c.p;D C=cos(p->figh),S=sin(p->figh);auto L=[&](V v){return V(v.x*C-v.z*S,v.y,v.x*S+v.z*C);};
  V r=L(ro-V(p->figx,0,p->figz)),e=L(d);
  // bounding sphere-ish box
  D t0=0,t1=tmax;V lo(-.55,-.02,-.45),hi(.55,2.0,.75);D rr[3]={r.x,r.y,r.z},ee[3]={e.x,e.y,e.z},l[3]={lo.x,lo.y,lo.z},h[3]={hi.x,hi.y,hi.z};
  for(int i=0;i<3;i++){D iv=1/(fabs(ee[i])<1e-9?1e-9:ee[i]);D a=(l[i]-rr[i])*iv,b=(h[i]-rr[i])*iv;t0=mx(t0,min(a,b));t1=min(t1,mx(a,b));}
  if(t1<t0)return false;D t=t0;int m=0;bool ok=false;for(int i=0;i<110&&t<t1;i++){D q=scene(r+e*t,&m);if(q<.00025*(1+t*.6)){ok=true;break;}t+=q*.82;}
  if(!ok)return false;th=t;V x=r+e*t;D E=.0007;V n=nrm(V(scene(x+V(E,0,0),0)-scene(x-V(E,0,0),0),scene(x+V(0,E,0),0)-scene(x-V(0,E,0),0),scene(x+V(0,0,E),0)-scene(x-V(0,0,E),0)));
  D A=ao(x,n),Ad=ao(x,nrm(n+V(0,-1.2,0)));
  D al[3]={.80,.80,.79};D sp=.02,ro2=.5;if(m==1){al[0]=.05;al[1]=.03;al[2]=.01;sp=.75;}if(m==2){al[0]=.62;al[1]=.64;al[2]=.68;}if(m==3){al[0]=.34;al[1]=.36;al[2]=.40;}if(m==4){al[0]=.85;al[1]=.22;al[2]=.06;}if(m==5){al[0]=.20;al[1]=.21;al[2]=.24;sp=.25;}if(m==6){al[0]=.42;al[1]=.43;al[2]=.47;}if(m==7){al[0]=.9;al[1]=.55;al[2]=.18;sp=.4;}
  if(m==0||m==2||m==4){D sm=1;D g=.93+.14*vn(x.x*160+x.z*60,x.y*160,3);for(int k=0;k<3;k++)al[k]*=g*sm;}
  D gl[3]={.46,.69,1.};D down=.5*(1-n.y),upw=.5*(1+n.y);D ex=p->fexp;
  V v=e*-1;D fr=pow(1-cl(dot(n,v),0,1),4);V rf=e-n*(2*dot(e,n));
  D rl[3]={0,0,0};if(rf.y<-.004){for(int k=0;k<3;k++)rl[k]=p->ground*gl[k]*(m==1?1.:.8);}else{V w(rf.x*C+rf.z*S,rf.y,-rf.x*S+rf.z*C);skydir(c,nrm(w),rl);for(int k=0;k<3;k++)rl[k]=rl[k]*1.2+p->ground*gl[k]*.6*exp(-mx(rf.y,0)*26);}
  if(m==1){rl[0]*=1.25;rl[1]*=.92;rl[2]*=.55;}
  for(int k=0;k<3;k++){D dif=p->ground*gl[k]*down*(.35+.65*Ad)*1.25+(.020+.006*k)*upw*A*p->sky*4;
    o[k]=ex*(al[k]*dif*(m==1?.3:1)+(sp+(.35)*fr*(m==1?1:.45))*rl[k]*(m==1?1.:A));}
  return true;}
// ---------- shade
static void shade(const Ctx&c,V d,D*o){const P*p=c.p;o[3]=0;
  if(p->mode==0){V ro(p->cx,p->cy,p->cz);D dist=1e9;V hp;D g[3];bool G=ground(c,ro,d,g,dist,hp);D th;
    if(p->fig&&figure(c,ro,d,G?dist:1e9,o,th))return;
    if(G){for(int k=0;k<3;k++)o[k]=g[k];return;}
    if(c.lazy){o[0]=o[1]=o[2]=0;o[3]=1;return;}skydir(c,d,o);o[3]=1;return;}
  D a=acos(cl(d.y,-1,1));if(a<=aC){skydir(c,d,o);o[3]=1;return;}
  D ph=surphi(a),h=sqrt(d.x*d.x+d.z*d.z)+1e-15;V s(sin(ph)*d.x/h,cos(ph),sin(ph)*d.z/h);
  // star frame: camera looks from +y ; spin axis is +z (up on screen) ; rot turns about it
  D C=cos(p->rot),S=sin(p->rot);D it=p->sptheta;V q(s.x,s.y*cos(it)+s.z*sin(it),-s.y*sin(it)+s.z*cos(it));V w(q.x*C+q.y*S,-q.x*S+q.y*C,q.z);
  D g=c.g; D lat=asin(cl(w.z,-1,1)),lon=atan2(w.y,w.x);
  D n=sn(w,6,5,17);D n2=sn(w,34,4,27);D L=p->ground*mx(.2,1+.9*n+.55*n2);
  D fr=1;{D e=(a-aC)/mx(PI-aC,1e-6);fr=.72+.28*ss(0,.25,e);} // slight limb fall-off, atmosphere
  o[0]=L*.52*fr;o[1]=L*.73*fr;o[2]=L*fr;
  if(p->grid>0){D e=1e-5;D fp=mx(fabs(surphi(a+e)-ph)/e,sin(ph)/mx(sin(a),1e-6))/c.k;D la=lat*12/PI,lo=lon*12/PI,f=fp*12/PI,cw=mx(cos(lat),1e-3);
    D gd=mx(lineaa(la,.028,f),cw>.05?lineaa(lo,.028/cw,f/cw):0);for(int k=0;k<3;k++)o[k]=o[k]*(1-gd*.75*p->grid)+gd*p->grid*(k==0?.02:k==1?.05:.12);}
  D fpix=mx(surphi(min(a+1e-5,PI))-ph,0)/1e-5/c.k;(void)fpix;
  if(p->poles>0){for(int k=0;k<2;k++){D an=k?PI/2+lat:PI/2-lat;D z=1-ss(.16,.175,an);D cN[3]={1.9,.42,.12},cS[3]={.95,.30,1.7};for(int j=0;j<3;j++)o[j]=o[j]*(1-z*p->poles)+z*p->poles*(k?cS[j]:cN[j]);}}
  if(p->spot>0){V sp(sin(.0+PI*50/180),0,cos(PI*50/180));D an=acos(cl(dot(w,sp),-1,1));D z=1-ss(.16,.24,an),gl=exp(-an*an/.13);o[0]+=p->spot*(z*3.6+gl*.5);o[1]+=p->spot*(z*1.7+gl*.16);o[2]+=p->spot*(z*.5+gl*.03);}
  }
static V dir(const Ctx&c,D x,D y,bool&ok){const P*p=c.p;ok=true;D a=(x-p->W*.5),b=(p->H*.5-y);if(p->proj==1){D r=sqrt(a*a+b*b)+1e-9,t=r/c.k;if(t>PI*.999){ok=false;t=PI*.999;}D s=sin(t);return c.F*cos(t)+c.Rr*(a/r*s)+c.U*(b/r*s);}
  return nrm(c.F+c.Rr*(a/c.k)+c.U*(b/c.k));}
extern "C" int project(const P*p,D*v,D*o);
static void setup(const P*p,Ctx&c){c.p=p;D rc=p->mode==0?p->R+p->cy*sqrt(1-p->rs/p->R):p->cy;/* cy is a height measured by a local ruler */table(rc,p->R,p->rs);D u=p->rs/rc;c.g=1/sqrt(1-u);D b1[3],b2[3];bb(5200*c.g,b1);bb(5200,b2);for(int k=0;k<3;k++)c.tk[k]=b1[k]/b2[k];
  D uu=p->rs/p->R;D den=1-1.5*uu;c.Re=p->R*sqrt(1-uu)/(fabs(den)<1e-9?1e-9:den);
  if(p->mode==0){c.F=V(sin(p->yaw)*cos(p->pitch),sin(p->pitch),cos(p->yaw)*cos(p->pitch));V r=V(-cos(p->yaw),0,sin(p->yaw));c.Rr=r;c.U=cross(c.Rr,c.F);}
  else{ // look inward (-y), up = +z, yaw/pitch offsets
    V f(0,-1,0),r(1,0,0),up(0,0,1);r=V(-1,0,0);D cy=cos(p->yaw),sy=sin(p->yaw);V f2=f*cy+r*sy,r2=r*cy-f*sy;D cp=cos(p->pitch),sp=sin(p->pitch);c.F=f2*cp+up*sp;c.U=up*cp-f2*sp;c.Rr=r2;}
  D cR=cos(p->roll),sR=sin(p->roll);V R0=c.Rr,U0=c.U;c.Rr=R0*cR+U0*sR;c.U=U0*cR-R0*sR;
  c.k=p->proj==1?p->W/p->fov:p->W*.5/tan(p->fov*.5);POSE=p->pose;for(int i=0;i<4;i++)CO[i]=p->coin[i];}
extern "C" void render(const P*p,float*out){Ctx c;setup(p,c);int W=p->W,H=p->H;bool calm=p->rs/p->R<.5&&p->dash<=0&&p->mode==0;
  if(calm)c.lazy=true;
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){bool ok;V d=dir(c,x+.5,y+.5,ok);D o[4];shade(c,d,o);for(int k=0;k<4;k++)out[4*((size_t)y*W+x)+k]=o[k];}
  {D thr=p->mode==0?.26:.12;vector<float> q(out,out+(size_t)4*W*H);for(int y=0;y<H;y++)for(int x=0;x<W;x++){float mn=1e9,mxx=-1,am=9,aM=-1;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){int X=x+i,Y=y+j;if(X<0||Y<0||X>=W||Y>=H)continue;float*z=&q[4*((size_t)Y*W+X)];float l=z[0]+z[1]+z[2];mn=min(mn,l);mxx=max(mxx,l);am=min(am,z[3]);aM=max(aM,z[3]);}
     if(calm&&am>.99)continue;if((mxx-mn)<thr*(.25+mn)&&aM-am<.3)continue;D a[4]={0,0,0,0};static const D ox[4]={.375,.875,.125,.625},oy[4]={.125,.375,.625,.875};
     for(int s=0;s<4;s++){bool ok;V d=dir(c,x+ox[s],y+oy[s],ok);D o[4];shade(c,d,o);for(int k=0;k<4;k++)a[k]+=o[k]*.25;}for(int k=0;k<4;k++)out[4*((size_t)y*W+x)+k]=a[k];}}
  if(calm){int w=W/2+2,h=H/2+2;vector<float> s((size_t)3*w*h);vector<char> need((size_t)w*h,0);
    for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(out[4*((size_t)y*W+x)+3]>0){int i=x/2,j=y/2;need[j*w+i]=need[j*w+min(i+1,w-1)]=need[min(j+1,h-1)*w+i]=need[min(j+1,h-1)*w+min(i+1,w-1)]=1;}
    for(int j=0;j<h;j++)for(int i=0;i<w;i++)if(need[j*w+i]){bool ok;V d=dir(c,2*i,2*j,ok);D o[3];skydir(c,d,o);for(int k=0;k<3;k++)s[3*(j*w+i)+k]=o[k];} // node (i,j) sits at pixel coordinate (2i,2j)
    for(int y=0;y<H;y++)for(int x=0;x<W;x++){float*q=out+4*((size_t)y*W+x);if(q[3]<=0)continue;float X=(x+.5f)*.5f,Y=(y+.5f)*.5f;int i=X,j=Y;float a=X-i,b=Y-j;const float*u=&s[3*(j*w+i)],*v=u+3*w;for(int k=0;k<3;k++)q[k]+=q[3]*((u[k]*(1-a)+u[k+3]*a)*(1-b)+(v[k]*(1-a)+v[k+3]*a)*b);}}
  if(p->star>0){D sc=W/1920.;D sig=mx(.62*sc,.55);int nb=max(1,p->nblur);D ph1=skyP[NT-1];
    for(int i=0;i<NS;i++){const D*s=ST+5*i;if(nb>1&&s[3]*p->star<.004)continue;D bc[3];bool have=false;
      for(int b=0;b<nb;b++){V e=fromGal(c,V(s[0],s[1],s[2]),nb>1?p->dspin*((b+.5)/nb-.5):0);D hh=sqrt(e.x*e.x+e.z*e.z)+1e-12,ps=atan2(hh,e.y);
        for(int m=0;m<2;m++){D tg=m?2*PI-ps:ps;if(tg>ph1)continue;D al=q_inv(tg);if(al<0)continue;D sg=m?-1:1,sa=sin(al);V d(sg*sa*e.x/hh,cos(al),sg*sa*e.z/hh);
          D zf=dot(d,c.F),X,Y;if(p->proj==1){D t=acos(cl(zf,-1,1)),a=dot(d,c.Rr),q=dot(d,c.U),n=sqrt(a*a+q*q)+1e-12;X=W*.5+c.k*t*a/n;Y=H*.5-c.k*t*q/n;}else{if(zf<.05)continue;X=W*.5+c.k*dot(d,c.Rr)/zf;Y=H*.5-c.k*dot(d,c.U)/zf;}
          if(X<2||Y<2||X>W-3||Y>H-3)continue;float A=out[4*((size_t)(int)Y*W+(int)X)+3];if(A<.02)continue;
          D e2=1e-4,da=(q_inv(min(tg+e2,ph1))-q_inv(max(tg-e2,1e-9)))/(min(tg+e2,ph1)-max(tg-e2,1e-9));D mag=min(fabs(sa*da/(sin(ps)+1e-9)),40.);
          if(!have){bb(s[4]*c.g,bc);have=true;}D col[3]={bc[0],bc[1],bc[2]};if(!m)tintit(p->tint,ps,col);
          D f=s[3]*mag*p->star*A/(2*PI*sig*sig)*sc*sc/nb;if(f*(col[0]+col[1]+col[2])<2e-4)continue;int R=(int)(3*sig)+1;
          for(int jy=-R;jy<=R;jy++)for(int jx=-R;jx<=R;jx++){int px=(int)X+jx,py=(int)Y+jy;if(px<0||py<0||px>=W||py>=H)continue;D ex=px+.5-X,ey=py+.5-Y,w=f*exp(-(ex*ex+ey*ey)/(2*sig*sig));float*o=out+4*((size_t)py*W+px);for(int k=0;k<3;k++)o[k]+=w*col[k];}}}}}
}
extern "C" int project(const P*p,D*v,D*o){Ctx c;setup(p,c);V d;if(p->mode==0){d=nrm(V(v[0]-p->cx,v[1]-p->cy,v[2]-p->cz));}
  else{ // v = unit surface position in the un-rotated star frame (z = spin axis)
    D C=cos(p->rot),S=sin(p->rot);V w(v[0],v[1],v[2]);V q(w.x*C-w.y*S,w.x*S+w.y*C,w.z);D it=p->sptheta;V s(q.x,q.y*cos(it)-q.z*sin(it),q.y*sin(it)+q.z*cos(it));
    D ph=acos(cl(s.y,-1,1));if(ph>surP[0])return 0;int lo=0,hi=NT-1;while(hi-lo>1){int m=(lo+hi)/2;if(surP[m]>ph)lo=m;else hi=m;}D a=surA[lo]+(surA[hi]-surA[lo])*(surP[lo]-ph)/(surP[lo]-surP[hi]+1e-15);D h=sqrt(s.x*s.x+s.z*s.z)+1e-12;d=V(sin(a)*s.x/h,cos(a),sin(a)*s.z/h);}
  D zf=dot(d,c.F);if(zf<.02)return 0;o[0]=p->W*.5+c.k*dot(d,c.Rr)/zf;o[1]=p->H*.5-c.k*dot(d,c.U)/zf;o[2]=zf;return 1;}
// ---------- city by night with the ball above it (ordinary flat-space picture, for scale)
extern "C" void city(int W,int H,D cx,D cy,D cz,D yaw,D pitch,D fov,D bx,D by,D bz,D br,D bl,D t,float*out){ // km
  V F(sin(yaw)*cos(pitch),sin(pitch),cos(yaw)*cos(pitch)),Rr(cos(yaw),0,-sin(yaw)),U=cross(F,Rr);D k=W*.5/tan(fov*.5);V ro(cx,cy,cz),B(bx,by,bz);
  auto cityL=[&](D x,D z,D fp,D*o){D coast=z*.25+x*.9+6*(fbm(x*.07+3,z*.07,4,3)-.5)*4+13;D land=ss(0,.5,coast);
    D dn=exp(-(x*x+z*z)/(2*17*17))*1.0+.10+.35*exp(-((x-26)*(x-26)+(z-30)*(z-30))/120)+.3*exp(-((x-34)*(x-34)+(z+6)*(z+6))/90);dn*=.35+1.3*fbm(x*.33,z*.33,3,8);
    // rotated districts
    D an=floor(fbm(x*.09,z*.09,2,21)*7)*.37;D u=x*cos(an)+z*sin(an),v=-x*sin(an)+z*cos(an);
    auto ln=[&](D a,D per,D w){D q=fabs(a/per-floor(a/per+.5))*per;D e=mx(fp,w);return exp(-q*q/(2*e*e))*w/e;};
    D st=ln(u,.42,.018)+ln(v,.30,.018);D av=ln(u,2.1,.035)+ln(v,1.8,.035);D hw=0;for(int i=0;i<4;i++){D a=.5+i*.8;D q=fabs(x*cos(a)+z*sin(a)+2.2*sin(.13*(x*sin(a)-z*cos(a))+i)-6*(i-1.5));D e=mx(fp,.05);hw+=exp(-q*q/(2*e*e))*.05/e;}
    D tw=0;{D gs=.21;int i=floor(u/gs),j=floor(v/gs);D h=hs(i,j,77);D px=(i+.5)*gs-u,py=(j+.5)*gs-v,e=mx(fp,.022);if(h>.35)tw=(h-.35)*2.6*exp(-(px*px+py*py)/(2*e*e))*(.022*.022)/(e*e);}
    D warm=hs(floor(u/.21),floor(v/.21),5);
    D a=land*dn*2.6;o[0]=a*(.35*st+.6*av+1.7*hw+tw*3.6)+a*.035;o[1]=a*(.21*st+.38*av+1.05*hw+tw*(2.2+1.2*warm))+a*.022;o[2]=a*(.09*st+.17*av+.45*hw+tw*(1.0+2.6*warm))+a*.012;
    // ball's light on the ground
    V n(0,1,0),L=B-V(x,0,z);D r=len(L);D e=bl*br*br/(r*r)*mx(L.y/r,0)*.9;D alb=land*(.22+.05*fbm(x*2,z*2,3,2))+(1-land)*.02;o[0]+=e*alb*.52;o[1]+=e*alb*.73;o[2]+=e*alb;return land;};
  auto ball=[&](V n,D mu,D*o){D m=sn(n,6,5,17)+.6*sn(n,34,4,27);D L=bl*mx(.2,1+.9*m)*(.72+.28*ss(0,.5,mu));o[0]=L*.52;o[1]=L*.73;o[2]=L;};
  auto trace=[&](V o0,V d,D*o,int dep,auto&&self)->void{D tg=d.y<-1e-5?-o0.y/d.y:1e9;V q=o0-B;D b=dot(q,d),h=b*b-dot(q,q)+br*br;D ts=h>0?-b-sqrt(h):-1;
    D haze[3]={.020,.024,.040};
    if(ts>0&&ts<tg){V n=(o0+d*ts-B)*(1/br);ball(n,-dot(n,d),o);return;}
    if(tg<400){V p=o0+d*tg;D fp=tg/k*.55*pow(1/mx(-d.y,.03),.8);D land=cityL(p.x,p.z,fp,o);
      if(land<.99&&dep==0){D r[3];V rd(d.x,-d.y,d.z);rd=nrm(rd+V((vn(p.x*9,p.z*9,1)-.5)*.05,0,(vn(p.x*9,p.z*9,2)-.5)*.05));self(p+V(0,.001,0),rd,r,1,self);D F=.04+.6*pow(1-mx(-d.y,0),5);for(int c=0;c<3;c++)o[c]+=(1-land)*F*r[c];}
      D f=1-exp(-tg/95);for(int c=0;c<3;c++)o[c]=o[c]*(1-f)+haze[c]*f;return;}
    D g=exp(-mx(d.y,0)*9);for(int c=0;c<3;c++)o[c]=haze[c]*g+.0015;};
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){D a[3]={0,0,0};for(int s=0;s<4;s++){static const D ox[4]={.375,.875,.125,.625},oy[4]={.125,.375,.625,.875};V d=nrm(F+Rr*((x+ox[s]-W*.5)/k)+U*((H*.5-y-oy[s])/k));D o[3];trace(ro,d,o,0,trace);for(int c=0;c<3;c++)a[c]+=o[c]*.25;}
    float*q=out+4*((size_t)y*W+x);q[0]=a[0];q[1]=a[1];q[2]=a[2];q[3]=0;}
  // sky stars omitted: city sky
}
