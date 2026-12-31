// path tracer for glass, liquid helium and other bodies of revolution
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <cstring>
using namespace std;
struct V{float x,y,z;V(float a=0,float b=0,float c=0):x(a),y(b),z(c){}};
#define I static inline
I V operator+(V a,V b){return V(a.x+b.x,a.y+b.y,a.z+b.z);}I V operator-(V a,V b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
I V operator*(V a,float s){return V(a.x*s,a.y*s,a.z*s);}I V operator*(V a,V b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}
I float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}I V cross(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
I V norm(V a){return a*(1/sqrtf(dot(a,a)+1e-20f));}I float mx(V a){return max(a.x,max(a.y,a.z));}
struct Rng{uint32_t s;float u(){s^=s<<13;s^=s>>17;s^=s<<5;return (s>>8)*(1.f/16777216.f);}};
I uint32_t hs(uint32_t a){a^=a>>16;a*=0x7feb352d;a^=a>>15;a*=0x846ca68b;a^=a>>16;return a?a:1;}
// segment of a surface of revolution about a vertical axis. normal side = medium A, other side = medium B
struct Seg{float r0,y0,r1,y1,nr0,ny0,nr1,ny1,mA,mB,mat,s0,s1,fm,c[3],ro;}; // 18
struct Grp{float x,y,z,rmin,rmax,ymin,ymax,i0,i1,flag;};   // bound: centre x,z ; y offset ; flag1: back half only
struct Sph{float c[3],r,mA,mB,mat,col[3],ro;};            // 11
struct Box{float c[3],R[9],d[3],mat,col[3],ro;};          // 20 ; type box
struct Cyl{float a[3],b[3],r,mat,col[3],ro;};             // 12 capsule-less open cylinder
struct L{float c[3],u[3],v[3],e[3],vis;};
struct Par{float t,filmI,rip,ripA,fc[3],env[6],medN[4],medA[12],medE[12],flowv,mode,x0,rough,rt[8];};
struct Hit{float t;V n,ng;int mA,mB,mat;V col;float ro,s,fm,phi;int id;};
struct Scene{const Seg*s;int ns;const Grp*g;int ng;const Sph*sp;int nsp;const Box*b;int nb;const Cyl*c;int nc;const L*l;int nl;const Par*P;};
I float h2(float x,float y){float s=sinf(x*127.1f+y*311.7f)*43758.5453f;return s-floorf(s);}
I float vn(float x,float y){float i=floorf(x),j=floorf(y),f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);return (h2(i,j)*(1-f)+h2(i+1,j)*f)*(1-g)+(h2(i,j+1)*(1-f)+h2(i+1,j+1)*f)*g;}
const float E=2e-4f;
static bool segs(const Scene&S,V o,V d,float&tm,Hit*h,bool opaqueOnly){
  bool any=false;
  for(int gi=0;gi<S.ng;gi++){const Grp&G=S.g[gi];double ox=o.x-G.x,oy=o.y-G.y,oz=o.z-G.z,dx=d.x,dy=d.y,dz=d.z;
    double A=dx*dx+dz*dz,B=ox*dx+oz*dz,C=ox*ox+oz*oz;
    // bound
    {double t0=0,t1=tm;if(fabs(dy)>1e-9){double a=(G.ymin-1e-4-oy)/dy,b=(G.ymax+1e-4-oy)/dy;if(a>b)swap(a,b);t0=max(t0,a);t1=min(t1,b);}else if(oy<G.ymin-1e-4||oy>G.ymax+1e-4)continue;
     if(A>1e-12){double q=B*B-A*(C-(double)G.rmax*G.rmax*1.0002);if(q<0)continue;q=sqrt(q);t0=max(t0,(-B-q)/A);t1=min(t1,(-B+q)/A);}else if(C>G.rmax*G.rmax*1.0002)continue;if(t0>t1)continue;}
    for(int i=(int)G.i0;i<(int)G.i1;i++){const Seg&q=S.s[i];if(opaqueOnly&&q.mat==2)continue;double hy=q.y1-q.y0,hr=q.r1-q.r0;double T[2];int n=0;
      if(fabs(hy)<1e-7){if(fabs(dy)<1e-9)continue;T[n++]=(q.y0-oy)/dy;}
      else {double k=hr/hy,r0=q.r0+(oy-q.y0)*k,kd=k*dy;double a=A-kd*kd,b=B-r0*kd,c=C-r0*r0;
        if(fabs(a)<1e-12){if(fabs(b)<1e-12)continue;T[n++]=-c/(2*b);}else{double D=b*b-a*c;if(D<0)continue;D=sqrt(D);double w=b>0?-b-D:-b+D;T[n++]=w/a;if(fabs(w)>1e-300)T[n++]=c/w;}}
      for(int k=0;k<n;k++){double t=T[k];if(!(t>E&&t<tm))continue;double x=ox+dx*t,y=oy+dy*t,z=oz+dz*t,r=sqrt(x*x+z*z);double u;
        if(fabs(hy)<1e-7){u=(r-q.r0)/hr;}else u=(y-q.y0)/hy;if(u<0||u>=1.0000001)continue;if(fabs(hy)>1e-7&&q.r0+hr*u<0)continue;if(G.flag==1&&z>0)continue;
        if(!h){tm=t;return true;}
        tm=t;any=true;float f=u;float nr=q.nr0+(q.nr1-q.nr0)*f,ny=q.ny0+(q.ny1-q.ny0)*f;float ir=r>1e-9?1/r:0;
        h->t=t;h->n=norm(V(x*ir*nr,ny,z*ir*nr));h->ng=h->n;h->mA=q.mA;h->mB=q.mB;h->mat=q.mat;h->col=V(q.c[0],q.c[1],q.c[2]);h->ro=q.ro;h->s=q.s0+(q.s1-q.s0)*f;h->fm=q.fm;h->phi=atan2(z,x);h->id=gi;
      }}}
  return any;}
I V env(const Par&P,V d){float u=d.y*.5f+.5f;V c=V(P.env[0],P.env[1],P.env[2])*(1-u)+V(P.env[3],P.env[4],P.env[5])*u;float g=expf(-3.2f*(1+d.z)-5.f*(d.y+.05f)*(d.y+.05f)-2.f*(d.x+.1f)*(d.x+.1f));return c+V(.030f,.060f,.105f)*(g*P.rough);}
static bool world(const Scene&S,V o,V d,float&tm,Hit*h,bool op){
  bool any=segs(S,o,d,tm,h,op);if(any&&!h)return true;
  for(int i=0;i<S.nsp;i++){const Sph&q=S.sp[i];if(op&&q.mat==2)continue;V c=o-V(q.c[0],q.c[1],q.c[2]);float b=dot(c,d),D=b*b-dot(c,c)+q.r*q.r;if(D<0)continue;D=sqrtf(D);float t=-b-D;if(t<E)t=-b+D;if(t<E||t>tm)continue;if(!h)return true;tm=t;any=true;h->t=t;h->n=(c+d*t)*(1/q.r);h->ng=h->n;h->mA=q.mA;h->mB=q.mB;h->mat=q.mat;h->col=V(q.col[0],q.col[1],q.col[2]);h->ro=q.ro;h->fm=0;h->id=1000+i;}
  for(int i=0;i<S.nb;i++){const Box&p=S.b[i];V q=o-V(p.c[0],p.c[1],p.c[2]);const float*R=p.R;float A[3],D[3];for(int k=0;k<3;k++){A[k]=R[k*3]*q.x+R[k*3+1]*q.y+R[k*3+2]*q.z;D[k]=R[k*3]*d.x+R[k*3+1]*d.y+R[k*3+2]*d.z;}
    float t0=-1e9,t1=1e9;int f0=0,f1=0;bool ok=true;for(int k=0;k<3&&ok;k++){if(fabsf(D[k])<1e-9f){if(fabsf(A[k])>p.d[k])ok=false;continue;}float iv=1/D[k],u=(-p.d[k]-A[k])*iv,w=(p.d[k]-A[k])*iv;int fu=k*2,fw=k*2+1;if(u>w){swap(u,w);swap(fu,fw);}if(u>t0){t0=u;f0=fu;}if(w<t1){t1=w;f1=fw;}}
    if(!ok||t0>t1)continue;float t=t0;int f=f0;if(t<E){t=t1;f=f1;}if(t<E||t>tm)continue;if(!h)return true;tm=t;any=true;int k=f/2;float s=(f&1)?1:-1;h->t=t;h->n=V(R[k*3]*s,R[k*3+1]*s,R[k*3+2]*s);h->ng=h->n;h->mA=h->mB=0;h->mat=p.mat;h->col=V(p.col[0],p.col[1],p.col[2]);h->ro=p.ro;h->fm=0;h->id=2000+i;h->phi=-(o.z+d.z*t)/4243.f;h->s=o.x+d.x*t+(o.z+d.z*t)*(o.z+d.z*t)/8486.f;}
  for(int i=0;i<S.nc;i++){const Cyl&p=S.c[i];V a(p.a[0],p.a[1],p.a[2]),b(p.b[0],p.b[1],p.b[2]);V ax=b-a;float ln=sqrtf(dot(ax,ax));ax=ax*(1/ln);V q=o-a;float da=dot(d,ax),qa=dot(q,ax);V dp=d-ax*da,qp=q-ax*qa;float A=dot(dp,dp),B=dot(dp,qp),C=dot(qp,qp)-p.r*p.r,D=B*B-A*C;if(D<0||A<1e-12f)continue;D=sqrtf(D);for(int s=-1;s<2;s+=2){float t=(-B+s*D)/A;if(t<E||t>tm)continue;float w=qa+da*t;if(w<0||w>ln)continue;if(!h)return true;tm=t;any=true;h->t=t;h->n=norm(qp+dp*t);h->ng=h->n;h->mA=h->mB=0;h->mat=p.mat;h->col=V(p.col[0],p.col[1],p.col[2]);h->ro=p.ro;h->fm=0;h->id=3000+i;h->phi=-(o.z+d.z*t)/4243.f;h->s=atan2f(h->n.y,h->n.x)*p.r;break;}}
  return any;}
static void basis(V n,V&t,V&b){t=fabsf(n.x)>.5f?norm(cross(n,V(0,1,0))):norm(cross(n,V(1,0,0)));b=cross(n,t);}
static V trace(const Scene&S,V o,V d,Rng&r,V*alb,V*nor){
  const Par&P=*S.P;V thr(1,1,1),L0(0,0,0);bool spec=true,first=true,noL=false;int depth=P.mode==3?5:16;int diff=0;
  for(int b=0;b<depth;b++){Hit h;float tm=1e9;bool hit=world(S,o,d,tm,&h,false);
    int li=-1;float lt=hit?h.t:1e9;if(spec&&!noL)for(int i=0;i<S.nl;i++){const ::L&l=S.l[i];if(b==0&&!l.vis)continue;V u(l.u[0],l.u[1],l.u[2]),v(l.v[0],l.v[1],l.v[2]),n=cross(u,v);float dn=dot(d,n);if(fabsf(dn)<1e-9f)continue;V c=V(l.c[0],l.c[1],l.c[2])-o;float t=dot(c,n)/dn;if(t<1e-3f||t>lt)continue;V x=d*t-c;float a=dot(x,u)/dot(u,u),e=dot(x,v)/dot(v,v);if(fabsf(a)>1||fabsf(e)>1)continue;lt=t;li=i;}
    if(li>=0){float so=1;{const ::L&l=S.l[li];V u(l.u[0],l.u[1],l.u[2]),v(l.v[0],l.v[1],l.v[2]);V x=o+d*lt-V(l.c[0],l.c[1],l.c[2]);float a=fabsf(dot(x,u)/dot(u,u)),e=fabsf(dot(x,v)/dot(v,v));so=min(1.f,(1-a)*4)*min(1.f,(1-e)*4);if(l.vis>=2)so=1;}
      L0=L0+thr*V(S.l[li].e[0],S.l[li].e[1],S.l[li].e[2])*so;if(first){*alb=V(1,1,1);*nor=V(0,0,0);}return L0;}
    if(!hit){L0=L0+thr*env(P,d);if(first){*alb=V(0,0,0);*nor=V(0,0,0);}return L0;}
    V x=o+d*h.t,n=h.n;bool in=dot(d,h.n)>0; // in: ray is on side B
    int m0=in?h.mB:h.mA,m1=in?h.mA:h.mB;
    if(m0){float t=h.t;V a(expf(-t*P.medA[m0*3]),expf(-t*P.medA[m0*3+1]),expf(-t*P.medA[m0*3+2]));L0=L0+thr*V(P.medE[m0*3],P.medE[m0*3+1],P.medE[m0*3+2])*min(t,6.f);thr=thr*a;}
    if(h.fm>0&&P.filmI>0){float c=fabsf(dot(d,h.n));float s=h.s,ph=h.phi;float w=0;float a=ph/6.2831853f;
      for(int k=0;k<3;k++){float f=k==0?9:k==1?21:47;float sc=k==0?1.3f:k==1?2.6f:5.f;float xx=(a+.5f)*f;float i0=floorf(xx),fr=xx-i0;fr=fr*fr*(3-2*fr);float q=(s-P.flowv*P.t)*sc;auto N=[&](float i){i=fmodf(i+f,f);float y=q+h2(i,k*7.f)*90;float j=floorf(y),g=y-j;g=g*g*(3-2*g);return h2(i,j)*(1-g)+h2(i,j+1)*g;};w+=(N(i0)*(1-fr)+N(i0+1)*fr)*(k==0?.45f:k==1?.33f:.22f);}
      w=.12f+2.6f*powf(max(0.f,(w-.30f)*1.7f),2.5f);float g=1/max(c,.14f);L0=L0+thr*V(P.fc[0],P.fc[1],P.fc[2])*(P.filmI*h.fm*w*g);}
    if(h.mat==9){L0=L0+thr*h.col;if(first){*alb=V(1,1,1);*nor=V(0,0,0);}return L0;}
    bool flat=(h.mat==7&&x.x*x.x+x.z*x.z>2.f)||(h.mat==3&&h.n.y>.95f&&x.y<0);if(h.mat==7||h.mat==8){ // free liquid surface: ripples (7 rings about axis, 8 random boiling)
      float gx=0,gz=0;if(h.mat==7){float dx=x.x-P.x0,dz=x.z,rr=sqrtf(dx*dx+dz*dz)+1e-4f;float g=0;for(int k=0;k<4;k++){float age=P.rt[k*2],am=P.rt[k*2+1];if(am<=0)continue;float R=age;float q=(rr-R)/(.10f+.06f*R);g+=am*sinf(rr*26-R*26)*expf(-q*q*.5f)/(1+R*1.2f);}gx=g*dx/rr;gz=g*dz/rr;}
      float a=P.ripA;if(a>0){float t=P.t;for(int k=0;k<3;k++){float f=2.2f*(1<<k);gx+=a*(vn(x.x*f+t*2.1f,x.z*f-t*1.3f)-.5f);gz+=a*(vn(x.x*f-t*1.7f+31,x.z*f+t*1.9f)-.5f);}}
      n=norm(h.n+V(-gx,0,-gz));h.mat=2;}
    if(first){*nor=n;*alb=h.mat==2?V(1,1,1):h.mat==1?h.col:h.col+V(.04f,.04f,.04f);first=false;}
    if(h.mat==2){ if(m0==m1){o=x+d*E;first=true;continue;}
      V nn=in?n*-1.f:n;float c=-dot(d,nn);if(c<0.001f)c=.001f;float a=P.medN[m0],bb=P.medN[m1],et=a/bb;float k=1-et*et*(1-c*c);float F=1;V td;if(k>0){float ct=sqrtf(k);td=d*et+nn*(et*c-ct);float rs=(a*c-bb*ct)/(a*c+bb*ct),rp=(a*ct-bb*c)/(a*ct+bb*c);F=.5f*(rs*rs+rp*rp);}
      float pr=k>0?(b<2?max(F,.25f*(F>.002f)):F):1;if(pr>1)pr=1;
      noL=false;if(r.u()<pr){thr=thr*(F/pr);d=d+nn*(2*c);noL=flat;}else{thr=thr*((1-F)/(1-pr));d=td;}d=norm(d);o=x+d*E;spec=true;if(b>5){float q=min(.97f,mx(thr));if(r.u()>q)return L0;thr=thr*(1/q);}continue;}
    first=false;V hn=h.ng;if(in){n=n*-1.f;hn=hn*-1.f;}V col=h.col;float ro=h.ro;int m=h.mat;
    if(m==4){float a=vn(x.x*34+x.z*11,x.y*34)*.5f+vn(x.x*80,x.y*80+x.z*70)*.5f;col=col*(.62f+.6f*a);n=norm(n+V(vn(x.x*60,x.y*60)-.5f,vn(x.z*60,x.y*60)-.5f,vn(x.x*60+9,x.z*60)-.5f)*.5f);m=3;ro=.8f;} // ceramic
    if(m==5){ // concrete tunnel
      float a=vn(h.s*3,h.phi*4243*1.2f)*.6f+vn(h.s*13,h.phi*4243*5)*.4f;col=col*(.6f+.6f*a);m=0;}
    if(m==6){ // blue magnet with joints each 15.7 m
      float zz=h.phi*4243.f/15.66f+.42f;float f=(zz-floorf(zz))*15.66f;if(f<.9f){col=V(.55f,.56f,.58f);ro=.3f;float w=sinf(f*60);n=norm(n+V(0,0,w*.25f*(f>.2f&&f<.7f)));m=1;}else{if((f>1.5f&&f<1.62f)||(f>15.0f&&f<15.12f))col=V(.75f,.75f,.75f);m=3;}}
    bool sp=false;float pr=1;
    if(m==1)sp=true;else if(m==3){float c=max(0.f,-dot(n,d));float F=.04f+.96f*powf(1-c,5)*(1-ro*.8f);float ps=min(.8f,max(.25f,F*4));if(r.u()<ps){sp=true;pr=F/ps;}else pr=(1-F)/(1-ps);}
    thr=thr*pr;
    if(sp){float a=ro*ro;float u1=r.u(),u2=r.u()*6.2831853f;float ct=sqrtf((1-u1)/(1+(a*a-1)*u1)),st=sqrtf(max(0.f,1-ct*ct));V t,bt;basis(n,t,bt);V hh=norm(t*(st*cosf(u2))+bt*(st*sinf(u2))+n*ct);V nd=d-hh*(2*dot(d,hh));if(dot(nd,hn)<=0)nd=nd-hn*(2*dot(nd,hn));if(m==1){float c=max(0.f,dot(nd,hh));thr=thr*(col+(V(1,1,1)-col)*powf(1-c,5));}d=norm(nd);o=x+hn*E;spec=true;noL=flat;}
    else{thr=thr*col;V on=x+hn*E;
      if(S.nl){int i=min(S.nl-1,(int)(r.u()*S.nl));const ::L&l=S.l[i];V u(l.u[0],l.u[1],l.u[2]),v(l.v[0],l.v[1],l.v[2]);V y=V(l.c[0],l.c[1],l.c[2])+u*(2*r.u()-1)+v*(2*r.u()-1);V w=y-on;float D2=dot(w,w),D=sqrtf(D2);w=w*(1/D);float cn=dot(w,n);V ln=cross(u,v);float ar=4*sqrtf(dot(ln,ln));float cl=fabsf(dot(w,norm(ln)));float tt=D-1e-3f;if(cn>0&&!world(S,on,w,tt,0,true))L0=L0+thr*V(l.e[0],l.e[1],l.e[2])*(cn*cl*ar/max(D2,.02f)*.3183099f*S.nl);}
      float u1=r.u(),u2=r.u()*6.2831853f,s=sqrtf(u1);V t,bt;basis(n,t,bt);d=norm(t*(s*cosf(u2))+bt*(s*sinf(u2))+n*sqrtf(1-u1));if(dot(d,hn)<=0)d=d-hn*(2*dot(d,hn));o=on;spec=false;if(++diff>3)break;}
    if(b>2){float q=min(.95f,mx(thr));if(r.u()>q)break;thr=thr*(1/q);}
  }
  return L0;}
extern "C" void render(int W,int H,int spp,int seed,const float*cam,const Seg*s,int ns,const Grp*g,int ng,const Sph*sp,int nsp,const Box*bx,int nb,const Cyl*cy,int nc,const L*l,int nl,const Par*P,float*out,float*alb,float*nor){
  Scene S{s,ns,g,ng,sp,nsp,bx,nb,cy,nc,l,nl,P};V p(cam[0],cam[1],cam[2]),R(cam[3],cam[4],cam[5]),U(cam[6],cam[7],cam[8]),F(cam[9],cam[10],cam[11]);float fl=cam[12],foc=cam[13],ap=cam[14],cv=cam[15];
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){V a,al,no;uint32_t bh=hs(x*73856093u^y*19349663u^seed*83492791u);
    for(int q=0;q<spp;q++){Rng r{hs(bh+q*2654435761u)};r.u();float jx=q*.7549f+(bh&1023)/1024.f,jy=q*.5698f+((bh>>10)&1023)/1024.f;jx-=floorf(jx);jy-=floorf(jy);
      float sx=(x+jx-W*.5f)/(H*.5f),sy=(H*.5f-y-jy)/(H*.5f);V d=R*(sx/fl)+U*(sy/fl)+F,o=p;if(ap>0){float rr=ap*sqrtf(r.u()),th=r.u()*6.2831853f;V fp=p+d*foc;o=p+R*(rr*cosf(th))+U*(rr*sinf(th));d=fp-o;}d=norm(d);
      V A,N;V c=trace(S,o,d,r,&A,&N);if(!(mx(c)<1e9f)||c.x!=c.x)c=V();float mm=mx(c);if(mm>cv)c=c*(cv/mm);a=a+c;al=al+A;no=no+N;}
    float k=1.f/spp;int i=(y*W+x)*3;out[i]=a.x*k;out[i+1]=a.y*k;out[i+2]=a.z*k;alb[i]=al.x*k;alb[i+1]=al.y*k;alb[i+2]=al.z*k;nor[i]=no.x*k;nor[i+1]=no.y*k;nor[i+2]=no.z*k;}}
