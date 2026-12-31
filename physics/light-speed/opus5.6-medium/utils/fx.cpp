// g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC
#include <cmath>
#include <cstdint>
#include <algorithm>
#include <vector>
#include <cstring>
using namespace std;
struct V{float x,y,z;V(float a=0,float b=0,float c=0):x(a),y(b),z(c){}};
static inline V operator+(V a,V b){return V(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V operator-(V a,V b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V operator*(V a,float s){return V(a.x*s,a.y*s,a.z*s);}
static inline V operator*(V a,V b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V norm(V a){return a*(1/sqrtf(dot(a,a)));}
static inline float clampf(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float ss(float a,float b,float x){x=clampf((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline uint32_t hs(uint32_t x){x^=x>>16;x*=0x7feb352d;x^=x>>15;x*=0x846ca68b;x^=x>>16;return x;}
static inline float h3(int a,int b,int c){return (hs(a*73856093u^hs(b*19349663u^hs(c*83492791u+17u)))&0xffffff)/16777216.f;}
extern "C"{
// blackbody LUT: log10 T from 2 to 9, n entries rgb (absolute, rel. units)
static const float*LUT;static int LN;
void setlut(const float*l,int n){LUT=l;LN=n;}
static inline V bb(double T){double u=(log10(T)-2)/7*(LN-1);if(u<0)return V();if(u>LN-2)u=LN-2;int i=(int)u;float f=u-i;const float*p=LUT+3*i;return V(p[0]+(p[3]-p[0])*f,p[1]+(p[4]-p[1])*f,p[2]+(p[5]-p[2])*f);}
static inline float lum(V c){return .2126f*c.x+.7152f*c.y+.0722f*c.z;}
// stars: dir(3),T,flux.  omb = 1-beta (double, keeps precision)
void stars(float*img,int W,int H,const float*s,int n,double omb,double k,const float*fw,const float*rt,const float*up,const float*mv,float f,float E,float pw,float sat){
  double b=1-omb,g=1/sqrt(omb*(2-omb));
  V F(fw[0],fw[1],fw[2]),R(rt[0],rt[1],rt[2]),U(up[0],up[1],up[2]),M(mv[0],mv[1],mv[2]);
  for(int i=0;i<n;i++){const float*q=s+5*i;V d(q[0],q[1],q[2]);double c=dot(d,M);
    double den=1+b*c;double D=g*den; // doppler factor from world angle
    // d' = [d + ((g-1)c+g b) M]/(g(1+b c))
    double a=((g-1)*c+g*b)/(g*den),e=1/(g*den);
    V o(d.x*e+M.x*a,d.y*e+M.y*a,d.z*e+M.z*a);
    float z=dot(o,F);if(z<.05f)continue;float x=W*.5f+f*dot(o,R)/z,y=H*.5f-f*dot(o,U)/z;
    if(x<-20||y<-20||x>W+20||y>H+20)continue;
    double De=pow(D,k);V c0=bb(q[3]),c1=bb(q[3]*De);float Y0=lum(c0);
    V col=c1*(float)(q[4]/Y0/(De*De));float Y=lum(col);if(Y*E<1e-5f)continue;
    float A=powf(Y*E,pw);V h=col*(1/Y);float mx=max(h.x,max(h.y,h.z));h=h*(1/mx);
    h=V(powf(max(h.x,0.f),sat),powf(max(h.y,0.f),sat),powf(max(h.z,0.f),sat));
    float sg=.75f+.38f*powf(min(A,60.f),.36f);int r=(int)(sg*3.5f)+1;float is=1/(2*sg*sg);
    int xi=(int)floorf(x),yi=(int)floorf(y);
    for(int yy=max(0,yi-r);yy<=min(H-1,yi+r);yy++)for(int xx=max(0,xi-r);xx<=min(W-1,xi+r);xx++){
      float dx=xx+.5f-x,dy=yy+.5f-y,w=A*expf(-(dx*dx+dy*dy)*is);float*p=img+3*(yy*W+xx);p[0]+=w*h.x;p[1]+=w*h.y;p[2]+=w*h.z;}
  }}
// diffuse map: mips of equirect (gal coords) intensity,T ; gm = 3x3 world->gal
void diffuse(float*img,int W,int H,const float**mip,const int*mw,int nm,const float*gm,double omb,double k,const float*fw,const float*rt,const float*up,const float*mv,float f,float gain){
  double b=1-omb,g=1/sqrt(omb*(2-omb));V F(fw[0],fw[1],fw[2]),R(rt[0],rt[1],rt[2]),U(up[0],up[1],up[2]),M(mv[0],mv[1],mv[2]);
  #pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){V o=norm(F+R*((x+.5f-W*.5f)/f)+U*(-(y+.5f-H*.5f)/f));
    double c=dot(o,M);double q=1-b*c;double D=1/(g*q);double a=((g-1)*c-g*b)/(g*q),e=1/(g*q);
    V d(o.x*e+M.x*a,o.y*e+M.y*a,o.z*e+M.z*a);
    float gx=gm[0]*d.x+gm[1]*d.y+gm[2]*d.z,gy=gm[3]*d.x+gm[4]*d.y+gm[5]*d.z,gz=gm[6]*d.x+gm[7]*d.y+gm[8]*d.z;
    float px=D/f; // world radians per pixel
    float lv=log2f(max(1e-6f,px*mw[0]/6.2832f));int L=(int)clampf(lv+.5f,0,nm-1);int w=mw[L],h=w/2;const float*m=mip[L];
    float u=(atan2f(gy,gx)/6.2831853f+.5f)*w-.5f,v=(.5f-asinf(clampf(gz,-1,1))/3.14159265f)*h-.5f;
    int ui=(int)floorf(u),vi=(int)floorf(v);float fu=u-ui,fv=v-vi;float I=0,T=0;
    for(int j=0;j<2;j++)for(int i=0;i<2;i++){int uu=((ui+i)%w+w)%w,vv=min(h-1,max(0,vi+j));float ww=(i?fu:1-fu)*(j?fv:1-fv);const float*t=m+3*(vv*w+uu);I+=ww*t[0];T+=ww*t[1];}
    double De=pow(D,k);V c0=bb(T),c1=bb(T*De);V col=c1*(I*gain/lum(c0));float*p=img+3*(y*W+x);p[0]+=max(0.f,col.x);p[1]+=max(0.f,col.y);p[2]+=max(0.f,col.z);}
}
static const float*GL;static int GN; // log10 D in [0,4]: dust rgb (per EBV), cib rgb, cd/m2
void setglow(const float*l,int n){GL=l;GN=n;}
// physical radiance (cd/m2, linear rgb) of dust + CIB + CMB. CMBK converts bb() to cd/m2
void glow(float*img,int W,int H,const float**mip,const int*mw,int nm,const float*gm,double omb,const float*fw,const float*rt,const float*up,const float*mv,double f,double CMBK,int parts){
  double b=1-omb,g=1/sqrt(omb*(2-omb));
  #pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){double u=(x+.5-W*.5)/f,v=-(y+.5-H*.5)/f,n=1/sqrt(1+u*u+v*v);
    // camera looks along mv here; keep 1-cos exact for tiny angles
    double s2=(u*u+v*v)*n*n,c=n,omc=s2/(1+c);double q=omb+b*omc;double D=1/(g*q);
    double cw=(c-b)/(1-b*c);{double om=omc/q*(1+b);cw=1-om; if(cw<-1)cw=-1;} double sw=sqrt(max(0.,1-cw*cw)),r=sqrt(u*u+v*v)+1e-300,ux=u/r*sw,uy=v/r*sw;
    float d[3];for(int i=0;i<3;i++)d[i]=mv[i]*cw+rt[i]*ux+up[i]*uy;
    float gx=gm[0]*d[0]+gm[1]*d[1]+gm[2]*d[2],gy=gm[3]*d[0]+gm[4]*d[1]+gm[5]*d[2],gz=gm[6]*d[0]+gm[7]*d[1]+gm[8]*d[2];
    float lv=log2f(max(1e-9f,(float)(D/f)*mw[0]/6.2832f));int L=(int)clampf(lv+.5f,0,nm-1);int w=mw[L],h=w/2;const float*m=mip[L];
    float uu=(atan2f(gy,gx)/6.2831853f+.5f)*w-.5f,vv=(.5f-asinf(clampf(gz,-1,1))/3.14159265f)*h-.5f;int ui=(int)floorf(uu),vi=(int)floorf(vv);float fu=uu-ui,fv=vv-vi,E=0;
    for(int j=0;j<2;j++)for(int i=0;i<2;i++){int a=((ui+i)%w+w)%w,bb_=min(h-1,max(0,vi+j));E+=(i?fu:1-fu)*(j?fv:1-fv)*m[3*(bb_*w+a)+2];}
    float*p=img+3*(y*W+x);double l=log10(max(D,1.))/4*(GN-1);int i=min((int)l,GN-2);float t=l-i;const float*z=GL+6*i;
    for(int k=0;k<3;k++){if(parts&1)p[k]+=E*(z[k]+(z[k+6]-z[k])*t);if(parts&2)p[k]+=z[k+3]+(z[k+9]-z[k+3])*t;}
    if(parts&4){V o=bb(2.72548*D);p[0]+=o.x*CMBK;p[1]+=o.y*CMBK;p[2]+=o.z*CMBK;}
  }}
// ---------------- city --------------------
struct B{float x0,x1,z0,z1,h;int id;};
static const float LOT=30;
static inline B bld(int row,int side,int k){float r1=h3(k,side,row*7+1),r2=h3(k,side,row*7+2),r3=h3(k,side,row*7+3);B b;
  float in=row==0?9.5f+5.f*r1:34.f+6*r1,dep=row==0?15.f:18.f;float w=15.f+5.f*r3;float zc=(k+.5f)*LOT+(r2-.5f)*4+(row?15:0);
  b.x0=side?in:-(in+dep);b.x1=side?in+dep:-in;b.z0=zc-w*.5f;b.z1=zc+w*.5f;b.h=row==0?11.f+26.f*r2*r2+(r3>.8f?14.f:0):30.f+50.f*r3*r3;b.id=k*8+side*4+row;return b;}
static inline bool box(V o,V i,const B&b,float&t,int&ax){float a0=(b.x0-o.x)*i.x,a1=(b.x1-o.x)*i.x,b0=(0-o.y)*i.y,b1=(b.h-o.y)*i.y,c0=(b.z0-o.z)*i.z,c1=(b.z1-o.z)*i.z;
  if(a0>a1)swap(a0,a1);if(b0>b1)swap(b0,b1);if(c0>c1)swap(c0,c1);float n=max(a0,max(b0,c0)),x=min(a1,min(b1,c1));if(n>x||n<1e-3f||n>=t)return false;t=n;ax=n==a0?0:n==b0?1:2;return true;}
static const V CB(.10f,.42f,1.35f),CO(1.45f,.42f,.05f),CW(.85f,.78f,.66f),LAMP(1.0f,.80f,.55f);
static inline V lamps(V p,V n){V s;int k=(int)floorf(p.z/LOT);float L=0;for(int j=k-1;j<=k+1;j++)for(int sd=-1;sd<=1;sd+=2){V l(sd*5.2f,6.6f,(j+.0f)*LOT);V d=l-p;float r2=dot(d,d);float c=dot(d,n);if(c>0)L+=c/(r2*sqrtf(r2)+2.f);}return LAMP*(L*20.f);}
static inline V air(V o,V d,float tm){float s=0;int k=(int)floorf(o.z/LOT);int dir=d.z>0?1:-1;
  for(int q=-1;q<9;q++)for(int sd=-1;sd<=1;sd+=2){V l=V(sd*5.2f,6.55f,(k+(dir>0?1:0)+q*dir)*LOT)-o;float b=dot(l,d);float c=dot(l,l)-b*b;float ih=1/sqrtf(max(c,1e-4f)+.012f);
    float v=ih*(atanf((tm-b)*ih)+atanf(b*ih));s+=v*expf(-max(b,0.f)*.010f);}
  return LAMP*(s*.019f);}
static V sky(V d){float u=clampf(d.y,0,1);V c=V(.010f,.016f,.034f)*(1-u)+V(.0015f,.003f,.009f)*u;c=c+V(.05f,.045f,.05f)*expf(-u*11);return c;}
static V shade(V o,V d,int depth,float nsx,float nsz);
static bool hit(V o,V d,float&t,int&ax,B&hb){V i(1/(fabsf(d.x)<1e-7f?1e-7f:d.x),1/(fabsf(d.y)<1e-7f?1e-7f:d.y),1/(fabsf(d.z)<1e-7f?1e-7f:d.z));bool h=false;
  for(int row=0;row<2;row++)for(int sd=0;sd<2;sd++){if((sd?1:-1)*d.x<=0)continue;float xa=row?34:9.5f,xb=row?58:30.f;float ta=(xa-fabsf(o.x))*fabsf(i.x),tb=(xb+fabsf(o.x))*fabsf(i.x);
    if(d.y>0)tb=min(tb,(81-o.y)*i.y);tb=min(tb,min(t,900.f));ta=max(ta-1,0.f);if(ta>tb)continue;float za=o.z+d.z*ta,zb=o.z+d.z*tb;float off=row?15:0;int ka=(int)floorf((za-off)/LOT),kb=(int)floorf((zb-off)/LOT);int st=kb>=ka?1:-1;
    int n=0;for(int k=ka-st;n<70;k+=st,n++){B b=bld(row,sd,k);if(box(o,i,b,t,ax)){hb=b;h=true;break;}if(k==kb+st)break;}}
  return h;}
static V shade(V o,V d,int depth,float j1,float j2){float t=900;int ax=0;B b;bool h=hit(o,d,t,ax,b);float tg=d.y<0?-o.y/d.y:1e9f;V c;
  bool ground=tg<t;if(ground)t=tg;
  if(ground){V p=o+d*t;float ax_=fabsf(p.x);V n(0,1,0);V alb;bool road=ax_<5.f;alb=road?V(.055f,.055f,.06f):V(.13f,.125f,.12f);float w=t*.0015f;
    if(road){float m=p.z/6-floorf(p.z/6);if(ax_<.10f+w&&m<.5f)alb=V(.6f,.6f,.55f)*(.10f/(.10f+w));if(fabsf(ax_-4.6f)<.07f+w)alb=alb+V(.35f,.35f,.32f)*(.07f/(.07f+w));}
    else if(ax_<5.15f)alb=V(.3f,.3f,.29f);
    c=alb*lamps(p,n);
    if(depth<1&&t<400){float co=-d.y;float fr=.04f+.96f*powf(1-co,5);float wet=road?.9f:.45f;float am=road?.012f:.035f;V r(d.x+(j1-.5f)*am*2,-d.y+(j2-.5f)*am*7*max(.15f,co),d.z+(j2-.5f)*am);if(r.y<.001f)r.y=.001f;r=norm(r);c=c+shade(V(p.x,.01f,p.z),r,depth+1,j1,j2)*(fr*wet+.03f);}
  }else if(h){V p=o+d*t;V n=ax==0?V(d.x>0?-1:1,0,0):ax==1?V(0,1,0):V(0,0,d.z>0?-1:1);
    float s=h3(b.id,3,3);V alb=V(.20f,.19f,.19f)*(.6f+.7f*s);c=alb*(lamps(p,n)+V(.012f,.016f,.028f));
    if(ax!=1){float u=ax==0?p.z-b.z0:p.x-b.x0,W=ax==0?b.z1-b.z0:b.x1-b.x0;float cw=2.3f+.5f*h3(b.id,1,9),ch=3.3f;int nx=max(1,(int)((W-1)/cw));cw=(W-1)/nx;float uu=(u-.5f)/cw,vv=(p.y-.6f)/ch;int iu=(int)floorf(uu),iv=(int)floorf(vv);float fu=uu-iu,fv=vv-iv;
      float px=t*.0012f;float cs=max(.12f,fabsf(ax==0?d.x:d.z));float eu=clampf(px/cs/cw,.02f,.45f),ev=clampf(px/ch,.02f,.45f);
      float in=ss(.16f-eu*.5f,.16f+eu*.5f,fu)*(1-ss(.84f-eu*.5f,.84f+eu*.5f,fu))*ss(.2f-ev*.5f,.2f+ev*.5f,fv)*(1-ss(.8f-ev*.5f,.8f+ev*.5f,fv));
      if(iu<0||iu>=nx||(iv+1)*ch+.4f>b.h)in=0;float r=h3(b.id*3+ax,iu,iv);float lit;V wc;
      if(ax==2){lit=r<.82f?.75f+.5f*r:.12f;wc=(n.z<0?CB:CO)*1.9f;}else{lit=r<.30f?.35f+1.5f*r:.03f;wc=CW*1.0f;}
      float cur=.75f+.25f*fv;c=c*(1-in*.7f)+wc*(in*lit*cur);
      if(ax==2){float e=min(min(u,W-u),b.h-p.y);float w=.22f+px;c=c+(n.z<0?CB:CO)*(2.4f*(1-ss(w*.5f,w,e))*(.22f/w));c=c+(n.z<0?CB:CO)*.035f;}
    }
  }else{c=sky(d);t=900;}
  float fog=expf(-t*.0042f);V fc=V(.016f,.017f,.026f);c=c*fog+fc*(1-fog);
  c=c+air(o,d,min(t,900.f));
  return c;}
void city(float*img,int W,int H,double beta,float x,float y,float z0,float z1,float f,float pitch,int spp,int seed){
  double g=1/sqrt(1-beta*beta);float cp=cosf(pitch),sp=sinf(pitch);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){V a;for(int s=0;s<spp;s++){float r1=h3(i+seed*31,j,s*4+1),r2=h3(i,j+seed*17,s*4+2),r3=h3(i+seed,j,s*4+3),r4=h3(i,j+seed,s*4+4);
      float sx=(s&1)*.5f+r1*.5f,sy=((s>>1)&1)*.5f+r2*.5f;float X=(i+sx-W*.5f)/f,Y=-(j+sy-H*.5f)/f;V o=norm(V(X,Y*cp+sp,cp-Y*sp));
      float c=o.z;float q=g*(1-beta*c);V d(o.x/q,o.y/q,(float)(g*(c-beta))/q);
      float tm=(s+r3)/spp;V col=shade(V(x,y,z0+(z1-z0)*tm),d,0,r4,h3(i,j,s+seed*4));
      float m=max(col.x,max(col.y,col.z));if(m>8)col=col*(8/m);a=a+col;}
    float*p=img+3*(j*W+i);p[0]=a.x/spp;p[1]=a.y/spp;p[2]=a.z/spp;}
}
}
