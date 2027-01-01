// small CPU path tracer: glass, metals, coins with relief, glowing gas; built as a shared library
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <cstring>
using namespace std;
struct V{float x,y,z;V(float a=0,float b=0,float c=0):x(a),y(b),z(c){}};
static inline V operator+(V a,V b){return V(a.x+b.x,a.y+b.y,a.z+b.z);}static inline V operator-(V a,V b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V operator*(V a,float s){return V(a.x*s,a.y*s,a.z*s);}static inline V operator*(V a,V b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline V cross(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline V norm(V a){return a*(1/sqrtf(dot(a,a)+1e-20f));}static inline float mx(V a){return max(a.x,max(a.y,a.z));}
struct Rng{uint32_t s;float u(){s^=s<<13;s^=s>>17;s^=s<<5;return (s>>8)*(1.f/16777216.f);}};
static inline uint32_t hs(uint32_t a){a^=a>>16;a*=0x7feb352d;a^=a>>15;a*=0x846ca68b;a^=a>>16;return a?a:1;}
// prim: 28 floats: type,mat, c3, R9(rows=local axes in world), d3, col3, rough, extra..(5)  -> type 0 box,1 tube(annular cylinder, axis local z: d=rin,rout,halfh),2 sphere
struct P{float type,mat;float c[3];float R[9];float d[3];float col[3];float rough;float ex[7];};
// mats: 0 diffuse 1 metal 2 glass 3 coat(diffuse+gloss) 4 coin 5 copper winding 6 textured paper 7 floor-breadboard 8 wood 9 emissive
struct L{float c[3],u[3],v[3],e[3];float vis;};
struct G{float c[3],a[3],s1,s2;float e[3];}; // gaussian glow, axis a with sigma s1 along, s2 across
struct T{const float*d;int w,h,c;V at(float u,float v)const{u=u*w-.5f;v=v*h-.5f;int x=floorf(u),y=floorf(v);float fx=u-x,fy=v-y;auto g=[&](int i,int j){i=min(max(i,0),w-1);j=min(max(j,0),h-1);const float*p=d+(j*w+i)*c;return c>2?V(p[0],p[1],p[2]):V(p[0],p[1],0);};return (g(x,y)*(1-fx)+g(x+1,y)*fx)*(1-fy)+(g(x,y+1)*(1-fx)+g(x+1,y+1)*fx)*fy;}};
struct Hit{float t;V n;V l;const P*p;int face;};
static inline V loc(const P&p,V q){return V(p.R[0]*q.x+p.R[1]*q.y+p.R[2]*q.z,p.R[3]*q.x+p.R[4]*q.y+p.R[5]*q.z,p.R[6]*q.x+p.R[7]*q.y+p.R[8]*q.z);}
static inline V wld(const P&p,V q){return V(p.R[0]*q.x+p.R[3]*q.y+p.R[6]*q.z,p.R[1]*q.x+p.R[4]*q.y+p.R[7]*q.z,p.R[2]*q.x+p.R[5]*q.y+p.R[8]*q.z);}
static bool isect(const P&p,V o,V d,float tmax,Hit&h){
  V oc=o-V(p.c[0],p.c[1],p.c[2]);int ty=p.type;float br=ty==0?sqrtf(p.d[0]*p.d[0]+p.d[1]*p.d[1]+p.d[2]*p.d[2]):ty==1?sqrtf(p.d[1]*p.d[1]+p.d[2]*p.d[2]):p.d[0];
  float b=dot(oc,d),c=dot(oc,oc)-br*br,D=b*b-c;if(D<0)return false;D=sqrtf(D);if(-b+D<1e-4f||-b-D>tmax)return false;
  const float E=1e-4f;
  if(ty==2){float t=-b-D;if(t<E)t=-b+D;if(t<E||t>tmax)return false;h.t=t;h.n=norm(oc+d*t);h.l=h.n;h.p=&p;h.face=0;return true;}
  V a=loc(p,oc),r=loc(p,d);
  if(ty==0){float t0=-1e9,t1=1e9;int f0=0,f1=0;float A[3]={a.x,a.y,a.z},R[3]={r.x,r.y,r.z};
    for(int i=0;i<3;i++){if(fabsf(R[i])<1e-9f){if(fabsf(A[i])>p.d[i])return false;continue;}float iv=1/R[i],u=(-p.d[i]-A[i])*iv,w=(p.d[i]-A[i])*iv;int fu=i*2,fw=i*2+1;if(u>w){swap(u,w);swap(fu,fw);}if(u>t0){t0=u;f0=fu;}if(w<t1){t1=w;f1=fw;}}
    if(t0>t1)return false;float t=t0;int f=f0;if(t<E){t=t1;f=f1;}if(t<E||t>tmax)return false;V n(0,0,0);float s=(f&1)?1:-1;(f/2==0?n.x:f/2==1?n.y:n.z)=s;h.t=t;h.n=wld(p,n);h.l=a+r*t;h.p=&p;h.face=f;return true;}
  if(ty==3){float R=p.ex[0],ap=p.d[0],h0=sqrtf(R*R-ap*ap);float t0=-1e9,t1=1e9;int f0=0,f1=0;for(int k=0;k<2;k++){V q=a;q.z+=(k?h0:-h0);float b=dot(q,r),c=dot(q,q)-R*R,D=b*b-c;if(D<0)return false;D=sqrtf(D);if(-b-D>t0){t0=-b-D;f0=k;}if(-b+D<t1){t1=-b+D;f1=k;}}
    if(t0>t1)return false;float t=t0;int f=f0;if(t<E){t=t1;f=f1;}if(t<E||t>tmax)return false;V q=a+r*t;h.l=q;q.z+=(f?h0:-h0);h.t=t;h.n=wld(p,q*(1/R));h.p=&p;h.face=f;return true;}
  float best=tmax;int bf=-1;float ri=p.d[0],ro=p.d[1],hh=p.d[2];
  if(fabsf(r.z)>1e-8f)for(int s=-1;s<2;s+=2){float t=(s*hh-a.z)/r.z;if(t>E&&t<best){float x=a.x+r.x*t,y=a.y+r.y*t,q=x*x+y*y;if(q<=ro*ro&&q>=ri*ri){best=t;bf=s<0?0:1;}}}
  float A=r.x*r.x+r.y*r.y;if(A>1e-9f)for(int k=0;k<2;k++){float R=k?ri:ro;if(R<=0)continue;float B=a.x*r.x+a.y*r.y,C=a.x*a.x+a.y*a.y-R*R,Q=B*B-A*C;if(Q<0)continue;Q=sqrtf(Q);for(int s=-1;s<2;s+=2){float t=(-B+s*Q)/A;if(t>E&&t<best&&fabsf(a.z+r.z*t)<=hh){best=t;bf=2+k;}}}
  if(bf<0)return false;h.t=best;V q=a+r*best;h.l=q;V n=bf<2?V(0,0,bf?1:-1):bf==2?V(q.x/ro,q.y/ro,0):V(-q.x/ri,-q.y/ri,0);h.n=wld(p,n);h.p=&p;h.face=bf;return true;}
static float glow1(const G&g,V o,V d,float t1){V a(g.a[0],g.a[1],g.a[2]);V q=o-V(g.c[0],g.c[1],g.c[2]);float qa=dot(q,a),da=dot(d,a);V qp=q-a*qa,dp=d-a*da;float i1=1/(2*g.s1*g.s1),i2=1/(2*g.s2*g.s2);
  float A=da*da*i1+dot(dp,dp)*i2,B=qa*da*i1+dot(qp,dp)*i2,C=qa*qa*i1+dot(qp,qp)*i2;float m=C-B*B/A;if(m>14)return 0;float s=sqrtf(A);return expf(-m)*.886227f/s*(erff(s*t1+B/s)-erff(B/s));}
static void basis(V n,V&t,V&b){t=fabsf(n.x)>.5f?norm(cross(n,V(0,1,0))):norm(cross(n,V(1,0,0)));b=cross(n,t);}
struct BS{vector<float> x,y,z,r;};
static float CA[12];extern "C" void setca(const float*a){for(int i=0;i<12;i++)CA[i]=a[i];} // lens shadow xyr, spot xyr,I, char r
struct Scene{const BS*bs;const P*p;int np;const L*l;int nl;const G*g;int ng;T coinH,coinT,tex;float env[6];int mode;};
static inline int cull(const BS&b,int n,V o,V d,float tm,int*ix){float D[512];const float*X=b.x.data(),*Y=b.y.data(),*Z=b.z.data(),*R=b.r.data();
  #pragma GCC ivdep
  for(int i=0;i<n;i++){float a=o.x-X[i],e=o.y-Y[i],f=o.z-Z[i];float q=a*d.x+e*d.y+f*d.z,c=a*a+e*e+f*f-R[i],dd=q*q-c;float s=sqrtf(dd>0?dd:0);D[i]=(dd>0&&s-q>0&&-q-s<tm)?1.f:0.f;}
  int k=0;for(int i=0;i<n;i++)if(D[i]>0)ix[k++]=i;return k;}
static float h2(float x,float y){float s=sinf(x*127.1f+y*311.7f)*43758.5453f;return s-floorf(s);}
static bool floorHit(const Scene&S,V o,V d,float tm,float&t){if(d.y>=-1e-6f)return false;t=-o.y/d.y;return t>1e-4f&&t<tm;}
static bool occl(const Scene&S,const P*pp,const BS&bs,V o,V d,float tm){Hit h;int ix[512];int k=cull(bs,S.np,o,d,tm,ix);for(int j=0;j<k;j++)if(int i=ix[j];(int)pp[i].mat!=2&&isect(pp[i],o,d,tm,h))return true;return false;}
static V env(const Scene&S,V d){float u=d.y*.5f+.5f;return V(S.env[0],S.env[1],S.env[2])*(1-u)+V(S.env[3],S.env[4],S.env[5])*u;}
static float vn(float x,float y){float i=floorf(x),j=floorf(y),f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);return (h2(i,j)*(1-f)+h2(i+1,j)*f)*(1-g)+(h2(i,j+1)*(1-f)+h2(i+1,j+1)*f)*g;}
static V wood(float x,float z,float&ro){float w=vn(x*.05f+3,z*.35f)*2.2f+vn(x*.12f,z*1.3f)*.6f;float ring=.5f+.5f*sinf((z*.55f+w*2.2f)*2.4f);float fib=vn(x*.7f,z*34)*.6f+vn(x*2.2f,z*70)*.4f;float k=.35f+.4f*ring*.8f+.45f*(fib-.5f);k=max(k,.05f);float pl=floorf(z/14.f);k*=.85f+.3f*h2(pl,3);ro=.17f+.2f*fib;float gp=fabsf(z/14.f-pl);gp=min(gp,1-gp)*14;if(gp<.05f)k*=.25f;return V(.115f,.050f,.022f)*k;}
static V trace(const Scene&S,const P*pp,const BS&bs,V o,V d,Rng&r,V*alb,V*nor){
  V thr(1,1,1),L0(0,0,0);bool spec=true;bool first=true;
  for(int b=0;b<9;b++){
    Hit h;h.t=1e9;h.p=0;Hit q;int ix[512];int nk=cull(bs,S.np,o,d,1e9,ix);for(int j=0;j<nk;j++)if(int i=ix[j];isect(pp[i],o,d,h.t,q))h=q;
    float tf;bool fl=S.mode>=0&&floorHit(S,o,d,h.t,tf);if(fl){h.t=tf;h.p=0;h.n=V(0,1,0);}
    int li=-1;float lt=h.t;if(spec)for(int i=0;i<S.nl;i++){const ::L&l=S.l[i];if(b==0&&!l.vis)continue;V u(l.u[0],l.u[1],l.u[2]),v(l.v[0],l.v[1],l.v[2]),n=cross(u,v);float dn=dot(d,n);if(fabsf(dn)<1e-9f)continue;V c=V(l.c[0],l.c[1],l.c[2])-o;float t=dot(c,n)/dn;if(t<1e-3f||t>lt)continue;V x=d*t-c;float a=dot(x,u)/dot(u,u),e=dot(x,v)/dot(v,v);if(fabsf(a)>1||fabsf(e)>1)continue;lt=t;li=i;}
    for(int i=0;i<S.ng;i++){float e=glow1(S.g[i],o,d,min(li>=0?lt:h.t,400.f));if(e>0)L0=L0+thr*V(S.g[i].e[0],S.g[i].e[1],S.g[i].e[2])*e;}
    if(li>=0){V e(S.l[li].e[0],S.l[li].e[1],S.l[li].e[2]);V u(S.l[li].u[0],S.l[li].u[1],S.l[li].u[2]);L0=L0+thr*e;if(first){*alb=V(1,1,1);*nor=V(0,0,0);}return L0;}
    if(!h.p&&!fl){L0=L0+thr*env(S,d);if(first){*alb=V(.0,.0,.0);*nor=V(0,0,0);}return L0;}
    V x=o+d*h.t,n=h.n;int m;V col;float ro;float spk=.04f;
    if(fl){ if(S.mode==9){m=3;float z=x.z/2.7f,pl=floorf(z),g=fabsf(z-pl-.5f);float off=h2(pl,7)*90,seg=floorf((x.x+off)/90.f);float fib=vn(x.x*.25f+pl*13,x.z*9)*.6f+vn(x.x*.9f,x.z*24)*.4f;float k=.62f+.5f*(h2(pl,seg)-.5f)+.35f*(fib-.5f);col=V(.50f,.27f,.105f)*k;if(g>.475f)col=col*.45f;ro=.10f+.05f*fib;spk=.045f;n=norm(V((vn(x.x*.2f,x.z*1.3f)-.5f)*.012f,1,(vn(x.x*.2f+5,x.z*1.3f)-.5f)*.02f));
        if(fabsf(x.z)>53){float e=fabsf(x.z)-53;col=e<24?V(.012f,.012f,.014f):V(.05f,.032f,.02f);ro=.35f;}}
      else if(S.mode==8){m=3;col=wood(x.x,x.z,ro);float e=.02f;n=norm(V((vn(x.x*1.1f,x.z*50)-.5f)*e*1.5f,1,(vn(x.x*1.1f+9,x.z*50)-.5f)*e*3));if(CA[2]>0){col=col*2.6f;ro=.42f;spk=.025f;float dx=x.x-CA[3],dz=x.z-CA[4],q=sqrtf(dx*dx+dz*dz)*(1+.35f*(vn(x.x*7,x.z*7)-.5f)),cr=CA[7];float ch=cr>0?1/(1+expf((q-cr)/(.18f*cr+.01f))):0;col=col*(1-.96f*ch);if(cr>0){float b=expf(-(q-cr)*(q-cr)/(.5f*cr*cr));col=col*(1-.5f*b*V(.5f,.8f,1.f).x);}float w=expf(-(dx*dx+dz*dz)/(2*CA[5]*CA[5]));L0=L0+thr*V(1.f,.80f,.50f)*(CA[6]*w*(.25f+.75f*(1-ch)));}}
      else if(S.mode==7){m=3;float q=vn(x.x*.35f,x.z*.35f)*.6f+vn(x.x*1.7f,x.z*1.7f)*.4f;col=V(.030f,.032f,.038f)*(.6f+.8f*q);ro=.16f+.10f*q;n=norm(V((vn(x.x*6,x.z*6)-.5f)*.012f,1,(vn(x.x*6+9,x.z*6)-.5f)*.012f));}
      else {m=3;col=V(.035f,.037f,.042f);ro=.32f;float gx=x.x/2.5f,gz=x.z/2.5f;float fx=(gx-floorf(gx)-.5f)*2.5f,fz=(gz-floorf(gz)-.5f)*2.5f,rr=sqrtf(fx*fx+fz*fz);if(rr<.33f){col=V(.002f,.002f,.002f);ro=.9f;spk=.0f;}else if(rr<.42f){n=norm(V(-fx*1.6f,1,-fz*1.6f));}else{n=norm(V((vn(x.x*30,x.z*3)-.5f)*.05f,1,(vn(x.x*30+7,x.z*3)-.5f)*.03f));}}
    } else {const P&p=*h.p;m=p.mat;col=V(p.col[0],p.col[1],p.col[2]);ro=p.rough;
      if(m==4){ // coin
        if(h.face<2){float u=h.l.x/p.d[1]*.5f+.5f,v=.5f-h.l.y/p.d[1]*.5f;if(h.face==0)u=1-u;const T&t=h.face?S.coinH:S.coinT;const float e=1.f/t.w*1.5f;V c0=t.at(u,v);float dx=t.at(u+e,v).x-t.at(u-e,v).x,dy=t.at(u,v+e).x-t.at(u,v-e).x;float k=p.ex[0];V nl(-dx*k*(h.face?1:-1),dy*k,h.face?1:-1);n=norm(wld(p,norm(nl)));col=col*(.55f+.45f*c0.y);ro=ro+.25f*(1-c0.y);}
        else {float a=atan2f(h.l.y,h.l.x);float w=sinf(a*120)*.45f*(fabsf(h.l.z)<p.d[2]*.8f);V nl(cosf(a)-sinf(a)*w,sinf(a)+cosf(a)*w,0);n=norm(wld(p,nl));}
        m=1;}
      else if(m==5){V nl;float k=p.ex[0];if(h.face<2){float rr=sqrtf(h.l.x*h.l.x+h.l.y*h.l.y);float w=(rr/k-floorf(rr/k))*2-1;w*=.92f;nl=V(h.l.x/rr*w,h.l.y/rr*w,(h.face?1:-1)*sqrtf(1-w*w));col=col*(1-.75f*powf(fabsf(w),6));}else{float w=((h.l.z+50)/k-floorf((h.l.z+50)/k))*2-1;w*=.92f;float rr=sqrtf(h.l.x*h.l.x+h.l.y*h.l.y),s=h.face==2?1:-1,c=sqrtf(1-w*w);nl=V(h.l.x/rr*s*c,h.l.y/rr*s*c,w);col=col*(1-.75f*powf(fabsf(w),6));}n=norm(wld(p,nl));m=1;}
      else if(m==6){if(h.face==3){float u=h.l.x/p.d[0]*.5f+.5f,v=h.l.z/p.d[2]*.5f+.5f;col=S.tex.at(p.ex[0]+u*p.ex[1],v);float a=vn(h.l.x*9,h.l.z*9)-.5f,c=vn(h.l.x*9+5,h.l.z*9)-.5f;n=norm(V(a*.10f,1,c*.10f)+(n-V(0,1,0)));}else col=V(.7f,.66f,.58f);m=0;}
      else if(m==10){V q=loc(p,n);float a=vn(q.x*3+q.z*2+9,q.y*3+5),b2=vn(q.x*6+a*3,q.z*6+q.y*4);float f=.5f+.5f*sinf(9*(q.x*.6f+q.y*.4f)+7*a+3*b2);col=V(.012f,.03f,.10f)*(1-f)+V(.03f,.20f,.42f)*f*f;V hl[3]={norm(V(.18f,.97f,.10f)),norm(V(-.18f,.97f,.10f)),norm(V(0,.93f,-.38f))};for(int k=0;k<3;k++){float dd=dot(q,hl[k]);if(dd>.9935f){col=V(.001f,.001f,.001f);spk=.004f;}}ro=.05f;m=3;}
      else if(m==9){L0=L0+thr*col;return L0;}}
    if(first){*nor=n;*alb=m==2?V(1,1,1):m==3?col+V(spk,spk,spk):col;if(m!=2)first=false;}
    if(m==2){float c=dot(d,h.n);bool in=c>0;V nn=in?h.n*-1.f:h.n;c=fabsf(c);float et=in?1.434f:1/1.434f;float k=1-et*et*(1-c*c);float F=1;V tdir;if(k>0){float ct=sqrtf(k);tdir=d*et+nn*(et*c-ct);float a=in?1.434f:1.f,bb=in?1.f:1.434f;float rs=(a*c-bb*ct)/(a*c+bb*ct),rp=(a*ct-bb*c)/(a*ct+bb*c);F=.5f*(rs*rs+rp*rp);}
      if(r.u()<F)d=d+nn*(2*c);else d=tdir;d=norm(d);o=x+d*1e-4f;if(in)thr=thr*V(expf(-h.t*.010f),expf(-h.t*.004f),expf(-h.t*.007f));spec=true;continue;}
    first=false;if(dot(n,d)>0){n=n-d*(1.05f*dot(n,d));n=norm(n);}
    bool sp=false;float pr=1;
    if(m==1){sp=true;}
    else if(m==3){float c=max(0.f,-dot(n,d));float F=spk+(1-spk)*powf(1-c,5)*(1-ro*.8f)*(spk>0);float ps=min(.85f,max(.25f,F*4));if(spk<=0)ps=0;if(r.u()<ps){sp=true;pr=F/ps;}else pr=(1-F)/(1-ps);}
    thr=thr*pr;
    if(sp){float a=ro*ro;float u1=r.u(),u2=r.u()*6.2831853f;float ct=sqrtf((1-u1)/(1+(a*a-1)*u1)),st=sqrtf(max(0.f,1-ct*ct));V t,bt;basis(n,t,bt);V hh=norm(t*(st*cosf(u2))+bt*(st*sinf(u2))+n*ct);V nd=d-hh*(2*dot(d,hh));if(dot(nd,h.n)<=0&&!fl){nd=nd-h.n*(2*dot(nd,h.n));}if(nd.y<=0&&fl)nd.y=-nd.y+.001f;nd=norm(nd);
      if(m==1){float c=max(0.f,dot(nd,hh));float f5=powf(1-c,5);thr=thr*(col+(V(1,1,1)-col)*f5);}
      d=nd;o=x+h.n*2e-4f;spec=true;}
    else{thr=thr*col;V on=x+h.n*2e-4f;
      // one light sample
      if(S.nl){int i=min(S.nl-1,(int)(r.u()*S.nl));const ::L&l=S.l[i];V u(l.u[0],l.u[1],l.u[2]),v(l.v[0],l.v[1],l.v[2]);V y=V(l.c[0],l.c[1],l.c[2])+u*(2*r.u()-1)+v*(2*r.u()-1);V w=y-on;float D2=dot(w,w),D=sqrtf(D2);w=w*(1/D);float cn=dot(w,n);V ln=cross(u,v);float ar=4*sqrtf(dot(ln,ln));float cl=fabsf(dot(w,norm(ln)));float lk=1;if(CA[2]>0&&i==0&&fl){float dx=x.x-CA[0],dz=(x.z-CA[1])*CA[8],q=sqrtf(dx*dx+dz*dz)/CA[2];lk=q<1?.10f:1.f;}if(cn>0&&!occl(S,pp,bs,on,w,D-1e-3f))L0=L0+thr*V(l.e[0],l.e[1],l.e[2])*(lk*cn*cl*ar/D2*.3183099f*S.nl);}
      // glow as point light
      for(int i=0;i<S.ng;i++)if(S.g[i].s1<3){const G&g=S.g[i];V w=V(g.c[0],g.c[1],g.c[2])-on;float D2=dot(w,w)+.2f;float D=sqrtf(D2);w=w*(1/D);float cn=dot(w,n);if(cn>0){float pw=g.s2*g.s2*g.s1*15.75f;L0=L0+thr*V(g.e[0],g.e[1],g.e[2])*(cn*pw/D2*.3183f);}}
      float u1=r.u(),u2=r.u()*6.2831853f,s=sqrtf(u1);V t,bt;basis(n,t,bt);d=norm(t*(s*cosf(u2))+bt*(s*sinf(u2))+n*sqrtf(1-u1));if(dot(d,h.n)<=0){d=d-h.n*(2*dot(d,h.n));}o=on;spec=false;}
    if(b>2){float q=min(.95f,mx(thr));if(r.u()>q)break;thr=thr*(1/q);}
  }
  return L0;}
extern "C" void render(int W,int H,int y0,int y1,int spp,int seed,const float*cam,const P*prims,int np,int nsub,const L*l,int nl,const G*g,int ng,const float*ch,const float*ct,int cw,const float*tx,int tw,int th,const float*en,int mode,float*out,float*alb,float*nor){
  Scene S;S.p=prims;S.np=np;S.l=l;S.nl=nl;S.g=g;S.ng=ng;S.coinH={ch,cw,cw,2};S.coinT={ct,cw,cw,2};S.tex={tx,tw,th,3};memcpy(S.env,en,24);S.mode=mode;
  vector<BS> B(nsub);for(int k=0;k<nsub;k++)for(int i=0;i<np;i++){const P&p=prims[(size_t)np*k+i];int ty=p.type;float br=ty==0?p.d[0]*p.d[0]+p.d[1]*p.d[1]+p.d[2]*p.d[2]:ty==1?p.d[1]*p.d[1]+p.d[2]*p.d[2]:p.d[0]*p.d[0];B[k].x.push_back(p.c[0]);B[k].y.push_back(p.c[1]);B[k].z.push_back(p.c[2]);B[k].r.push_back(br*1.0002f);}
  V p(cam[0],cam[1],cam[2]),R(cam[3],cam[4],cam[5]),U(cam[6],cam[7],cam[8]),F(cam[9],cam[10],cam[11]);float fl=cam[12],foc=cam[13],ap=cam[14],clampv=cam[15];
  for(int y=y0;y<y1;y++)for(int x=0;x<W;x++){V a(0,0,0),al(0,0,0),no(0,0,0);uint32_t bh=hs(x*73856093u^y*19349663u^seed*83492791u);
    for(int s=0;s<spp;s++){Rng r{hs(bh+s*2654435761u)};r.u();float jx=((s*.7549f+ (bh&1023)/1024.f)),jy=(s*.5698f+((bh>>10)&1023)/1024.f);jx-=floorf(jx);jy-=floorf(jy);
      float sx=(x+jx-W*.5f)/(H*.5f),sy=(H*.5f-y-jy)/(H*.5f);V d=R*(sx/fl)+U*(sy/fl)+F;V o=p;if(ap>0){float rr=ap*sqrtf(r.u()),th=r.u()*6.2831853f;V fp=p+d*foc;o=p+R*(rr*cosf(th))+U*(rr*sinf(th));d=fp-o;}d=norm(d);
      V A(0,0,0),N(0,0,0);V c=trace(S,prims+(size_t)np*(s%nsub),B[s%nsub],o,d,r,&A,&N);float mm=mx(c);if(mm>clampv)c=c*(clampv/mm);a=a+c;al=al+A;no=no+N;}
    float k=1.f/spp;int i=(y*W+x)*3;out[i]=a.x*k;out[i+1]=a.y*k;out[i+2]=a.z*k;alb[i]=al.x*k;alb[i+1]=al.y*k;alb[i+2]=al.z*k;nor[i]=no.x*k;nor[i+1]=no.y*k;nor[i+2]=no.z*k;}}
