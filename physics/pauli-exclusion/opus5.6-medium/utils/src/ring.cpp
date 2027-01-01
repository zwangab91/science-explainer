#include <cmath>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <omp.h>
using namespace std;
struct V{float x,y,z;};
static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};}
static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
static inline V operator*(V a,float s){return{a.x*s,a.y*s,a.z*s};}
static inline V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V nrm(V a){return a*(1/sqrtf(dot(a,a)));}
static inline V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static inline float ss(float a,float b,float x){x=min(max((x-a)/(b-a),0.f),1.f);return x*x*(3-2*x);}
struct Rng{uint32_t s;float operator()(){s^=s<<13;s^=s>>17;s^=s<<5;return (s>>8)*5.9604645e-8f;}};
// ring: mm. inner 8.4 outer 10.2 height 5
const float RM=9.3f,HT=.9f,HZ=2.4f,RC=.78f;
static inline float sd(V p){float q=sqrtf(p.x*p.x+p.y*p.y)-RM,z=p.z-HZ;
  float bul=q>0?.35f*(1-z*z/(HZ*HZ)):0.12f*(1-z*z/(HZ*HZ));bul=max(bul,0.f);
  float a=fabsf(q)-(HT-.3f+bul)+RC,b=fabsf(z)-HZ+RC;float A=max(a,0.f),B=max(b,0.f);
  return sqrtf(A*A+B*B)+min(max(a,b),0.f)-RC;}
static V gradn(V p){float e=.002f;float r=sqrtf(p.x*p.x+p.y*p.y)+1e-9f;V a{r,0,p.z};
  float dr=sd({r+e,0,p.z})-sd({r-e,0,p.z}),dz=sd({r,0,p.z+e})-sd({r,0,p.z-e});float l=1/sqrtf(dr*dr+dz*dz+1e-20f);dr*=l;dz*=l;return{dr*p.x/r,dr*p.y/r,dz};}
static bool hit(V o,V d,float&t){// slab z in 0..2HZ, cyl r<10.7
  float t0=0,t1=1e9;float iz=1/(fabsf(d.z)<1e-7f?1e-7f:d.z);float a=(-.001f-o.z)*iz,b=(2*HZ+.01f-o.z)*iz;if(a>b)swap(a,b);t0=max(t0,a);t1=min(t1,b);
  float R=10.7f,A=d.x*d.x+d.y*d.y+1e-12f,B=o.x*d.x+o.y*d.y,C=o.x*o.x+o.y*o.y-R*R,D=B*B-A*C;if(D<0)return false;D=sqrtf(D);t0=max(t0,(-B-D)/A);t1=min(t1,(-B+D)/A);
  if(t0>=t1)return false;t=t0;for(int i=0;i<64;i++){float s=sd(o+d*t);if(s<.0016f)return true;t+=max(s,.006f);if(t>t1)return false;}return true;}
static float box(V d,V c,V u,V v,float su,float sv,float soft){float k=dot(d,c);if(k<=.02f)return 0;float a=fabsf(dot(d,u)/k),b=fabsf(dot(d,v)/k);return ss(su+soft,su-soft,a)*ss(sv+soft,sv-soft,b);}
static V KEY=nrm({-.62f,.50f,.60f});
struct Bx{V c,u,v;};static Bx mk(V c){c=nrm(c);V u=nrm(cross(c,{0,0,1}));return{c,u,cross(u,c)};}
static Bx B1=mk({-.8f,.55f,.75f}),B2=mk({.95f,.45f,.42f}),B3=mk({.1f,-.75f,1.1f});
static V env(V d,bool key){
  V e=V{.030f,.034f,.046f}*(1+1.0f*d.z)+V{.60f,.50f,.38f}*ss(.05f,.95f,d.z)*(.35f+.65f*ss(-.6f,.8f,-.7f*d.x+.5f*d.y));
  e=e+V{5.2f,4.9f,4.5f}*box(d,B1.c,B1.u,B1.v,.55f,.20f,.10f);
  e=e+V{1.5f,2.1f,3.1f}*box(d,B2.c,B2.u,B2.v,.13f,.75f,.07f);
  e=e+V{.75f,.66f,.55f}*box(d,B3.c,B3.u,B3.v,.8f,.16f,.12f);
  if(key){float k=dot(d,KEY);e=e+V{60,54,46}*ss(.9985f,.9994f,k);}
  return e;}
static inline float p5(float x){float y=x*x;return y*y*x;}
static const V G0{1.0f,.70f,.27f};
static V goldF(float c){float f=p5(1-min(max(c,0.f),1.f));return G0+(V{1,1,1}-G0)*f;}
static vector<V> irr;const int M=512;const float EX=42;
static float hashf(int x,int y){uint32_t h=x*374761393u+y*668265263u;h=(h^(h>>13))*1274126177u;return((h^(h>>16))&0xffffff)/16777215.f;}
static float vn(float x,float y){int i=floorf(x),j=floorf(y);float a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return (hashf(i,j)*(1-a)+hashf(i+1,j)*a)*(1-b)+(hashf(i,j+1)*(1-a)+hashf(i+1,j+1)*a)*b;}
static float fbm(float x,float y){float s=0,a=.5f;for(int i=0;i<5;i++){s+=a*vn(x,y);x=x*2.03f+17;y=y*2.03f+5;a*=.5f;}return s;}
static void mktex();
extern "C" void init(int nd,long np){
  irr.assign(M*M,{0,0,0});mktex();
  #pragma omp parallel for schedule(dynamic)
  for(int j=0;j<M;j+=2){Rng r{(uint32_t)(j*7919+13)};for(int k=0;k<9;k++)r();for(int i=0;i<M;i+=2){V o{(i+1.f)/M*2*EX-EX,(j+1.f)/M*2*EX-EX,.001f};V s{0,0,0};
    if(sd({o.x,o.y,.02f})>0)for(int n=0;n<nd;n++){float u=(n+r())/nd,ph=6.2831853f*r(),q=sqrtf(u);V d{q*cosf(ph),q*sinf(ph),sqrtf(1-u)};V w{1,1,1};V p=o;bool ok=false;
      for(int b=0;b<4;b++){float t;if(!hit(p,d,t)){ok=d.z>0;break;}p=p+d*t;V nn=gradn(p);w=w*goldF(-dot(d,nn));d=d-nn*(2*dot(d,nn));p=p+nn*.02f;}
      if(ok){V e=env(d,false);s=s+w*e;}}
    s=s*(1.f/nd);for(int a=0;a<2;a++)for(int b=0;b<2;b++)irr[(j+a)*M+i+b]=s;}}
  // key photons
  int T=omp_get_max_threads();vector<vector<V>> pm(T,vector<V>(M*M,V{0,0,0}));
  V u=nrm(cross(KEY,{0,0,1})),v=cross(u,KEY);const float DR=26;
  #pragma omp parallel for
  for(int th=0;th<T;th++){Rng r{(uint32_t)(th*104729+7)};for(int k=0;k<9;k++)r();auto&P=pm[th];for(long n=0;n<np/T;n++){
     float rr=DR*sqrtf(r()),ph=6.2831853f*r();V p=KEY*60+u*(rr*cosf(ph))+v*(rr*sinf(ph));float a=.035f*sqrtf(r()),b=6.2831853f*r();V d=nrm(KEY*-1.f+u*(a*cosf(b))+v*(a*sinf(b)));V w{1,1,1};
     for(int b2=0;b2<6;b2++){float t;if(hit(p,d,t)){p=p+d*t;V nn=gradn(p);w=w*goldF(-dot(d,nn));d=d-nn*(2*dot(d,nn));p=p+nn*.02f;continue;}
        if(d.z<0){float t2=-p.z/d.z;V q=p+d*t2;int i=(q.x+EX)/(2*EX)*M,j=(q.y+EX)/(2*EX)*M;if(i>=0&&j>=0&&i<M&&j<M)P[j*M+i]=P[j*M+i]+w;}break;}}}
  float cell=(2*EX/M);double per=M_PI*DR*DR/(double)(np/T*T);float g=per/(cell*cell)*.62f;// key normal irradiance
  vector<V> K(M*M);for(int i=0;i<M*M;i++){V s{0,0,0};for(auto&P:pm)s=s+P[i];K[i]=s*g;}
  // outside the photon disc: plain key
  #pragma omp parallel for
  for(int j=0;j<M;j++)for(int i=0;i<M;i++){float x=(i+.5f)*cell-EX,y=(j+.5f)*cell-EX;V q{x,y,0};float a=dot(q,u),b=dot(q,v);float f=ss(22,25,sqrtf(a*a+b*b));
    // blur 3x3
    V s{0,0,0};float ws=0;for(int dy=-1;dy<=1;dy++)for(int dx=-1;dx<=1;dx++){int I=min(max(i+dx,0),M-1),J=min(max(j+dy,0),M-1);float w=(dx?1:2)*(dy?1:2);s=s+K[J*M+I]*w;ws+=w;}s=s*(1/ws);
    float c=.62f*KEY.z;s=s*(1-f)+V{c,c,c}*f;irr[j*M+i]=irr[j*M+i]+s*V{3.4f,3.0f,2.5f};}
}
static V irrat(float x,float y){float a=(x+EX)/(2*EX)*M-.5f,b=(y+EX)/(2*EX)*M-.5f;a=min(max(a,0.f),M-1.01f);b=min(max(b,0.f),M-1.01f);int i=a,j=b;a-=i;b-=j;return (irr[j*M+i]*(1-a)+irr[j*M+i+1]*a)*(1-b)+(irr[j*M+M+i]*(1-a)+irr[j*M+M+i+1]*a)*b;}
// S: ring scale; glow: table light from the ring (rgb via gl), em: ring self emission; on: ring present
static V table(V p,V d,Rng&r,float S,float glow,V gc,int depth,bool on,V em);
static V shade(V o,V d,Rng&r,float S,float glow,V gc,int depth,bool on,V em){
  V w{1,1,1},add{0,0,0};V O=o*(1/S);// work in ring units
  for(int b=0;b<5;b++){float t;bool h=on&&hit(O,d,t);
    if(!h){ if(d.z<-1e-4f){float t2=-O.z/d.z;V p=O+d*t2;if(depth>0)return add+w*V{.012f,.013f,.017f};return add+w*table(p*S,d,r,S,glow,gc,depth,on,em);}
       return add+w*env(d,true);}
    O=O+d*t;V n=gradn(O);
    // hairline scratches along the circumference and faint random ones
    float an=atan2f(O.y,O.x);float sc=(vn(O.z*38+3,an*3)-.5f)*.022f+(vn(an*220+O.z*60,O.z*25-an*90)-.5f)*.012f;
    n=nrm(n+V{0,0,1}*sc+V{(r()-.5f)*.011f,(r()-.5f)*.011f,(r()-.5f)*.011f});
    add=add+w*em*(.35f+.65f*max(-dot(d,n),0.f));
    w=w*goldF(-dot(d,n));float k=dot(d,n);if(k<0)d=d-n*(2*k);O=O+n*.02f;}
  return add;}
const int TN=2800;const float TX=70;static vector<float> tex;
static void mktex(){tex.resize((size_t)TN*TN*3);
  #pragma omp parallel for
  for(int j=0;j<TN;j++)for(int i=0;i<TN;i++){float x=(i+.5f)/TN*2*TX-TX,y=(j+.5f)/TN*2*TX-TX;
  float n1=fbm(x*.55f+40,y*.55f+9),n2=fbm(x*5+3,y*5+70),n3=vn(x*12,y*12);float vein=fabsf(fbm(x*.16f+11,y*.16f+31)-.47f);vein=ss(.012f,.0f,vein)*.5f*n1;
  float*o=&tex[((size_t)j*TN+i)*3];o[0]=n2;o[1]=n3;o[2]=.010f+.022f*n1*n2+.008f*n3*n2+vein*.05f;}}
static inline void texat(float x,float y,float*o){float a=(x+TX)/(2*TX)*TN-.5f,b=(y+TX)/(2*TX)*TN-.5f;a=min(max(a,0.f),TN-1.01f);b=min(max(b,0.f),TN-1.01f);int i=a,j=b;a-=i;b-=j;i=min(i,TN-2);j=min(j,TN-2);const float*p=&tex[((size_t)j*TN+i)*3],*q=p+TN*3;for(int k=0;k<3;k++)o[k]=(p[k]*(1-a)+p[k+3]*a)*(1-b)+(q[k]*(1-a)+q[k+3]*a)*b;}
static V table(V p,V d,Rng&r,float S,float glow,V gc,int depth,bool on,V em){
  float R=sqrtf(p.x*p.x+p.y*p.y);
  float tx[3];texat(p.x,p.y,tx);float n2=tx[0],n3=tx[1],al=tx[2];V alb{al*.86f,al,al*1.2f};
  V E=on?irrat(p.x/S,p.y/S):irrat(36,-36);
  float h=max(2.4f*S,.25f);float dd=R*R+h*h;E=E+gc*(glow*h/(dd*sqrtf(dd))*12);
  V c=alb*E*1.f;float vig=1/(1+R*R/5200.f);c=c*vig;
  float cs=-d.z;float F=.035f+.965f*p5(1-cs);F*=.85f;
  if(F>.004f){float ro=.028f+.06f*n2*n2;V n=nrm({(r()+r()-1)*ro+(n3-.5f)*.012f,(r()+r()-1)*ro+(n2-.5f)*.03f,1});V q=d-n*(2*dot(d,n));if(q.z<.01f)q.z=.01f;q=nrm(q);
    V L=shade(p+V{0,0,.002f}*S,q,r,S,glow,gc,1,on,em);L.x=min(L.x,14.f);L.y=min(L.y,14.f);L.z=min(L.z,14.f);c=c+L*(F*vig);}
  return c;}
extern "C" void ring(float*out,int W,int H,const float*cam,const float*tgt,float fov,float focus,float ap,float S,int on,float glow,const float*gc,const float*em,int spp,int seed){
  V C{cam[0],cam[1],cam[2]},T{tgt[0],tgt[1],tgt[2]};V f=nrm(T-C),u=nrm(cross(f,{0,0,1})),v=cross(u,f);float k=tanf(fov*.5f*M_PI/180);
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<H;y++){for(int x=0;x<W;x++){Rng r{(uint32_t)((y*W+x)*2654435761u+seed*977u+1)};r();r();r();V s{0,0,0};float j0=r(),j1=r(),l0=r(),l1=r();
    for(int n=0;n<spp;n++){float a=j0+n*.7548777f,b=j1+n*.5698403f;a-=floorf(a);b-=floorf(b);float c=l0+(n+.5f)/spp,e=l1+n*.6180340f;c-=floorf(c);e-=floorf(e);
      float px=(2*(x+a)/W-1)*k,py=(1-2*(y+b)/H)*k*H/W;V d=f+u*px+v*py;V P=C+d*focus;float q=ap*sqrtf(c),ph=6.2831853f*e;V o=C+u*(q*cosf(ph))+v*(q*sinf(ph));d=nrm(P-o);
      V L=shade(o,d,r,S,glow,V{gc[0],gc[1],gc[2]},0,on,V{em[0],em[1],em[2]});float m=max(L.x,max(L.y,L.z));if(m>40)L=L*(40/m);s=s+L;}
    float*o=out+3*(y*W+x);o[0]=s.x/spp;o[1]=s.y/spp;o[2]=s.z/spp;}}}
