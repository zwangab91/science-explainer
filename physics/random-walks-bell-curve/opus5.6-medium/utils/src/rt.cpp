// Small path tracer on Embree 4. Meshes are registered once; each frame gives instances (two transforms for motion blur) and balls.
#include <embree4/rtcore.h>
#include <cmath>
#include <cstdint>
#include <vector>
#include <cstring>
#include <algorithm>
using namespace std;typedef float F;
struct V{F x,y,z;V(F a=0,F b=0,F c=0):x(a),y(b),z(c){}V operator+(V o)const{return{x+o.x,y+o.y,z+o.z};}V operator-(V o)const{return{x-o.x,y-o.y,z-o.z};}V operator*(F k)const{return{x*k,y*k,z*k};}V operator*(V o)const{return{x*o.x,y*o.y,z*o.z};}V operator-()const{return{-x,-y,-z};}};
static inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline V cr(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}static inline V nz(V a){return a*(1/sqrtf(dot(a,a)+1e-30f));}
static inline V mx(V a,V b,F t){return a*(1-t)+b*t;}static inline F lum(V a){return .3f*a.x+.6f*a.y+.1f*a.z;}static inline F cl(F x,F a=0,F b=1){return min(b,max(a,x));}
struct Rng{uint64_t s;F operator()(){s=s*6364136223846793005ULL+1442695040888963407ULL;uint32_t x=((s>>18u)^s)>>27u,r=s>>59u;x=(x>>r)|(x<<((-r)&31));return x*2.3283064e-10f*.9999999f;}};
static inline F hs(int x,int y,int z){uint32_t h=x*374761393u+y*668265263u+z*2147483647u*3u+z*1274126177u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffffff)/16777216.f;}
static F no(V p){int i=floorf(p.x),j=floorf(p.y),k=floorf(p.z);F u=p.x-i,v=p.y-j,w=p.z-k;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);F r=0;for(int a=0;a<8;a++)r+=hs(i+(a&1),j+(a>>1&1),k+(a>>2))*((a&1)?u:1-u)*((a>>1&1)?v:1-v)*((a>>2)?w:1-w);return r;}
static F fbm(V p,int o=4){F r=0,a=.5;for(int i=0;i<o;i++){r+=a*no(p);p=p*2.03f+V(3.1,1.7,9.2);a*=.5;}return r;}
struct Tex{int w,h;vector<F>d;V at(F u,F v)const{u-=floorf(u);v=cl(v,0,.99999f);F x=u*w-.5f,y=v*h-.5f;int i=floorf(x),j=floorf(y);F a=x-i,b=y-j;auto g=[&](int p,int q){p=(p%w+w)%w;q=min(h-1,max(0,q));const F*c=&d[(q*w+p)*4];return V(c[0],c[1],c[2]);};return mx(mx(g(i,j),g(i+1,j),a),mx(g(i,j+1),g(i+1,j+1),a),b);}
 F al(F u,F v)const{u-=floorf(u);int p=min(w-1,int(u*w)),q=min(h-1,max(0,int(v*h)));return d[(q*w+p)*4+3];}};
struct Mesh{RTCScene sc;vector<F>n,uv;vector<unsigned>ix;};
static RTCDevice dev=nullptr;static vector<Mesh>ME;static vector<Tex>TX;
extern "C" int add_mesh(int nv,const F*p,const F*n,const F*uv,int nt,const unsigned*ix){if(!dev)dev=rtcNewDevice("threads=1,set_affinity=0");Mesh m;m.n.assign(n,n+nv*3);m.uv.assign(uv,uv+nv*2);m.ix.assign(ix,ix+nt*3);m.sc=rtcNewScene(dev);RTCGeometry g=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_TRIANGLE);
 memcpy(rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,12,nv),p,nv*12);memcpy(rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,12,nt),ix,nt*12);rtcCommitGeometry(g);rtcAttachGeometry(m.sc,g);rtcReleaseGeometry(g);rtcCommitScene(m.sc);ME.push_back(m);return ME.size()-1;}
extern "C" int add_tex(int w,int h,const F*d){Tex t;t.w=w;t.h=h;t.d.assign(d,d+w*h*4);TX.push_back(t);return TX.size()-1;}
extern "C" void set_tex(int i,const F*d){TX[i].d.assign(d,d+TX[i].w*TX[i].h*4);}
// material: 0 type(0 diffuse+coat,1 metal,2 emit,3 wood,4 die,5 felt,6 brushed metal,7 cutout texture,8 coin tower,9 paper ground) 1-3 colour 4 rough 5 coat 6 tex 7.. extra(6)
const int MS=14;struct Hit{V p,n,ng,c;F ro,coat;int metal;V em;bool cut;};
struct Inst{int me,ma;F t0[12],t1[12];};
static const F PIP[6][13]={{1,0,0},{2,-1,-1,1,1},{3,-1,-1,0,0,1,1},{4,-1,-1,1,1,-1,1,1,-1},{5,-1,-1,1,1,-1,1,1,-1,0,0},{6,-1,-1,-1,0,-1,1,1,-1,1,0,1,1}};
static V xp(const F*m,V p){return{m[0]*p.x+m[1]*p.y+m[2]*p.z+m[3],m[4]*p.x+m[5]*p.y+m[6]*p.z+m[7],m[8]*p.x+m[9]*p.y+m[10]*p.z+m[11]};}
static V xn(const F*m,V n){ // inverse-transpose of a rotation times scale: cofactor matrix
 V a(m[0],m[4],m[8]),b(m[1],m[5],m[9]),c(m[2],m[6],m[10]);F s=dot(cr(a,b),c)<0?-1:1;return nz((cr(b,c)*n.x+cr(c,a)*n.y+cr(a,b)*n.z)*s);}
static V env(const F*e,V d){ // e[0]: -1 gradient (3 zenith,3 horizon,3 ground) else texture id, lat-long
 if(e[0]>=0){F u=atan2f(d.x,-d.z)/6.2831853f+.5f,v=acosf(cl(d.y,-1,1))/3.14159265f;return TX[(int)e[0]].at(u,v)*e[1];}
 V z(e[1],e[2],e[3]),h(e[4],e[5],e[6]),g(e[7],e[8],e[9]);return d.y>0?mx(h,z,powf(d.y,.6f)):mx(h,g,powf(-d.y,.5f));}
struct Bs{V T,B;};static Bs bas(V n){V a=fabsf(n.x)>.7f?V(0,1,0):V(1,0,0);V t=nz(cr(a,n));return{t,cr(n,t)};}
static F D(F nh,F a){F a2=a*a,q=nh*nh*(a2-1)+1;return a2/(3.14159265f*q*q);}static F G1(F c,F a){return 2*c/(c+sqrtf(a*a+(1-a*a)*c*c));}
static V bsdf(const Hit&h,V o,V i,F&pdf){F no_=dot(h.n,o),ni=dot(h.n,i);pdf=0;if(ni<=0||no_<=0)return V();V m=nz(o+i);F nh=dot(h.n,m),oh=max(1e-4f,dot(o,m)),a=max(.0025f,h.ro*h.ro);F d=D(nh,a),g=G1(ni,a)*G1(no_,a),f5=powf(1-oh,5);
 F ps=d*nh/(4*oh);if(h.metal){V f=h.c+(V(1,1,1)-h.c)*f5;pdf=ps;return f*(d*g/(4*no_));}
 F f=(.04f+.96f*f5)*h.coat;F ks=h.coat>0?.3f:0;pdf=ks*ps+(1-ks)*ni/3.14159265f;return h.c*((1-f)*ni/3.14159265f)+V(1,1,1)*(f*d*g/(4*no_));}
extern "C" void render(int W,int H,int spp,uint64_t seed,const F*c,const F*mats,int nmat,const F*inst,int ni,const F*b0,const F*b1,const int*bm,int nb,const F*li,int nl,const F*en,int maxb,F*out,F*alb,F*nor){
 if(!dev)dev=rtcNewDevice("threads=1,set_affinity=0");RTCScene sc=rtcNewScene(dev);
 for(int i=0;i<ni;i++){const F*q=inst+i*26;RTCGeometry g=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_INSTANCE);rtcSetGeometryInstancedScene(g,ME[(int)q[0]].sc);rtcSetGeometryTimeStepCount(g,2);rtcSetGeometryTransform(g,0,RTC_FORMAT_FLOAT3X4_ROW_MAJOR,q+2);rtcSetGeometryTransform(g,1,RTC_FORMAT_FLOAT3X4_ROW_MAJOR,q+14);rtcCommitGeometry(g);rtcAttachGeometryByID(sc,g,i);rtcReleaseGeometry(g);}
 if(nb){RTCGeometry g=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_SPHERE_POINT);rtcSetGeometryTimeStepCount(g,2);memcpy(rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT4,16,nb),b0,nb*16);memcpy(rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,1,RTC_FORMAT_FLOAT4,16,nb),b1,nb*16);rtcCommitGeometry(g);rtcAttachGeometryByID(sc,g,ni);rtcReleaseGeometry(g);}
 rtcCommitScene(sc);V cp(c[0],c[1],c[2]),cR(c[3],c[4],c[5]),cU(c[6],c[7],c[8]),cF(c[9],c[10],c[11]);F foc=c[12],fd=c[13],ap=c[14],clampv=c[15];
 // lights: centre3 halfu3 halfv3 emit3 visible
 auto lhit=[&](V o,V d,F tmax,V&e,F&pdf,bool cam)->F{F best=tmax;pdf=0;for(int l=0;l<nl;l++){const F*q=li+l*13;V C(q[0],q[1],q[2]),u(q[3],q[4],q[5]),v(q[6],q[7],q[8]),n=cr(u,v);F A=4*sqrtf(dot(n,n));n=nz(n);F dn=dot(d,n);if(dn>=-1e-5f)continue;F t=dot(C-o,n)/dn;if(t<1e-4f||t>=best)continue;V p=o+d*t-C;F a=dot(p,u)/dot(u,u),b=dot(p,v)/dot(v,v);if(fabsf(a)>1||fabsf(b)>1)continue;if(cam&&q[12]<.5f)continue;best=t;F ed=min(1.f,min(1-fabsf(a),1-fabsf(b))*4+.15f);e=V(q[9],q[10],q[11])*ed;pdf=t*t/(-dn*A)/nl;}return best;};
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V S,SA,SN;Rng r{seed*0x9E3779B97F4A7C15ULL^((uint64_t)(y*W+x)*0xD1B54A32D192ED03ULL)};r();r();
  for(int s=0;s<spp;s++){F sx=(x+r())/W*2-1,sy=1-(y+r())/H*2,tm=(s+r())/spp;V d=nz(cR*(sx*W/H/foc)+cU*(sy/foc)+cF),o=cp;if(ap>0){V P=cp+d*(fd/dot(d,cF));F a=6.2831853f*r(),q=ap*sqrtf(r());o=cp+cR*(q*cosf(a))+cU*(q*sinf(a));d=nz(P-o);}
   V L,T(1,1,1);F pb=0;bool spec=true,first=true;int bounce=0;
   for(int step=0;step<maxb+6&&bounce<=maxb;step++){
    RTCRayHit q;q.ray={o.x,o.y,o.z,1e-4f*(1+fabsf(o.x)*.0001f),d.x,d.y,d.z,tm,1e9f,(unsigned)-1,0,0};q.hit.geomID=RTC_INVALID_GEOMETRY_ID;q.hit.instID[0]=RTC_INVALID_GEOMETRY_ID;rtcIntersect1(sc,&q);V le;F lp;F t=lhit(o,d,q.ray.tfar,le,lp,bounce==0);
    if(t<q.ray.tfar){F w=1;if(!spec)w=pb*pb/(pb*pb+lp*lp);V k=T*le*w;F m=max(k.x,max(k.y,k.z));if(bounce>0&&m>clampv)k=k*(clampv/m);L=L+k;if(first){SA=SA+V(1,1,1);first=false;}break;}
    if(q.hit.geomID==RTC_INVALID_GEOMETRY_ID){V e=env(en,d);L=L+T*e;if(first){SA=SA+V(cl(e.x),cl(e.y),cl(e.z));first=false;}break;}
    Hit h;h.metal=0;h.em=V();h.cut=false;h.p=o+d*q.ray.tfar;const F*m;V lpn,lpp;F uu=0,vv=0;
    if(q.hit.instID[0]==RTC_INVALID_GEOMETRY_ID){int i=q.hit.primID;m=mats+bm[i]*MS;V ce(b0[i*4]*(1-tm)+b1[i*4]*tm,b0[i*4+1]*(1-tm)+b1[i*4+1]*tm,b0[i*4+2]*(1-tm)+b1[i*4+2]*tm);h.n=h.ng=nz(h.p-ce);lpp=h.p-ce;}
    else{int ii=q.hit.instID[0];const F*iq=inst+ii*26;const Mesh&M=ME[(int)iq[0]];m=mats+(int)iq[1]*MS;F X[12];for(int k=0;k<12;k++)X[k]=iq[2+k]*(1-tm)+iq[14+k]*tm;const unsigned*ix=&M.ix[q.hit.primID*3];F u=q.hit.u,v=q.hit.v,w=1-u-v;V n;for(int k=0;k<3;k++){F ww=k==0?w:k==1?u:v;const F*nn=&M.n[ix[k]*3];n=n+V(nn[0],nn[1],nn[2])*ww;uu+=M.uv[ix[k]*2]*ww;vv+=M.uv[ix[k]*2+1]*ww;}
     lpn=nz(n);h.n=xn(X,lpn);h.ng=xn(X,V(q.hit.Ng_x,q.hit.Ng_y,q.hit.Ng_z));
     // object-space point
     V a(X[0],X[4],X[8]),b(X[1],X[5],X[9]),cc(X[2],X[6],X[10]),pp=h.p-V(X[3],X[7],X[11]);F de=dot(cr(a,b),cc);lpp=V(dot(cr(b,cc),pp)/de,dot(cr(cc,a),pp)/de,dot(cr(a,b),pp)/de);}
    int ty=m[0];h.c=V(m[1],m[2],m[3]);h.ro=m[4];h.coat=m[5];
    if(ty==7){const Tex&tx=TX[(int)m[6]];if(tx.al(uu,1-vv)<.5f){o=h.p+d*2e-4f;continue;}h.c=h.c*tx.at(uu,1-vv);}
    else if(m[6]>=0&&ty!=8)h.c=h.c*TX[(int)m[6]].at(uu,1-vv);
    if(ty==1||ty==6||ty==8)h.metal=1;
    if(ty==2){h.em=h.c;h.c=V();}
    if(ty==3){V p=h.p*m[7];p.x*=.12f;F g=fbm(V(p.x*1.f,p.y*3.f,p.z*3.f),4);F ring=.5f+.5f*sinf(g*38+p.y*2.f);F fi=no(V(p.x*8,p.y*90,p.z*90));h.c=mx(h.c*.55f,h.c*1.25f,ring*.6f+fi*.4f);h.ro=cl(h.ro+.12f*(fi-.5f),.05f,1);}
    if(ty==5){F f=no(h.p*m[7])*.5f+no(h.p*(m[7]*2.3f))*.5f;h.c=h.c*(.72f+.56f*f);h.n=nz(h.n+V(no(h.p*m[7]+V(7,0,0))-.5f,0,no(h.p*m[7]+V(0,9,0))-.5f)*.5f);}
    if(ty==6){Bs b=bas(h.n);F k=no(V(lpp.x*m[7],lpp.y*m[8],lpp.z*m[9]))-.5f;h.n=nz(h.n+b.T*(k*.10f)+b.B*(k*.10f));h.ro+=.1f*fabsf(k);}
    if(ty==8){ // tower of coins: y in coin units, grooves between coins and reeded edges
     F th=atan2f(h.p.z-m[9],h.p.x-m[8]);F yy=h.p.y/m[7];F f=yy-floorf(yy);int id=floorf(yy);F ed=min(f,1-f);F g=cl((.12f-ed)/.12f);V rad=nz(V(cosf(th),0,sinf(th)));F jit=hs(id,3,1)-.5f;F re=sinf((th+jit*6)*60);h.n=nz(h.n+V(0,(f<.5f?-1:1)*g*1.6f,0)+cr(V(0,1,0),rad)*(re*.35f));h.c=h.c*(1-.75f*g)*(.85f+.3f*hs(id,1,2));h.ro=.28f;}
    if(ty==4){ // die, cube of half size 1 in object space; faces +x..-z carry m[7..12]
     V a(fabsf(lpp.x),fabsf(lpp.y),fabsf(lpp.z));int ax=a.x>a.y?(a.x>a.z?0:2):(a.y>a.z?1:2);F sg=(ax==0?lpp.x:ax==1?lpp.y:lpp.z)>0?1:-1;int fc=ax*2+(sg<0);int k=m[7+fc];F pu=ax==0?lpp.y:lpp.x,pv=ax==2?lpp.y:lpp.z;const F*P=PIP[k-1];F rr=k==1?.27f:.175f;
     for(int i=0;i<(int)P[0];i++){F du=pu-P[1+2*i]*.5f,dv=pv-P[2+2*i]*.5f,dd=sqrtf(du*du+dv*dv);if(dd<rr){F e=cl((rr-dd)/(.1f*rr));V in=ax==0?V(0,du,dv):ax==1?V(du,0,dv):V(du,dv,0);V nn=nz(lpn-in*(.9f/rr*e*(dd/rr)*.8f));h.n=xn(inst+q.hit.instID[0]*26+2,nn);V pc(m[13],m[13],m[13]*.95f);h.c=mx(h.c,pc,e);h.ro=.25f;break;}}}
    if(ty==9){F f=fbm(h.p*m[7],4);h.c=h.c*(.8f+.4f*f);}
    if(dot(h.ng,d)>0)h.ng=-h.ng;if(dot(h.n,h.ng)<0)h.n=-h.n;V wo=-d;if(dot(h.n,wo)<.02f)h.n=nz(h.n+wo*(.03f-dot(h.n,wo)));
    if(first){SA=SA+(ty==2?V(1,1,1):h.metal&&h.ro<.25f?mx(h.c,V(1,1,1),.3f):h.c);SN=SN+h.n;first=false;}
    if(ty==2){L=L+T*h.em;break;}
    V po=h.p+h.ng*(2e-4f*(1+q.ray.tfar*.002f));
    if(nl&&h.ro>.02f){int l=min(nl-1,int(r()*nl));const F*lq=li+l*13;V C(lq[0],lq[1],lq[2]),u(lq[3],lq[4],lq[5]),v(lq[6],lq[7],lq[8]);F a=r()*2-1,b=r()*2-1;V P=C+u*a+v*b,wi=P-po;F d2=dot(wi,wi),ds=sqrtf(d2);wi=wi*(1/ds);V n=cr(u,v);F A=4*sqrtf(dot(n,n));n=nz(n);F cn=-dot(wi,n);if(cn>1e-4f&&dot(wi,h.ng)>0){F pdf;V f=bsdf(h,wo,wi,pdf);if(lum(f)>0){RTCRay sr={po.x,po.y,po.z,0,wi.x,wi.y,wi.z,tm,ds*.999f,(unsigned)-1,0,0};rtcOccluded1(sc,&sr);if(sr.tfar>0){F lpd=d2/(cn*A)/nl,w=lpd*lpd/(lpd*lpd+pdf*pdf);F ed=min(1.f,min(1-fabsf(a),1-fabsf(b))*4+.15f);V k=T*f*V(lq[9],lq[10],lq[11])*(ed*w/lpd);F mm=max(k.x,max(k.y,k.z));if(mm>clampv)k=k*(clampv/mm);L=L+k;}}}}
    // sample the surface
    Bs B=bas(h.n);V wi;F ks=h.metal?1:h.coat>0?.3f:0;if(r()<ks){F a=max(.0025f,h.ro*h.ro),u=r(),ph=6.2831853f*r();F ct=sqrtf((1-u)/(1+(a*a-1)*u)),st=sqrtf(max(0.f,1-ct*ct));V mm=B.T*(st*cosf(ph))+B.B*(st*sinf(ph))+h.n*ct;wi=mm*(2*dot(wo,mm))-wo;}else{F u=r(),ph=6.2831853f*r(),q=sqrtf(u);wi=nz(B.T*(q*cosf(ph))+B.B*(q*sinf(ph))+h.n*sqrtf(1-u));}
    if(dot(wi,h.ng)<=0)break;F pdf;V f=bsdf(h,wo,wi,pdf);if(pdf<=1e-9f)break;T=T*f*(1/pdf);spec=h.ro<=.02f;pb=pdf;o=po;d=wi;bounce++;F pr=max(T.x,max(T.y,T.z));if(bounce>2){pr=min(.95f,pr);if(r()>pr)break;T=T*(1/pr);}
   }
   if(isfinite(L.x+L.y+L.z))S=S+L;}
  F k=1.f/spp;int j=(y*W+x)*3;S=S*k;SA=SA*k;SN=SN*k;out[j]=S.x;out[j+1]=S.y;out[j+2]=S.z;alb[j]=SA.x;alb[j+1]=SA.y;alb[j+2]=SA.z;nor[j]=SN.x;nor[j+1]=SN.y;nor[j+2]=SN.z;}
 rtcReleaseScene(sc);}
