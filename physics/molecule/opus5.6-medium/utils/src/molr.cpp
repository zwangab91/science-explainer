// Software renderer for small molecules: smooth-union sphere SDFs, shadow map, SSAO, fog, glow lines, DoF, bloom, filmic tone map.
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstring>
#include <cstdint>
#include <omp.h>
#include <cstdio>
#include <cstdlib>
using namespace std;
struct V{float x,y,z;};
static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};}
static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
static inline V operator*(V a,float s){return{a.x*s,a.y*s,a.z*s};}
static inline V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static inline float len(V a){return sqrtf(dot(a,a));}
static inline V norm(V a){return a*(1.f/max(len(a),1e-9f));}
static inline V mix(V a,V b,float t){return a+(b-a)*t;}
static inline float cl(float x,float a=0,float b=1){return x<a?a:x>b?b:x;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline float hsh(uint32_t x){x^=x>>16;x*=0x7feb352d;x^=x>>15;x*=0x846ca68b;x^=x>>16;return (x>>8)*(1.f/16777216.f);}
struct Rot{float c[64],s[64],q[64];Rot(float g,int n){for(int i=0;i<64;i++){c[i]=cosf(i*g);s[i]=sinf(i*g);q[i]=sqrtf((i+.5f)/n);}}};
static const Rot RA(2.399963f,1),RS(2.4f,14),RD(2.399963f,56);
struct Gam{float t[4098];Gam(){for(int i=0;i<4098;i++)t[i]=powf(i/4096.f,2/2.2f);}float operator()(float v)const{float x=sqrtf(cl(v))*4096.f;int i=(int)x;return t[i]+(t[i+1]-t[i])*(x-i);}};static const Gam GM;
struct P{ // parameters (all float)
 float fogDens; float bgTop[3],bgBot[3],bgGlow[3]; float glowDir[3]; float glowPow;
 float lightDir[3],lightCol[3]; float skyAmb[3],gndAmb[3]; float rim[3]; float ptPos[3],ptCol[3];
 float focus,aperture,k,spec,aoR,aoStr,exposure,bloom,vign,nearA,nearB,shadowR,focusPt[3],fogPow,satur,grain,seed;
};
static inline V v3(const float*f){return{f[0],f[1],f[2]};}
static V bg(const P&p,V d){V c=mix(v3(p.bgBot),v3(p.bgTop),ss(-1,1,d.y*1.0f+0.f)); float g=max(0.f,dot(d,norm(v3(p.glowDir)))); return c+v3(p.bgGlow)*powf(g,p.glowPow);}
static void blur(vector<V>&a,int w,int h,float s){int r=(int)ceil(s*2.5f);vector<float>k(r+1);float t=0;for(int i=0;i<=r;i++){k[i]=expf(-i*i/(2*s*s));t+=i?2*k[i]:k[i];}for(auto&x:k)x/=t;vector<V>b(a.size());
#pragma omp parallel for
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){V c=a[y*w+x]*k[0];for(int i=1;i<=r;i++)c=c+(a[y*w+max(0,x-i)]+a[y*w+min(w-1,x+i)])*k[i];b[y*w+x]=c;}
#pragma omp parallel for
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){V c=b[y*w+x]*k[0];for(int i=1;i<=r;i++)c=c+(b[max(0,y-i)*w+x]+b[min(h-1,y+i)*w+x])*k[i];a[y*w+x]=c;}}
extern "C" int nparams(){return sizeof(P)/4;}
extern "C" void render(int W,int H,int ns,const float*cams,int n,const float*pos,const float*rad,const float*colO,const float*colH,const float*emis,
  int nseg,const float*segs,const float*segc,const float*pp,uint8_t*out,float*hdrOut){
 const P&p=*(const P*)pp; int N=W*H; vector<V>acc(N,V{0,0,0}); vector<float>dacc(N,0.f);
 vector<float>z(N); vector<int>id(N); vector<V>nr(N); vector<V>bl(N);
 V L=norm(v3(p.lightDir)); V lu=norm(cross(fabsf(L.y)>.9f?V{1,0,0}:V{0,1,0},L)),lv=cross(L,lu);
 const int SM=1024; vector<float>sm(SM*SM); V fp=v3(p.focusPt);
 for(int s=0;s<ns;s++){
  const float*c=cams+s*15; V E=v3(c),R=v3(c+3),U=v3(c+6),F=v3(c+9); float f=c[12]; // f = focal in half-heights
  float jx=c[13],jy=c[14]; const float*ps=pos+(size_t)s*n*9; float px=f*H*.5f;
  struct B{float d;int i;float x0,x1,y0,y1,s;V c;float r;}; vector<B>v; v.reserve(n);
  for(int i=0;i<n;i++){const float*q=ps+i*9;V o=v3(q)-E; float zc=dot(o,F); if(zc<-3)continue; float D=len(o); bool you=fabsf(emis[i]-.25f)<1e-4f; float s0=p.nearB>0&&!you?ss(p.nearA,p.nearB,D):1; if(s0<.05f||max(rad[i*3],rad[i*3+1])<.05f)continue;
   V h1=o+(v3(q+3)-v3(q))*s0,h2=o+(v3(q+6)-v3(q))*s0; float r0=rad[i*3]*s0,r1=rad[i*3+1]*s0,r2=rad[i*3+2]*s0;
   V ce=o; float r=r0; if(r1>0)r=max(r,len(h1-ce)+r1); if(r2>0)r=max(r,len(h2-ce)+r2); r+=.02f;
   if(zc+r<.05f)continue; B b; b.c=o;b.r=r;b.i=i;b.s=s0;b.d=D;
   if(D<=r*1.05f){b.x0=0;b.x1=W;b.y0=0;b.y1=H;}
   else{ if(zc<-r)continue; auto bnd=[&](float x,float&lo,float&hi){float q=x*x+zc*zc; lo=-1e9f;hi=1e9f; if(q<=r*r)return; float ph=asinf(r/sqrtf(q)),th=atan2f(x,zc); const float M=1.55f; lo=th-ph<=-M?-1e9f:(th-ph>=M?1e9f:tanf(th-ph)); hi=th+ph>=M?1e9f:(th+ph<=-M?-1e9f:tanf(th+ph));};
    float xl,xh,yl,yh;bnd(dot(o,R),xl,xh);bnd(dot(o,U),yl,yh); auto C=[&](float q){return max(-1e6f,min(1e6f,q));}; b.x0=C(W*.5f+xl*px-1);b.x1=C(W*.5f+xh*px+1);b.y0=C(H*.5f-yh*px-1);b.y1=C(H*.5f-yl*px+1);}
   if(b.x1<0||b.x0>=W||b.y1<0||b.y0>=H)continue; float fg=expf(-powf(D*p.fogDens,p.fogPow)); if(fg<.004f)continue; v.push_back(b);}
  sort(v.begin(),v.end(),[](const B&a,const B&b){return a.d<b.d;});
  double T0=omp_get_wtime(); // shadow map
  fill(sm.begin(),sm.end(),1e9f); float ssc=SM/(2*p.shadowR);
  if(p.shadowR>0)for(int i=0;i<n;i++)for(int a=0;a<3;a++){float r=rad[i*3+a];if(r<=0)continue;V o=v3(ps+i*9+a*3)-fp;float x=dot(o,lu),y=dot(o,lv),d=-dot(o,L);
   if(fabsf(x)>p.shadowR||fabsf(y)>p.shadowR)continue; int x0=max(0,(int)((x-r+p.shadowR)*ssc)),x1=min(SM-1,(int)((x+r+p.shadowR)*ssc)),y0=max(0,(int)((y-r+p.shadowR)*ssc)),y1=min(SM-1,(int)((y+r+p.shadowR)*ssc));
   for(int j=y0;j<=y1;j++){float dy=(j+.5f)/ssc-p.shadowR-y;for(int k=x0;k<=x1;k++){float dx=(k+.5f)/ssc-p.shadowR-x;float q=r*r-dx*dx-dy*dy;if(q>0){float dd=d-sqrtf(q);if(dd<sm[j*SM+k])sm[j*SM+k]=dd;}}}}
  double T1=omp_get_wtime(); const int TH=30; int nt=(H+TH-1)/TH;
#pragma omp parallel for schedule(dynamic)
  for(int t=0;t<nt;t++){int ya=t*TH,yb=min(H,ya+TH);
   for(int i=ya*W;i<yb*W;i++){z[i]=1e9f;id[i]=-1;}
   for(const B&b:v){if(b.y1<ya||b.y0>=yb)continue;const float*q=ps+b.i*9;V o=b.c,h1=o+(v3(q+3)-v3(q))*b.s,h2=o+(v3(q+6)-v3(q))*b.s;float r0=rad[b.i*3]*b.s,r1=rad[b.i*3+1]*b.s,r2=rad[b.i*3+2]*b.s,k=max(.02f,p.k*min(1.f,max(r0,max(r1,r2)*1.4f)/.8f));
    float cc=dot(o,o)-b.r*b.r;
    for(int y=max(ya,(int)b.y0);y<min(yb,(int)b.y1+1);y++){for(int x=max(0,(int)b.x0);x<min(W,(int)b.x1+1);x++){
     float zz=z[y*W+x]; if(zz<b.d-b.r)continue;
     float u=(x+.5f+jx-W*.5f)/px,w=-(y+.5f+jy-H*.5f)/px; V d=F+R*u+U*w; d=d*(1.f/sqrtf(1+u*u+w*w));
     float bb=dot(o,d),disc=bb*bb-cc; if(disc<=0)continue; disc=sqrtf(disc); float t0=max(.02f,bb-disc),t1=bb+disc; if(t0>zz||t1<0)continue;
     float T=t0;bool hit=false;float w1=0,w2=0;V a0,a1,a2;float l0,l1=1,l2=1;
     for(int it=0;it<48;it++){V q=d*T; a0=q-o;l0=len(a0);float S=l0-r0;w1=w2=0;
      if(r1>0){a1=q-h1;l1=len(a1);float e=l1-r1;float h=cl(.5f+.5f*(S-e)/k);S=S+(e-S)*h-k*h*(1-h);w1=h;}
      if(r2>0){a2=q-h2;l2=len(a2);float e=l2-r2;float h=cl(.5f+.5f*(S-e)/k);S=S+(e-S)*h-k*h*(1-h);w2=h;w1*=1-h;}
      if(S<.004f+.0004f*T){hit=true;break;} T+=S; if(T>t1||T>zz)break;}
     if(!hit||T>=zz)continue; V nn=a0*((1-w1-w2)/max(l0,1e-4f)); if(w1>0)nn=nn+a1*(w1/l1); if(w2>0)nn=nn+a2*(w2/l2);
     int I=y*W+x;z[I]=T;id[I]=b.i;nn=nn+d*-1e-4f;nr[I]=norm(nn);bl[I]={w1,w2,0};}}}}
  double T2=omp_get_wtime(); V lc=v3(p.lightCol),sk=v3(p.skyAmb),gn=v3(p.gndAmb),rm=v3(p.rim),pt=v3(p.ptPos),pc=v3(p.ptCol);
#pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){int I=y*W+x;float u=(x+.5f+jx-W*.5f)/px,w=-(y+.5f+jy-H*.5f)/px;V d=norm(F+R*u+U*w);V b=bg(p,d);V col;
   if(id[I]<0){col=b;dacc[I]+=1.f/1e4f;}
   else{float T=z[I];V Q=E+d*T,nn=nr[I];int m=id[I];V al=mix(v3(colO+m*3),v3(colH+m*3),ss(.25f,.75f,bl[I].x+bl[I].y));
    // SSAO
    float occ=0;const int NS=6;float rs=hsh(I*73+s*919393+(int)p.seed*7919)*6.2831853f,rr=hsh(I*31+s*7177+17+(int)p.seed*104729);float sr=p.aoR*px/(T*max(.2f,dot(d,F)));sr=min(sr,H*.35f);const float rc=cosf(rs),rn=sinf(rs);
    for(int i=0;i<NS;i++){float q=sqrtf((i+rr)/NS)*sr;int X=x+(int)((rc*RA.c[i]-rn*RA.s[i])*q),Y=y+(int)((rn*RA.c[i]+rc*RA.s[i])*q);if(X<0||Y<0||X>=W||Y>=H)continue;float zz=z[Y*W+X];if(zz>1e8f)continue;
     float uu=(X+.5f+jx-W*.5f)/px,ww=-(Y+.5f+jy-H*.5f)/px;V dd=norm(F+R*uu+U*ww)*zz-d*T;float l=len(dd);float c=dot(dd,nn)/(l+1e-4f);occ+=max(0.f,c-.08f)*ss(p.aoR*2.2f,p.aoR*.6f,l);}
    float ao=cl(1-p.aoStr*occ/NS*2.2f,0.04f,1); 
    float sh=1;if(p.shadowR>0){V o=Q+nn*.12f-fp;float X=(dot(o,lu)+p.shadowR)*ssc,Y=(dot(o,lv)+p.shadowR)*ssc,dd=-dot(o,L);if(X>4&&Y>4&&X<SM-5&&Y<SM-5){float g=0;for(int i=0;i<14;i++){float q=RS.q[i]*5.f;float e=sm[(int)(Y+(rn*RS.c[i]+rc*RS.s[i])*q)*SM+(int)(X+(rc*RS.c[i]-rn*RS.s[i])*q)];g+=dd>e+.15f?0:1;}sh=g/14;}}
    float nl=dot(nn,L),nv=max(0.f,-dot(nn,d));float df=cl((nl+.25f)/1.25f);df*=.3f+.7f*sh;float ss=cl((sh-.3f)/.7f);ss=ss*ss*(3-2*ss);
    V hv=norm(L-d);float h1=max(0.f,dot(nn,hv)),h2=h1*h1,h4=h2*h2,h8=h4*h4,h16=h8*h8,h64=h16*h16*h16*h16,p12=h8*h4,p70=h64*h4*h2;float sp=p70*p.spec*ss*2.2f+p12*p.spec*sh*.18f; float fr=powf(1-nv,3.5f);
    V am=mix(gn,sk,.5f+.5f*nn.y)*ao; V pl{0,0,0};V tp=pt-Q;float pd=len(tp);if(pc.x+pc.y+pc.z>0&&fabsf(emis[m]-.25f)>1e-4f)pl=pc*(cl((dot(nn,tp)/pd+.35f)/1.35f)/(1+pd*pd*.12f))*(.35f+.65f*ao);
    col=al*(am+lc*df+pl)+lc*sp+rm*(fr*(.25f+.75f*ao))+al*emis[m]*(.55f+.45f*nv);
    float fg=expf(-powf(T*p.fogDens,p.fogPow));col=mix(b,col,fg);dacc[I]+=1.f/T;}
   if(!(col.x<1e6f&&col.y<1e6f&&col.z<1e6f))col=b;acc[I]=acc[I]+col;}
  if(getenv("PROF"))fprintf(stderr,"n %zu/%d shadow %.2f raster %.2f shade %.2f\n",v.size(),n,T1-T0,T2-T1,omp_get_wtime()-T2); // glow lines
  if(nseg){const float*sg=segs+(size_t)s*nseg*6;
#pragma omp parallel for schedule(dynamic)
   for(int t=0;t<nt;t++){int ya=t*TH,yb=min(H,ya+TH);for(int i=0;i<nseg;i++){V a=v3(sg+i*6)-E,b=v3(sg+i*6+3)-E;float za=dot(a,F),zb=dot(b,F);if(za<.4f||zb<.4f)continue;
    float ax=W*.5f+dot(a,R)/za*px-jx,ay=H*.5f-dot(a,U)/za*px-jy,bx=W*.5f+dot(b,R)/zb*px-jx,by=H*.5f-dot(b,U)/zb*px-jy;float wd=segc[i*4+3]*px/(.5f*(za+zb));wd=max(wd,.7f);float m=wd*3.2f;
    int x0=max(0,(int)(min(ax,bx)-m)),x1=min(W-1,(int)(max(ax,bx)+m)),y0=max(ya,(int)(min(ay,by)-m)),y1=min(yb-1,(int)(max(ay,by)+m));float dx=bx-ax,dy=by-ay,l2=dx*dx+dy*dy+1e-6f;V c=v3(segc+i*4);float D=.5f*(len(a)+len(b));c=c*expf(-powf(D*p.fogDens,p.fogPow));float la=len(a),lb=len(b);
    for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float t=cl(((x-ax)*dx+(y-ay)*dy)/l2);float ex=x-ax-t*dx,ey=y-ay-t*dy;float r2=(ex*ex+ey*ey)/(wd*wd);if(r2>10)continue;float zz=la+(lb-la)*t;int I=y*W+x;float vis=ss(-.35f,.25f,z[I]-zz);if(vis<=0)continue;acc[I]=acc[I]+c*(vis*(expf(-r2*1.6f)+.25f*expf(-r2*.4f)));}}}}
 }
 float is=1.f/ns;
#pragma omp parallel for
 for(int i=0;i<N;i++){acc[i]=acc[i]*is;dacc[i]=1.f/max(dacc[i]*is,1e-6f);}
 // depth of field (half-res gather)
 if(p.aperture>0){int w=W/2,h=H/2;vector<V>q(w*h);vector<float>co(w*h);float mx=H*.045f;auto coc=[&](float d){return cl(p.aperture*H*(1.f/p.focus-1.f/d),-mx,mx);}; // + = far, - = near
#pragma omp parallel for
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){V c{0,0,0};float d=1e9;for(int j=0;j<2;j++)for(int i=0;i<2;i++){int I=(2*y+j)*W+2*x+i;V a=acc[I];float l=max(a.x,max(a.y,a.z));c=c+a*(1/(1+.15f*l));d=min(d,dacc[I]);}q[y*w+x]=c*.25f;co[y*w+x]=coc(d)*.5f;}
  const int TS=8;int tw=(w+TS-1)/TS,th=(h+TS-1)/TS;vector<float>tm(tw*th,0.f),td(tw*th,0.f);for(int y=0;y<h;y++)for(int x=0;x<w;x++){float&t=tm[y/TS*tw+x/TS];t=max(t,-co[y*w+x]);}
  int rad=(int)ceil(mx*.5f/TS)+1;for(int y=0;y<th;y++)for(int x=0;x<tw;x++){float m=0;for(int j=-rad;j<=rad;j++)for(int i=-rad;i<=rad;i++){int X=x+i,Y=y+j;if(X<0||Y<0||X>=tw||Y>=th)continue;float t=tm[Y*tw+X];if(t>TS*(max(abs(i),abs(j))-1))m=max(m,t);}td[y*tw+x]=m;}
  vector<V>o(w*h);vector<float>al(w*h);const int NT=56;
#pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){float c0=co[y*w+x];float nrd=td[min(th-1,y/TS)*tw+min(tw-1,x/TS)];float r=max(fabsf(c0),nrd);if(r<.7f){o[y*w+x]=q[y*w+x];al[y*w+x]=ss(.25f,.7f,fabsf(c0));continue;}
   float ro=hsh(y*w+x+(int)p.seed*911)*6.28f;V a=q[y*w+x]*(1.f/max(1.f,c0*c0));float wt=1.f/max(1.f,c0*c0);float fgw=c0<0?1:0,cnt=1;const float dc=cosf(ro),dn=sinf(ro);for(int i=0;i<NT;i++){float rr=RD.q[i]*r;int X=x+(int)floorf((dc*RD.c[i]-dn*RD.s[i])*rr+.5f),Y=y+(int)floorf((dn*RD.c[i]+dc*RD.s[i])*rr+.5f);if(X<0||Y<0||X>=w||Y>=h)continue;cnt+=1;float c=co[Y*w+X];float ac=fabsf(c);
     if(c>0&&c>c0+.5f)ac=min(ac,fabsf(c0)); float k=cl(ac-rr+1.f); k/=max(1.f,ac*ac);a=a+q[Y*w+X]*k;wt+=k;if(c<-.7f)fgw+=cl(ac-rr+1.f)*(r*r)/max(1.f,ac*ac);}
   o[y*w+x]=a*(1/wt);al[y*w+x]=max(ss(.25f,.8f,fabsf(c0)),cl(fgw/cnt*1.3f)*ss(.5f,1.2f,nrd));}
  {vector<V>t=o;vector<float>ta=al;
#pragma omp parallel for
  for(int y=1;y<h-1;y++)for(int x=1;x<w-1;x++){int I=y*w+x;if(al[I]<.3f)continue;V c{0,0,0};float a=0,W0=0;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){float k=(i?1:2)*(j?1:2)/16.f;int Q=I+j*w+i;c=c+t[Q]*k;a+=ta[Q]*k;}o[I]=c;al[I]=a;}}
#pragma omp parallel for
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float fx=cl((x-.5f)*.5f,0,w-1.001f),fy=cl((y-.5f)*.5f,0,h-1.001f);int X=fx,Y=fy;fx-=X;fy-=Y;int I=Y*w+X;int dx=X<w-1,dy=Y<h-1?w:0;V c=mix(mix(o[I],o[I+dx],fx),mix(o[I+dy],o[I+dy+dx],fx),fy);float a=(al[I]*(1-fx)+al[I+dx]*fx)*(1-fy)+(al[I+dy]*(1-fx)+al[I+dy+dx]*fx)*fy;acc[y*W+x]=mix(acc[y*W+x],c,a);}
 }
 if(hdrOut)memcpy(hdrOut,acc.data(),N*12);
 if(p.bloom>0){int w=W/4,h=H/4;vector<V>b(w*h);
#pragma omp parallel for
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){V c{0,0,0};for(int j=0;j<4;j++)for(int i=0;i<4;i++)c=c+acc[(4*y+j)*W+4*x+i];c=c*(1/16.f);float l=max(c.x,max(c.y,c.z));b[y*w+x]=c*(max(0.f,l-.55f)/(l+.4f));}
  vector<V>b2=b;blur(b,w,h,H/270.f);blur(b2,w,h,H/54.f);
#pragma omp parallel for
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float fx=cl(x*.25f-.375f,0,w-1.001f),fy=cl(y*.25f-.375f,0,h-1.001f);int X=fx,Y=fy;fx-=X;fy-=Y;int I=Y*w+X;int dx=X<w-1,dy=Y<h-1?w:0;auto S=[&](vector<V>&q){return mix(mix(q[I],q[I+dx],fx),mix(q[I+dy],q[I+dy+dx],fx),fy);};acc[y*W+x]=acc[y*W+x]+(S(b)*.5f+S(b2)*.8f)*p.bloom;}}
#pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V c=acc[y*W+x]*p.exposure;float u=(x+.5f)/W*2-1,w=(y+.5f)/H*2-1;c=c*(1-p.vign*ss(.5f,1.9f,u*u+w*w*.8f));
  auto tm=[](float v){v=max(0.f,v);return cl(v*(2.51f*v+.03f)/(v*(2.43f*v+.59f)+.14f));};V t{tm(c.x),tm(c.y),tm(c.z)};float l=dot(t,V{.3f,.59f,.11f});t=mix(V{l,l,l},t,p.satur);float g=(hsh(y*W+x+(int)p.seed*65537)-.5f)*p.grain+(hsh(y*W+x+77+(int)p.seed*6553)-.5f)/255.f;
  float*tt=&t.x;for(int k=0;k<3;k++)out[(y*W+x)*3+k]=(uint8_t)(cl(GM(tt[k])+g)*255+.5f);}
}
