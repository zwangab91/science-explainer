// Small path tracer on Embree 4: diffuse + coated + metal, rectangle lights, sky gradient, lens blur, motion blur.
#include <embree4/rtcore.h>
#include <vector>
#include <thread>
#include <atomic>
#include <cmath>
#include <cstring>
#include <cstdint>
#include <algorithm>
using namespace std;
struct V{float x,y,z;};
static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
static inline V operator*(V a,float s){return{a.x*s,a.y*s,a.z*s};} static inline V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static inline V norm(V a){float l=sqrtf(max(1e-20f,dot(a,a)));return a*(1/l);} static inline V mix(V a,V b,float t){return a*(1-t)+b*t;}
static inline float cl(float x,float a=0,float b=1){return x<a?a:x>b?b:x;} static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline float maxc(V a){return max(a.x,max(a.y,a.z));}
struct Rng{uint64_t s;Rng(uint64_t a){s=a*0x9E3779B97F4A7C15ull+0x1234567;next();next();}uint32_t next(){s^=s>>12;s^=s<<25;s^=s>>27;return (s*2685821657736338717ull)>>32;}float f(){return (next()>>8)*(1.f/16777216.f);}};
static inline float h3(int x,int y,int z){uint32_t h=x*374761393u+y*668265263u+z*2147483647u*3u;h=(h^(h>>13))*1274126177u;h^=h>>16;return (h&0xffffff)/16777216.f;}
static float noise(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);float a=p.x-x,b=p.y-y,c=p.z-z;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);
 auto L=[](float a,float b,float t){return a+(b-a)*t;};
 return L(L(L(h3(x,y,z),h3(x+1,y,z),a),L(h3(x,y+1,z),h3(x+1,y+1,z),a),b),L(L(h3(x,y,z+1),h3(x+1,y,z+1),a),L(h3(x,y+1,z+1),h3(x+1,y+1,z+1),a),b),c);}
static float fbm(V p,int o){float s=0,a=.5;for(int i=0;i<o;i++){s+=a*noise(p);p=p*2.03f+V{17.1f,3.7f,9.2f};a*=.5f;}return s;}
struct Mat{V c;float rough,spec;int kind;float tint,emit;}; // kind 0 plain 1 table planks 2 fine wood 3 texture 4 metal 5 camera-only glow 6 plain floor
struct Mesh{vector<float> v,n,uv,c;vector<uint32_t> f;vector<int> m;RTCScene sc;};
struct Tex{int w,h;vector<float> d;};
static RTCDevice dev=nullptr;static vector<Mesh*> meshes;static vector<Mat> mats;static vector<Tex> texs;
struct Inst{int mesh,tex;float a[12],b[12];float tint[3];float glow;};
struct Light{V p,u,v,e;float k;};
struct Cam{V p,f,r,u;float hw,hh,aper,focus;int ortho;};
static RTCScene top=nullptr;static vector<Inst> insts;static vector<Light> lights;static V skyA,skyB,skyC,skyBG;static Cam cam;
static float expo=1;
extern "C"{
void init(){dev=rtcNewDevice("threads=4");}
int add_mesh(int nv,const float*v,const float*n,const float*uv,const float*c,int nf,const uint32_t*f,const int*m){
 Mesh*M=new Mesh;M->v.assign(v,v+3*nv);M->n.assign(n,n+3*nv);M->uv.assign(uv,uv+2*nv);M->c.assign(c,c+3*nv);M->f.assign(f,f+3*nf);M->m.assign(m,m+nf);M->v.push_back(0);
 M->sc=rtcNewScene(dev);RTCGeometry g=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_TRIANGLE);
 rtcSetSharedGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,M->v.data(),0,12,nv);rtcSetSharedGeometryBuffer(g,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,M->f.data(),0,12,nf);
 rtcCommitGeometry(g);rtcAttachGeometry(M->sc,g);rtcReleaseGeometry(g);rtcCommitScene(M->sc);meshes.push_back(M);return meshes.size()-1;}
void set_mats(int n,const float*d){mats.clear();for(int i=0;i<n;i++,d+=8)mats.push_back({{d[0],d[1],d[2]},d[3],d[4],(int)d[5],d[6],d[7]});}
int add_tex(int w,int h,const float*d){texs.push_back({w,h,vector<float>(d,d+3*w*h)});return texs.size()-1;}
void set_scene(int n,const int*ids,const float*x0,const float*x1,const float*tint,const float*glow,int nl,const float*L,const float*sky){
 insts.resize(n);if(top)rtcReleaseScene(top);top=rtcNewScene(dev);
 for(int i=0;i<n;i++){Inst&I=insts[i];I.mesh=ids[2*i];I.tex=ids[2*i+1];memcpy(I.a,x0+12*i,48);memcpy(I.b,x1+12*i,48);memcpy(I.tint,tint+3*i,12);I.glow=glow[i];
  RTCGeometry g=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_INSTANCE);rtcSetGeometryInstancedScene(g,meshes[I.mesh]->sc);bool mv=memcmp(I.a,I.b,48)!=0;rtcSetGeometryTimeStepCount(g,mv?2:1);
  rtcSetGeometryTransform(g,0,RTC_FORMAT_FLOAT3X4_ROW_MAJOR,I.a);if(mv)rtcSetGeometryTransform(g,1,RTC_FORMAT_FLOAT3X4_ROW_MAJOR,I.b);
  rtcCommitGeometry(g);rtcAttachGeometryByID(top,g,i);rtcReleaseGeometry(g);}
 rtcCommitScene(top);lights.clear();for(int i=0;i<nl;i++,L+=13)lights.push_back({{L[0],L[1],L[2]},{L[3],L[4],L[5]},{L[6],L[7],L[8]},{L[9],L[10],L[11]},L[12]});
 skyA={sky[0],sky[1],sky[2]};skyB={sky[3],sky[4],sky[5]};skyC={sky[6],sky[7],sky[8]};skyBG={sky[9],sky[10],sky[11]};}
void set_cam(const float*c){cam={{c[0],c[1],c[2]},{c[3],c[4],c[5]},{c[6],c[7],c[8]},{c[9],c[10],c[11]},c[12],c[13],c[14],c[15],(int)c[16]};}
}
static V sky(V d){float t=d.z;return t>0?mix(skyB,skyA,powf(t,.6f)):mix(skyB,skyC,cl(-t*3));}
static bool occ(V p,V d,float t,float tm){RTCRay r;r.org_x=p.x;r.org_y=p.y;r.org_z=p.z;r.dir_x=d.x;r.dir_y=d.y;r.dir_z=d.z;r.tnear=1e-3;r.tfar=t;r.time=tm;r.mask=-1;r.flags=0;RTCOccludedArguments a;rtcInitOccludedArguments(&a);rtcOccluded1(top,&r,&a);return r.tfar<0;}
static void basis(V n,V&a,V&b){a=fabsf(n.x)>.5f?norm(V{n.z,0,-n.x}):norm(V{0,n.z,-n.y});b=cross(n,a);}
struct Hit{V p,n,gn,alb;float rough,spec;int kind;float emit;int inst;};
static bool trace(V o,V d,float tm,Hit&H){
 RTCRayHit r;r.ray.org_x=o.x;r.ray.org_y=o.y;r.ray.org_z=o.z;r.ray.dir_x=d.x;r.ray.dir_y=d.y;r.ray.dir_z=d.z;r.ray.tnear=1e-3;r.ray.tfar=1e9;r.ray.time=tm;r.ray.mask=-1;r.ray.flags=0;r.hit.geomID=-1;r.hit.instID[0]=-1;
 RTCIntersectArguments a;rtcInitIntersectArguments(&a);rtcIntersect1(top,&r,&a);if(r.hit.geomID==RTC_INVALID_GEOMETRY_ID)return false;
 Inst&I=insts[r.hit.instID[0]];Mesh&M=*meshes[I.mesh];uint32_t*f=&M.f[3*r.hit.primID];float u=r.hit.u,v=r.hit.v,w=1-u-v;
 auto g3=[&](vector<float>&A){return V{A[3*f[0]]*w+A[3*f[1]]*u+A[3*f[2]]*v,A[3*f[0]+1]*w+A[3*f[1]+1]*u+A[3*f[2]+1]*v,A[3*f[0]+2]*w+A[3*f[1]+2]*u+A[3*f[2]+2]*v};};
 V ln=g3(M.n),lp=g3(M.v),vc=g3(M.c),gn{r.hit.Ng_x,r.hit.Ng_y,r.hit.Ng_z};
 float X[12];for(int i=0;i<12;i++)X[i]=I.a[i]*(1-tm)+I.b[i]*tm;
 // normals by the cofactor matrix, so squash and stretch shade properly
 V c0{X[0],X[4],X[8]},c1{X[1],X[5],X[9]},c2{X[2],X[6],X[10]};V k0=cross(c1,c2),k1=cross(c2,c0),k2=cross(c0,c1);
 auto N=[&](V n){return norm(k0*n.x+k1*n.y+k2*n.z);};
 H.p=o+d*r.ray.tfar;H.n=N(ln);H.gn=N(gn);if(dot(H.gn,d)>0)H.gn=H.gn*-1;if(dot(H.n,H.gn)<0)H.n=H.n*-1;
 if(dot(H.n,d)>-.02f)H.n=norm(H.n-d*(dot(H.n,d)+.03f));
 Mat&m=mats[M.m[r.hit.primID]];H.kind=m.kind;H.rough=m.rough;H.spec=m.spec;H.inst=r.hit.instID[0];
 V c=m.c*vc;if(m.tint>0)c=mix(c,c*V{I.tint[0],I.tint[1],I.tint[2]},m.tint);H.emit=m.emit*I.glow;
 if(m.kind==1){ // oak planks along x
  V p=H.p;float w=2.6f;float id=floorf(p.y/w),fy=p.y/w-id;float off=h3(id,3,1)*50;V q{p.x*.35f+off,p.y*3.2f,id*7.f};float bend=fbm({p.x*.22f+off,p.y*.6f,id*3},3);
  float ring=fbm({q.x*.5f,q.y+bend*7,q.z},4);float fine=noise({p.x*2.2f+off,p.y*70,id});float g=sinf((ring*3.f+p.y*1.1f+bend*4)*13)*.5f+.5f;
  c=mix(V{.30f,.165f,.082f},V{.155f,.078f,.036f},.55f*g+.45f*fine);c=c*(.8f+.4f*h3(id,9,2));float gap=min(fy,1-fy)*w;c=c*(.25f+.75f*ss(.0f,.035f,gap));
  H.rough=.34f+.22f*fine+.15f*g;H.n=norm(H.n+V{0,(fine-.5f)*.05f,0});c=c*m.c;}
 else if(m.kind==2){float off=H.inst*3.17f;float g=fbm({lp.x*7+off,lp.y*7,lp.z*1.3f},3);float s=sinf(g*42+lp.x*9)*.5f+.5f;float fi=noise({lp.x*60,lp.y*60+off,lp.z*4});c=c*(.86f+.14f*s)*(.93f+.12f*fi);}
 else if(m.kind==6){float a=fabsf(H.n.x),e=fabsf(H.n.y);c=mix(c,c*V{.60f,.30f,.30f},ss(.4f,.9f,e));c=mix(c,c*V{.27f,.16f,.26f},ss(.4f,.9f,a));}
 else if(m.kind==3&&I.tex>=0){Tex&T=texs[I.tex];float a=M.uv[2*f[0]]*w+M.uv[2*f[1]]*u+M.uv[2*f[2]]*v,b=M.uv[2*f[0]+1]*w+M.uv[2*f[1]+1]*u+M.uv[2*f[2]+1]*v;
  float x=cl(a)*(T.w-1),y=cl(1-b)*(T.h-1);int xi=min((int)x,T.w-2),yi=min((int)y,T.h-2);float fx=x-xi,fy=y-yi;auto P=[&](int i,int j){float*q=&T.d[3*(j*T.w+i)];return V{q[0],q[1],q[2]};};
  c=mix(mix(P(xi,yi),P(xi+1,yi),fx),mix(P(xi,yi+1),P(xi+1,yi+1),fx),fy);}
 H.alb=c;return true;}
static V Lo(V o,V d,float tm,Rng&R,V&aA,V&aN,int depth){
 V L{0,0,0},T{1,1,1};bool specb=true;
 for(int b=0;b<=depth;b++){Hit H;
  if(!trace(o,d,tm,H)){V s=sky(d);if(b==0){if(skyBG.x>=0)s=skyBG;aA=V{min(s.x,1.f),min(s.y,1.f),min(s.z,1.f)};aN={0,0,0};}
   if(specb&&b>0)for(auto&l:lights){V n=cross(l.u,l.v);float dn=dot(d,n);if(dn>=0)continue;float t=dot(l.p-o,n)/dn;if(t<=0)continue;V q=o+d*t-l.p;float a=dot(q,l.u)/dot(l.u,l.u),c=dot(q,l.v)/dot(l.v,l.v);if(fabsf(a)<1&&fabsf(c)<1)s=s+V{min(l.e.x,6.f),min(l.e.y,6.f),min(l.e.z,6.f)};}
   V add=T*s;if(b>0){float m=maxc(add);if(m>3)add=add*(3/m);}L=L+add;break;}
  if(b==0){aA=H.alb;aN=H.n;}
  if(H.kind==5){if(b==0){L=L+H.alb*H.emit;aA={1,1,1};}break;}
  if(H.emit>0)L=L+T*H.alb*(b?min(H.emit,3.f):H.emit);
  float nv=cl(-dot(H.n,d));V po=H.p+H.gn*2e-3f;
  float F=H.kind==4?1:H.spec*(.04f+.96f*powf(1-nv,5)*(1-.7f*H.rough));
  float ps=H.kind==4?1:cl(F*2.5f,0,.5f);
  if(R.f()<ps){ // glossy
   float a=H.rough*H.rough;float u1=R.f(),u2=R.f()*6.2831853f;float ct=sqrtf((1-u1)/(1+(a*a-1)*u1)),st=sqrtf(max(0.f,1-ct*ct));V A,B;basis(H.n,A,B);V h=A*(cosf(u2)*st)+B*(sinf(u2)*st)+H.n*ct;
   V r=d-h*(2*dot(d,h));if(dot(r,H.gn)<=0)break;V w=H.kind==4?H.alb:V{1,1,1};T=T*w*(F/ps);o=po;d=norm(r);specb=true;continue;}
  T=T*H.alb*((1-F)/(1-ps));
  int nl=lights.size(),pick=b?min(nl-1,(int)(R.f()*nl)):-1;
  for(int li=0;li<nl;li++){if(pick>=0&&li!=pick)continue;Light&l=lights[li];float a=2*R.f()-1,c=2*R.f()-1;V q=l.p+l.u*a+l.v*c-po;float r2=dot(q,q),r=sqrtf(r2);V w=q*(1/r);float cs=dot(w,H.n),n2;V ln=cross(l.u,l.v);float ar=sqrtf(dot(ln,ln));n2=-dot(w,ln)/ar;if(cs<=0||n2<=0||dot(w,H.gn)<=0)continue;
    float k=(b?nl:1)*cs*n2*(l.k>0?powf(n2,l.k):1.f)*4*ar/(r2*3.14159265f);V add=T*l.e*k;if(maxc(add)<.002f)continue;if(!occ(po,w,r*.999f,tm)){if(b>0){float m=maxc(add);if(m>2.5f)add=add*(2.5f/m);}L=L+add;}}
  float u1=R.f(),u2=R.f()*6.2831853f;float rr=sqrtf(u1);V A,B;basis(H.n,A,B);d=norm(A*(rr*cosf(u2))+B*(rr*sinf(u2))+H.n*sqrtf(1-u1));if(dot(d,H.gn)<=0)break;o=po;specb=false;
  if(b>=1){float p=cl(maxc(T),.1f,.95f);if(R.f()>p)break;T=T*(1/p);}
 }return L;}
extern "C" void render(int W,int H,int spp,int depth,uint64_t seed,int nth,float*C,float*A,float*N){
 atomic<int> row{0};auto work=[&]{for(int y;(y=row++)<H;)for(int x=0;x<W;x++){Rng R(((uint64_t)y*W+x)*7919+seed*104729);V c{0,0,0},a{0,0,0},n{0,0,0};float r0=R.f(),r1=R.f(),r2=R.f(),r3=R.f(),r4=R.f();
   for(int s=0;s<spp;s++){auto q=[&](float r,float g){float v=r+s*g;return v-floorf(v);};
    float jx=q(r0,.7548777f),jy=q(r1,.5698403f),tm=(s+r4)/spp;float la=sqrtf(q(r2,.8191725f))*cam.aper,th=q(r3,.6710436f)*6.2831853f;
    float px=(2*(x+jx)/W-1)*cam.hw,py=(1-2*(y+jy)/H)*cam.hh;V o,d;
    if(cam.ortho){o=cam.p+cam.r*px+cam.u*py;d=cam.f;}else{V t=cam.p+(cam.f+cam.r*px+cam.u*py)*cam.focus;o=cam.p+cam.r*(la*cosf(th))+cam.u*(la*sinf(th));d=norm(t-o);}
    V aa{0,0,0},nn{0,0,0};V l=Lo(o,d,tm,R,aa,nn,depth);float m=maxc(l);if(!(m<1e6f))l={0,0,0};else if(m>12)l=l*(12/m);c=c+l;a=a+aa;n=n+nn;}
   float k=1.f/spp;int i=3*(y*W+x);C[i]=c.x*k;C[i+1]=c.y*k;C[i+2]=c.z*k;A[i]=a.x*k;A[i+1]=a.y*k;A[i+2]=a.z*k;N[i]=n.x*k;N[i+1]=n.y*k;N[i+2]=n.z*k;}};
 vector<thread> t;for(int i=0;i<nth;i++)t.emplace_back(work);for(auto&q:t)q.join();}
