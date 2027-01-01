// Picture maker: ray-marches the computed dye clouds. Built as a shared library, called from film.py.
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <cstring>
using std::max;using std::min;typedef float F;
struct V{F x,y,z;V(F a=0):x(a),y(a),z(a){}V(F a,F b,F c):x(a),y(b),z(c){}};
inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};}inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}inline V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};}inline V operator*(V a,F s){return{a.x*s,a.y*s,a.z*s};}inline V operator*(F s,V a){return a*s;}
inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}inline V norm(V a){return a*(1/sqrtf(dot(a,a)));}inline V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}inline V vexp(V a){return{expf(a.x),expf(a.y),expf(a.z)};}inline V mix(V a,V b,F t){return a*(1-t)+b*t;}
inline F sst(F a,F b,F x){F t=min(1.f,max(0.f,(x-a)/(b-a)));return t*t*(3-2*t);}
struct Vol{const F*d;int nx,ny,nz;F at(F x,F y,F z)const{x-=.5f;y-=.5f;z-=.5f;if(x<0||y<0||z<0||x>=nx-1||y>=ny-1||z>=nz-1){x=min(max(x,0.f),nx-1.001f);y=min(max(y,0.f),ny-1.001f);z=min(max(z,0.f),nz-1.001f);}int i=x,j=y,k=z;F a=x-i,b=y-j,c=z-k;const F*p=d+((size_t)k*ny+j)*nx+i;size_t Y=nx,Z=(size_t)nx*ny;
 return (1-c)*((1-b)*((1-a)*p[0]+a*p[1])+b*((1-a)*p[Y]+a*p[Y+1]))+c*((1-b)*((1-a)*p[Z]+a*p[Z+1])+b*((1-a)*p[Z+Y]+a*p[Z+Y+1]));}
 F per(F x,F y,F z)const{x=x-.5f;y=y-.5f;z=z-.5f;int i=floorf(x),j=floorf(y),k=floorf(z);F a=x-i,b=y-j,c=z-k;auto W=[](int q,int n){return q-n*(int)floorf(q*(1.f/n)+1e-5f);};i=W(i,nx);j=W(j,ny);k=W(k,nz);int i1=i+1==nx?0:i+1,j1=j+1==ny?0:j+1,k1=k+1==nz?0:k+1;auto D=[&](int X,int Y,int Z){return d[((size_t)Z*ny+Y)*nx+X];};
 return (1-c)*((1-b)*((1-a)*D(i,j,k)+a*D(i1,j,k))+b*((1-a)*D(i,j1,k)+a*D(i1,j1,k)))+c*((1-b)*((1-a)*D(i,j,k1)+a*D(i1,j,k1))+b*((1-a)*D(i,j1,k1)+a*D(i1,j1,k1)));}};
inline uint32_t hs(uint32_t x){x^=x>>16;x*=0x7feb352d;x^=x>>15;x*=0x846ca68b;x^=x>>16;return x;}
inline F rn(int x,int y,int s){return (hs(x+hs(y+hs(s)))&0xffffff)/16777216.f;}
struct Cam{V o,r,u,f;F k;int W,H;V dir(F px,F py)const{return norm(f+r*((px-W*.5f)*k)-u*((py-H*.5f)*k));}};
Cam cam(const F*c,int W,int H){Cam q;q.o={c[0],c[1],c[2]};q.f=norm(V(c[3],c[4],c[5])-q.o);q.r=norm(cross(q.f,V(0,0,1)));q.u=cross(q.r,q.f);q.k=2*tanf(c[6]*.5f*3.14159265f/180)/H;q.W=W;q.H=H;return q;}
F vn(F x,F y,int s){int i=floorf(x),j=floorf(y);F a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return (1-b)*((1-a)*rn(i,j,s)+a*rn(i+1,j,s))+b*((1-a)*rn(i,j+1,s)+a*rn(i+1,j+1,s));}
F fbm(F x,F y,int s,int o=5){F v=0,a=.5;for(int i=0;i<o;i++){v+=a*vn(x,y,s+i);x=x*2.03f+7;y=y*2.03f+3;a*=.5f;}return v;}

// ---------------------------------------------------------------- glass of tea on a table (units: mm, z up, table z=0)
struct Gl{F Ri=35,Ro=37.6f,z0=7,zs=94.5f,zt=113;}; // liquid radius, outer radius, inner floor, liquid level, rim
struct Scene{Vol mk;Vol sh;F has;V L;Gl g;V tea;F sig;int nlx;F stream,sx,sy,srr;F rod[3];F rodon;int seed;F tpour;};
V env(V d,F lamps=1){ // dim room with a tall soft window behind left and warm lamps
 F el=d.z,az=atan2f(d.x,d.y);V c=mix(V(.030,.024,.021),V(.012,.013,.018),sst(-.1,.8,el));
 F w=sst(-1.00,-.80,az)*(1-sst(-.48,-.27,az))*sst(-.02,.10,el)*(1-sst(.46,.66,el));F bar=1-.55f*(sst(-.665,-.645,az)*(1-sst(-.625,-.605,az))+sst(.22,.24,el)*(1-sst(.26,.28,el)));
 c=c+V(1.25,1.32,1.45)*w*bar*.95f;
 // blurred warm lights far away
 static const F B[7][4]={{.34,.12,.055,1.6},{.52,.05,.04,1.0},{.72,.16,.06,1.1},{.18,.21,.035,.7},{1.0,.09,.05,.9},{.60,.27,.03,.6},{.05,.06,.03,.5}};
 for(auto&b:B){F e=hypotf(az-b[0],el-b[1]);c=c+V(1.0,.56,.24)*((1-sst(b[2]*.8f,b[2],e))*(.72f+.28f*sst(0,b[2],e))*b[3]*.55f*lamps);}
 c=c+V(.5,.27,.11)*.16f*expf(-8*((az-.5f)*(az-.5f)+(el-.1f)*(el-.1f)));
 return c;}
V keyL=norm(V(-.72,.62,.62));
V wood(F x,F y){F gx=x*.012f,gy=y*.11f;F n=fbm(gx+3*fbm(gx*.6f,gy*.06f,11,3),gy*.35f,3,5);F r=.5f+.5f*sinf(26*n+gy*.5f);V c=mix(V(.055,.026,.013),V(.150,.075,.036),r*.6f+.35f*n);c=c*(.75f+.5f*fbm(x*.05f,y*1.6f,21,3));F pl=fabsf(fmodf(y+1000*92.f+30,92.f)-46)-44.6f;c=c*(1-.8f*sst(0,1.2,pl));return c;}
inline F fres(F c,F n){F r0=(1-n)/(1+n);r0*=r0;c=1-min(1.f,max(0.f,c));return r0+(1-r0)*c*c*c*c*c;}
bool refr(V d,V n,F e,V&t){F c=-dot(d,n),k=1-e*e*(1-c*c);if(k<0)return false;t=norm(d*e+n*(e*c-sqrtf(k)));return true;}
bool cyl(V o,V d,F R,F&a,F&b){F A=d.x*d.x+d.y*d.y,B=o.x*d.x+o.y*d.y,C=o.x*o.x+o.y*o.y-R*R,q=B*B-A*C;if(q<0||A<1e-9)return false;q=sqrtf(q);a=(-B-q)/A;b=(-B+q)/A;return true;}
struct Rend{Scene&s;
 V table(V p,V d){V c=wood(p.x,p.y);F l=max(0.f,keyL.z);F r=hypotf(p.x,p.y);
  // window light, blocked softly by the glass of tea; light that crosses the tea lands as a warm glow
  V h=keyL;V q=p;F sh=1;V gl=V(0);{F B=q.x*h.x+q.y*h.y,A=h.x*h.x+h.y*h.y;F t=-B/A;F dm=sqrtf(max(0.f,q.x*q.x+q.y*q.y-B*B/A));F hz=t*h.z;if(t>0){F in=(1-sst(30,46,dm))*(1-sst(80,125,hz));sh=1-.86f*in;F x=dm/35;gl=V(1.,.42,.09)*(in*expf(-x*x*5)*.55f*(1-sst(40,95,hz))*(1-.8f*s.has*0));}}
  F ao=1-.75f*expf(-max(0.f,r-36)*.09f);if(r<37)ao=.25f;
  V o=c*(V(1.25,1.3,1.4)*(1.25f*l*sh)+V(.12,.10,.10)*ao+gl*2.2f);
  V rf=d;rf.z=-rf.z;F f=fres(fabsf(d.z),1.45f)*.55f;V e=env(rf,.12f);
  F a,b;if(cyl(p,rf,37,a,b)&&a>0&&p.z+a*rf.z<113)e=V(.10,.045,.016)*(1.1f)*(p.z+a*rf.z<94?1.f:.35f);
  o=o+e*f*(.55f+.45f*fbm(p.x*.3f,p.y*.9f,5,3));F far=sst(200,1500,hypotf(p.x,p.y));V eh=d;eh.z=.0f;return mix(o,env(norm(eh),.0f),far);}
 V world(V o,V d){if(d.z<-1e-4f){F t=-o.z/d.z;V p=o+d*t;if(t>0)return table(p,d);}return env(d);}
 // march the tea between two points; returns light picked up, T = what gets through
 V march(V a,V b,V&T,int px,int py,int smp){const Gl&g=s.g;V d=b-a;F L=sqrtf(dot(d,d));d=d*(1/L);T=V(1);V C(0);const F st=.62f;int n=max(1,(int)ceilf(L/st));F h=L/n;F j=rn(px,py,s.seed*7+smp);const Vol&m=s.mk;const F sc=m.nx/71.75f,cx=m.nx*.5f; // grid cells per mm
  F cph=dot(d,keyL);F ph=.55f+.45f*(.35f/powf(1.16f-.8f*cph,1.5f));V Ta=vexp(s.tea*-h);
  F rodx=s.rod[0],rody=s.rod[1];
  for(int i=0;i<n;i++){V p=a+d*((i+j)*h);F rho=s.has>0?m.at(p.x*sc+cx,p.y*sc+cx,(p.z-g.z0)*sc):0;F odj=0;if(s.stream>0&&p.z>g.zs-3.f){F w=sst(3.f,1.2f,g.zs-p.z)*sst(1.15f,.75f,hypotf(p.x-s.sx,p.y-s.sy)/(s.srr*s.stream));rho=max(rho,.9f*w);odj=1.5f*w;} // the jet just under the surface
   // light through the tea from the window side
   F B=p.x*keyL.x+p.y*keyL.y,A=1-keyL.z*keyL.z,q=B*B-A*(p.x*p.x+p.y*p.y-g.Ri*g.Ri);F l=(-B+sqrtf(max(0.f,q)))/A;l=min(l,(g.zs-p.z)/keyL.z);
   if(rho>.0025f){F se=rho*s.sig,od=0;if(s.has>0){const Vol&S=s.sh;F k=S.nx/71.75f;od=S.at(p.x*k+S.nx*.5f,p.y*k+S.nx*.5f,(p.z-g.z0)*k);}od=max(od,odj);
    V tl=vexp(s.tea*(-l*.30f));F msc=.80f*expf(-.8f*od)+.26f*expf(-.20f*od)+.10f*expf(-.05f*od);V amb=V(.30,.24,.20)*(.35f+.65f*sst(0,95,p.z))*(.35f+.65f/(1+.16f*od));V Lc=V(1.32,1.30,1.28)*tl*(msc*ph*1.55f)+amb*vexp(s.tea*-9.f)*.62f;V al=V(1.0,.985,.95);
    F tr=expf(-se*h);C=C+T*(al*Lc)*(1-tr);T=T*tr;}
   // the tea itself glows a little where light crosses it
   {F od=0;if(s.has>0){const Vol&S=s.sh;F k=S.nx/71.75f;od=S.at(p.x*k+S.nx*.5f,p.y*k+S.nx*.5f,(p.z-g.z0)*k);}C=C+T*V(1.0,.36,.055)*vexp(s.tea*(-l*.8f))*(.0052f*h*(.25f+.75f*expf(-.25f*od)));}
   T=T*Ta;if(max(T.x,max(T.y,T.z))<.004f)break;}
  return C;}
 bool rodhit(V o,V d,F tm,F&t,V&n){if(s.rodon<=0)return false;V q=o-V(s.rod[0],s.rod[1],0);F a,b;if(!cyl(q,d,3,a,b))return false;t=a>1e-3f?a:b;if(t<1e-3f||t>tm)return false;V p=q+d*t;if(p.z<s.rod[2])return false;n=norm(V(p.x,p.y,0));return true;}
 V rodcol(V n,V d,V p,bool wet){F df=max(0.f,dot(n,keyL));F rim=1-fabsf(dot(n,d));V r=d-n*(2*dot(d,n));V c=V(.62,.66,.70)*(.10f+.55f*df)+env(r)*(.10f+.7f*rim*rim*rim)+V(.9,.95,1)*(.35f*powf(rim,6)+.75f*expf(-powf((n.x+.42f)/.13f,2.f))+.22f*expf(-powf((n.x-.62f)/.10f,2.f)));return wet?c*V(.8,.5,.25):c;}
 V shade(V o,V d,int px,int py,int smp){const Gl&g=s.g;V thr(1),C(0);
  // milk stream above the surface
  F a,b;bool hit=cyl(o,d,g.Ro,a,b);F t=1e9;bool side=false,top=false;
  if(hit){V p=o+d*a;if(a>0&&p.z>0&&p.z<g.zt){t=a;side=true;}else if(d.z<0){F u=(g.zt-o.z)/d.z;V q=o+d*u;if(u>0&&hypotf(q.x,q.y)<g.Ro){t=u;top=true;}}}
  F ts;V ns;bool st=stream(o,d,ts,ns);
  if(t>1e8f){if(st)return milk(ns,d);F tr;V nr;if(rodhit(o,d,1e8,tr,nr)&&(o+d*tr).z>g.zt)return rodcol(nr,d,o,false);return world(o,d);}
  F tr0;V nr0;if(rodhit(o,d,t,tr0,nr0))return rodcol(nr0,d,o,false);
  if(st&&ts<t)return milk(ns,d);
  V p=o+d*t;
  if(side){V n=norm(V(p.x,p.y,0));F f=fres(-dot(d,n),1.5f);V rd=d-n*(2*dot(d,n));C=C+world(p+n*.01f,rd)*f;thr=thr*(1-f);V w;refr(d,n,1/1.5f,w);
   // inside the glass wall
   if(p.z<g.z0+2){ // thick base: bright rim lines
    F e=fabsf(p.z-g.z0*.55f)/g.z0;return C+thr*(V(.20,.11,.05)*(.35f+.9f*expf(-e*e*18))+env(V(w.x,w.y,fabsf(w.z)))*.10f);}
   F a2,b2;if(!cyl(p,w,g.Ri,a2,b2)||a2<0){ // ray stays in the wall: bright edge
    cyl(p,w,g.Ro,a2,b2);V q=p+w*b2;V n2=norm(V(q.x,q.y,0));V t2;if(refr(w,n2*-1.f,1.5f,t2))return C+thr*(world(q,t2)*.75f+V(.03,.02,.015));return C+thr*(env(w)*.5f+V(.03,.02,.015));}
   V q=p+w*a2;V ni=norm(V(q.x,q.y,0));
   if(q.z<g.zs){V l;refr(w,ni,1.5f/1.333f,l);return C+thr*liquid(q,l,px,py,smp,0);}
   V l;if(!refr(w,ni,1.5f,l))return C+thr*env(w)*.4f;return C+thr*air(q,l,px,py,smp);}
  // ray came in over the rim, from above
  return air(p,d,px,py,smp);}
 V air(V p,V d,int px,int py,int smp){const Gl&g=s.g; // inside the glass, above the tea
  F a,b;cyl(p,d,g.Ri,a,b);b=max(b,1e-3f);F tz=d.z<0?(g.zs-p.z)/d.z:1e9f,tt=d.z>0?(g.zt-p.z)/d.z:1e9f;F tm=min(b,min(tz,tt));F ts;V ns;if(stream(p,d,ts,ns)&&ts<tm)return milk(ns,d);F tr;V nr;if(rodhit(p,d,tm,tr,nr))return rodcol(nr,d,p,false);
  V q=p+d*tm;if(tm==tt){if(rodhit(q,d,1e8,tr,nr))return rodcol(nr,d,q,false);return stream(q,d,ts,ns)?milk(ns,d):world(q,d);}
  if(tm==tz){V n=surfn(q);F f=fres(-dot(d,n),1.333f);V r=d-n*(2*dot(d,n));V c=env(r)*f;V l;refr(d,n,1/1.333f,l);return c+liquid(q,l,px,py,smp,1)*(1-f);}
  // out through the far wall (thin glass)
  V n=norm(V(q.x,q.y,0));F f=fres(dot(d,n),1.5f)*1.6f;f=min(f,1.f);V o2=q+d*3.f;V c=o2.z<g.zt?world(o2,d)*(1-f)+env(d-n*(2*dot(d,n)))*f*.6f:world(q,d);return c*V(.95,.96,.96);}
 V surfn(V q){F a=.0f;if(s.stream>0){F r=hypotf(q.x-s.sx,q.y-s.sy);F w=.07f*s.stream*sinf(r*1.15f-s.tpour*60)*expf(-r*.10f);V u=V((q.x-s.sx)/(r+.1f),(q.y-s.sy)/(r+.1f),0);return norm(V(0,0,1)+u*w);}if(s.rodon>0){F r=hypotf(q.x-s.rod[0],q.y-s.rod[1]);F w=.12f*s.rodon*sinf(r*.7f-s.tpour*30)*expf(-r*.07f);V u=V((q.x-s.rod[0])/(r+.1f),(q.y-s.rod[1])/(r+.1f),0);return norm(V(0,0,1)+u*w);}return V(0,0,1);}
 V liquid(V p,V d,int px,int py,int smp,int dep){const Gl&g=s.g;V T,C;F a,b;p=p+d*.01f;cyl(p,d,g.Ri,a,b);b=max(b,.01f);F tz=d.z<0?(g.z0-p.z)/d.z:(g.zs-p.z)/d.z;if(fabsf(d.z)<1e-6f)tz=1e9;tz=max(tz,.01f);F tm=min(b,tz);F tr;V nr;bool rh=rodhit(p,d,tm,tr,nr);if(rh)tm=tr;V q=p+d*tm;C=march(p,q,T,px,py,smp);if(max(T.x,max(T.y,T.z))<.004f)return C;
  if(rh)return C+T*rodcol(nr,d,q,true);
  if(tm==tz){if(d.z<0){V w=d;V o=q;F u=-o.z/w.z;V t=o+w*u;V k=wood(t.x,t.y)*V(1.0,.55,.22)*.9f+V(.05,.022,.007);return C+T*k;} // floor of the glass
   V n=V(0,0,1);V t;V up;if(refr(d,n*-1.f,1.333f,t)){F f=fres(dot(t,n),1.333f);up=dep<2?air(q,t,px,py,smp)*(1-f):env(t);if(dep<2){V r=d;r.z=-r.z;up=up+liquid(q,r,px,py,smp+9,2)*f;}return C+T*up;}V r=d;r.z=-r.z;if(dep<2)return C+T*liquid(q,r,px,py,smp+9,2);return C+T*V(.05,.02,.006);}
  V n=norm(V(q.x,q.y,0));V w;if(!refr(d,n*-1.f,1.333f/1.5f,w))return C+T*V(.05,.025,.01);cyl(q,w,g.Ro,a,b);V e=q+w*b;V n2=norm(V(e.x,e.y,0));V t;if(!refr(w,n2*-1.f,1.5f,t))return C+T*V(.06,.03,.012);F f=fres(dot(t,n2),1.5f);return C+T*world(e+t*.01f,t)*(1-f);}
 bool stream(V o,V d,F&t,V&n){if(s.stream<=0)return false;F R=s.srr*s.stream;V q=o-V(s.sx,s.sy,0);F tb=1e9;bool h=false; // thin falling column, slightly wavy; narrows downward
  F a,b;if(!cyl(q,d,R*1.35f+1.2f,a,b)||b<0)return false;F t0=max(a,0.f);for(int i=0;i<24;i++){V p=q+d*(t0+(b-t0)*(i+.5f)/24);if(p.z<s.g.zs)continue;F zz=p.z-s.g.zs;F ox=.35f*sinf(zz*.09f+s.tpour*31),oy=.35f*cosf(zz*.07f+s.tpour*23);F rr=R*(1+.0035f*zz+.03f*sinf(zz*.33f+s.tpour*90));if(hypotf(p.x-ox,p.y-oy)<rr){V c=q;c.x-=ox;c.y-=oy;F A,B;if(cyl(c,d,rr,A,B)){t=max(A,0.f);V e=c+d*t;n=norm(V(e.x,e.y,0));if((o+d*t).z>=s.g.zs-.2f)return true;}}}return false;}
 V milk(V n,V d){F w=max(0.f,dot(n,keyL)*.75f+.25f);F rim=1-fabsf(dot(n,d));V r=d-n*(2*dot(d,n));return V(.96,.93,.87)*(V(1.3,1.32,1.38)*(.95f*w)+V(.20,.15,.13))+env(r)*(.03f+.5f*powf(rim,5));}
};
// light that reaches each point: optical depth toward the window, on a coarser grid
static void shadow(const Vol&m,F sig,std::vector<F>&o,int&nx,int&nz){nx=m.nx/2;nz=m.nz/2;o.assign((size_t)nx*nx*nz,0);F sc=m.nx/71.75f;F h=1.f;V L=keyL; // in tea the light is bent
 V l=norm(V(L.x/1.333f,L.y/1.333f,sqrtf(1-(1-L.z*L.z)/(1.333f*1.333f))));l=norm(l*.5f+L*.5f);F w=h*sig/sc*1.5f;
 std::vector<F> lo((size_t)nx*nx*nz);for(int z=0;z<nz;z++)for(int y=0;y<nx;y++)for(int x=0;x<nx;x++){F v=0;for(int k=0;k<8;k++)v+=m.d[((size_t)(2*z+(k>>2))*m.ny+2*y+((k>>1)&1))*m.nx+2*x+(k&1)];lo[((size_t)z*nx+y)*nx+x]=v*.125f;}
 // sweep from the top: od(p)=od(p+l*s)+rho  (one layer up)
 F s=1/l.z;w=s*2*sig/sc;Vol O{o.data(),nx,nx,nz};for(int z=nz-1;z>=0;z--)for(int y=0;y<nx;y++)for(int x=0;x<nx;x++){F u=0,r=lo[((size_t)z*nx+y)*nx+x];if(z<nz-1){F X=x+l.x*s,Y=y+l.y*s;int i=floorf(X),j=floorf(Y);if(i>=0&&j>=0&&i<nx-1&&j<nx-1){F a=X-i,b=Y-j;const F*p=&o[((size_t)(z+1)*nx+j)*nx+i];const F*q=&lo[((size_t)(z+1)*nx+j)*nx+i];u=(1-b)*((1-a)*(p[0]+q[0]*w*.5f)+a*(p[1]+q[1]*w*.5f))+b*((1-a)*(p[nx]+q[nx]*w*.5f)+a*(p[nx+1]+q[nx+1]*w*.5f));}}o[((size_t)z*nx+y)*nx+x]=u+r*w*.25f;}}
extern "C" void glass(const F*mk,int nx,int nz,const F*c,const F*par,int W,int H,int spp,int seed,F*out){
 Scene s;s.has=mk?par[0]:0;s.sig=par[1];s.tea=V(par[2],par[3],par[4]);s.stream=par[5];s.sx=par[6];s.sy=par[7];s.srr=par[8];s.rodon=par[9];s.rod[0]=par[10];s.rod[1]=par[11];s.rod[2]=par[12];s.tpour=par[13];s.seed=seed;
 std::vector<F> so;int a=1,b=1;if(mk){s.mk={mk,nx,nx,nz};shadow(s.mk,s.sig,so,a,b);s.sh={so.data(),a,a,b};}else s.has=0;
 Cam q=cam(c,W,H);Rend r{s};
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V C(0);for(int k=0;k<spp;k++){F ax=(k+.5f)/spp,ay=fmodf(k*.618f+.5f,1.f);if(spp==1)ax=ay=.5f;V v=r.shade(q.o,q.dir(x+ax,y+ay),x,y,seed*17+k);v.x=min(v.x,6.f);v.y=min(v.y,6.f);v.z=min(v.z,6.f);C=C+v;}out[(y*W+x)*3]=C.x/spp;out[(y*W+x)*3+1]=C.y/spp;out[(y*W+x)*3+2]=C.z/spp;}}

// ---------------------------------------------------------------- glowing dye in clear water: up to 2 dyes, lit from one side
extern "C" void dye(const F*A,const F*B,int nx,int ny,int nz,const F*c,const F*col,const F*L_,F sig,F ambient,F step,int W,int H,int seed,F*out){ // out rgba
 Cam q=cam(c,W,H);V L=norm(V(L_[0],L_[1],L_[2]));Vol a{A,nx,ny,nz},b{B,nx,ny,nz};V ca(col[0],col[1],col[2]),cb(col[3],col[4],col[5]);
 // coarse optical depth toward the light
 int sx=nx/2,sy=ny/2,sz=nz/2;std::vector<F> lo((size_t)sx*sy*sz),od((size_t)sx*sy*sz);for(int z=0;z<sz;z++)for(int y=0;y<sy;y++)for(int x=0;x<sx;x++){F v=0;for(int k=0;k<8;k++){size_t i=((size_t)(2*z+(k>>2))*ny+2*y+((k>>1)&1))*nx+2*x+(k&1);v+=A[i]+(B?B[i]:0);}lo[((size_t)z*sy+y)*sx+x]=v*.125f;}
 Vol l{lo.data(),sx,sy,sz};for(int z=0;z<sz;z++)for(int y=0;y<sy;y++)for(int x=0;x<sx;x++){size_t i=((size_t)z*sy+y)*sx+x;if(lo[i]<1e-4f){od[i]=0;continue;}F v=0;V p(x+.5f,y+.5f,z+.5f);for(int k=1;k<26;k++){p=p+L*1.5f;if(p.x<0||p.y<0||p.z<0||p.x>sx||p.y>sy||p.z>sz)break;v+=l.at(p.x,p.y,p.z);}od[i]=v*3*sig;}
 Vol O{od.data(),sx,sy,sz};V lo_(0),hi(nx,ny,nz);
 // empty-space map
 const int Bk=8;int bx=nx/Bk+1,by=ny/Bk+1,bz=nz/Bk+1;std::vector<uint8_t> oc((size_t)bx*by*bz,0);for(int z=0;z<nz;z++)for(int y=0;y<ny;y++)for(int x=0;x<nx;x++){size_t i=((size_t)z*ny+y)*nx+x;if(A[i]+(B?B[i]:0)>.002f)for(int k=0;k<8;k++){int X=(x+((k&1)?1:-1))/Bk,Y=(y+((k&2)?1:-1))/Bk,Z=(z+((k&4)?1:-1))/Bk;oc[((size_t)Z*by+Y)*bx+X]=1;}}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V d=q.dir(x+.5f,y+.5f);F t0=0,t1=1e9;F o3[3]={q.o.x,q.o.y,q.o.z},d3[3]={d.x,d.y,d.z},h3[3]={(F)nx,(F)ny,(F)nz};for(int k=0;k<3;k++){F i=1/(fabsf(d3[k])<1e-8f?1e-8f:d3[k]),u=(0-o3[k])*i,v=(h3[k]-o3[k])*i;t0=max(t0,min(u,v));t1=min(t1,max(u,v));}
  V C(0);F T=1;if(t1>t0){F t=t0+step*rn(x,y,seed);F ph=.75f+.5f*powf(max(0.f,dot(d,L)),4);while(t<t1){V p=q.o+d*t;int X=min(bx-1,max(0,(int)p.x/Bk)),Y=min(by-1,max(0,(int)p.y/Bk)),Z=min(bz-1,max(0,(int)p.z/Bk));if(!oc[((size_t)Z*by+Y)*bx+X]){t+=step*4;continue;}
    F u=a.at(p.x,p.y,p.z),v=B?b.at(p.x,p.y,p.z):0,r=u+v;if(r>.002f){F o=O.at(p.x*.5f,p.y*.5f,p.z*.5f);F li=(.72f*expf(-o)+.28f*expf(-.22f*o))*ph+ambient*(.4f+.6f/(1+.3f*o));V k=(ca*u+cb*v)*(1/r);F tr=expf(-r*sig*step);C=C+k*(li*T*(1-tr));T*=tr;if(T<.005f){T=0;break;}}t+=step;}}
  F*o=out+(y*W+x)*4;o[0]=C.x;o[1]=C.y;o[2]=C.z;o[3]=1-T;}}

// ---------------------------------------------------------------- turbulence box: glowing swirl strength, periodic, with depth fog
extern "C" void box(const F*A,int n,const F*c,F far,F step,F thr,F hot,F gain,const F*clip,int W,int H,int seed,F*out){Cam q=cam(c,W,H);Vol a{A,n,n,n};
 const int Bk=4;const F in_=1.f/n;int b=n/Bk;std::vector<F> mx((size_t)b*b*b,0);for(int z=0;z<n;z++)for(int y=0;y<n;y++)for(int x=0;x<n;x++){F v=A[((size_t)z*n+y)*n+x];if(v>thr*.8f)for(int k=0;k<8;k++){int X=((x+((k&1)?1:-1)+n)%n)/Bk,Y=((y+((k&2)?1:-1)+n)%n)/Bk,Z=((z+((k&4)?1:-1)+n)%n)/Bk;F&m=mx[((size_t)Z*b+Y)*b+X];m=max(m,v);}}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V d=q.dir(x+.5f,y+.5f);V C(0);F T=1,t=step*rn(x,y,seed)+(clip?step:14.f),t1=clip?far:far*.95f;if(clip){F t0=0;F o3[3]={q.o.x,q.o.y,q.o.z},d3[3]={d.x,d.y,d.z};for(int k=0;k<3;k++){F i=1/(fabsf(d3[k])<1e-8f?1e-8f:d3[k]),u=(clip[0]-o3[k])*i,v=(clip[1]-o3[k])*i;t0=max(t0,min(u,v));t1=min(t1,max(u,v));}t+=t0;}
  while(t<t1){V p=q.o+d*t;auto w=[&](F v){int i=floorf(v);i-=n*(int)floorf(i*in_+1e-5f);return i/Bk;};if(mx[((size_t)w(p.z)*b+w(p.y))*b+w(p.x)]<thr){t+=step*3;continue;}
   F v=a.per(p.x,p.y,p.z);if(v>thr*.8f){F e=sst(thr*.8f,thr*1.5f,v),fog=clip?1:expf(-1.7f*t/far)*(1-sst(far*.55f,far,t)),op=e*.45f*step*sst(14,60,t)*fog;if(op<.0015f){t+=step;continue;}V g(a.per(p.x+1,p.y,p.z)-a.per(p.x-1,p.y,p.z),a.per(p.x,p.y+1,p.z)-a.per(p.x,p.y-1,p.z),a.per(p.x,p.y,p.z+1)-a.per(p.x,p.y,p.z-1));V N=norm(g*-1.f+V(1e-6f));F df=.35f+.65f*max(0.f,dot(N,norm(V(-.5,-.4,.8)))),rm=powf(1-fabsf(dot(N,d)),2.f);F h=sst(thr*1.2f,hot,v);V k=mix(mix(V(.03,.20,.50),V(.10,.62,.95),sst(thr,thr+(hot-thr)*.45f,v)),V(1.6,.72,.20),h);k=k*(df+.5f*rm)*(1+1.6f*h);F tr=expf(-op);C=C+k*(gain*T*(1-tr)*(.35f+.65f*fog));T*=tr;if(T<.01f)break;}t+=step;}
  F*o=out+(y*W+x)*4;o[0]=C.x;o[1]=C.y;o[2]=C.z;o[3]=1-T;}}
