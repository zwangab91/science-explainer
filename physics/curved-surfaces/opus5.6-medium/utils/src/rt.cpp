// Small path tracer on Embree 4: triangle meshes, soft lights, textures. One thread per process.
#include <embree4/rtcore.h>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <vector>
#include <algorithm>
#include <xmmintrin.h>
#include <pmmintrin.h>
using namespace std; typedef float f;
struct V{f x,y,z;V(f a=0):x(a),y(a),z(a){}V(f a,f b,f c):x(a),y(b),z(c){}
 V operator+(V o)const{return{x+o.x,y+o.y,z+o.z};}V operator-(V o)const{return{x-o.x,y-o.y,z-o.z};}V operator*(V o)const{return{x*o.x,y*o.y,z*o.z};}V operator*(f s)const{return{x*s,y*s,z*s};}V operator-()const{return{-x,-y,-z};}};
static f dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static V norm(V a){return a*(1.f/sqrtf(dot(a,a)+1e-30f));}static f mx(V a){return max(a.x,max(a.y,a.z));}static V mix(V a,V b,f t){return a*(1-t)+b*t;}
struct Mat{V base;f rough,spec,metal,trans,sheen;V emit;int tex,rtex;int flags;}; // flags 1: no shadow, 2: vertex colour is emission too, 4: invisible to bounces
struct Mesh{int nv,nt;vector<V>p,n;vector<f>uv;vector<V>c;vector<unsigned>t;int mat;};
struct Tex{int w,h,ch;vector<uint8_t>d;};
struct Light{V c,u,v,e;V n;f area;int vis;};
static RTCDevice dev=0;static RTCScene sc=0;static vector<Mesh*>M;static vector<Mat>mats;static vector<Tex>tx;static vector<Light>LT;static V envT,envH,envB;static f lin[256];
static Tex*envtex=0;static Tex envS;static f envgain=1;
struct Rng{uint32_t s;f operator()(){s^=s<<13;s^=s>>17;s^=s<<5;return (s>>8)*(1.f/16777216.f);}};
static uint32_t hsh(uint32_t a){a=(a^61)^(a>>16);a*=9;a^=a>>4;a*=0x27d4eb2d;a^=a>>15;return a|1;}
static V samp(const Tex&t,f u,f v){u-=floorf(u);v=min(max(v,0.f),1.f);f x=u*t.w-.5f,y=(1-v)*t.h-.5f;int x0=(int)floorf(x),y0=(int)floorf(y);f a=x-x0,b=y-y0;V r;
 for(int j=0;j<2;j++)for(int i=0;i<2;i++){int X=((x0+i)%t.w+t.w)%t.w,Y=min(max(y0+j,0),t.h-1);const uint8_t*q=&t.d[(Y*(size_t)t.w+X)*3];f w=(i?a:1-a)*(j?b:1-b);r=r+V(lin[q[0]],lin[q[1]],lin[q[2]])*w;}return r;}
static V env(V d){if(envtex){f u=atan2f(d.x,-d.z)/6.2831853f+.5f,v=asinf(min(max(d.y,-1.f),1.f))/3.14159265f+.5f;return samp(envS,u,v)*envgain;}
 return d.y>0?mix(envH,envT,powf(d.y,.6f)):mix(envH,envB,powf(-d.y,.4f));}
extern "C"{
void rt_reset(){_MM_SET_FLUSH_ZERO_MODE(_MM_FLUSH_ZERO_ON);_MM_SET_DENORMALS_ZERO_MODE(_MM_DENORMALS_ZERO_ON);if(!dev){dev=rtcNewDevice("threads=1");for(int i=0;i<256;i++){f c=i/255.f;lin[i]=c<.04045f?c/12.92f:powf((c+.055f)/1.055f,2.4f);}}
 if(sc)rtcReleaseScene(sc);sc=rtcNewScene(dev);for(auto m:M)delete m;M.clear();mats.clear();LT.clear();envtex=0;}
int rt_tex(int id,int w,int h,const uint8_t*d){if(id<0){id=tx.size();tx.push_back({});}tx[id].w=w;tx[id].h=h;tx[id].d.assign(d,d+(size_t)w*h*3);return id;}
void rt_env(const f*a){envT={a[0],a[1],a[2]};envH={a[3],a[4],a[5]};envB={a[6],a[7],a[8]};}
void rt_envtex(int w,int h,const uint8_t*d,f g){envS.w=w;envS.h=h;envS.d.assign(d,d+(size_t)w*h*3);envtex=&envS;envgain=g;}
void rt_light(const f*a,int vis){Light l;l.c={a[0],a[1],a[2]};l.u={a[3],a[4],a[5]};l.v={a[6],a[7],a[8]};l.e={a[9],a[10],a[11]};V n=cross(l.u,l.v);l.area=4*sqrtf(dot(n,n));l.n=norm(n);l.vis=vis;LT.push_back(l);}
int rt_mat(const f*a,int tex,int flags){Mat m;m.base={a[0],a[1],a[2]};m.rough=a[3];m.spec=a[4];m.metal=a[5];m.trans=a[6];m.sheen=a[7];m.emit={a[8],a[9],a[10]};m.tex=tex;m.flags=flags;mats.push_back(m);return mats.size()-1;}
void rt_mesh(int nv,int nt,const f*p,const f*n,const f*uv,const f*c,const unsigned*t,int mat){Mesh*m=new Mesh;m->nv=nv;m->nt=nt;m->p.assign((V*)p,(V*)p+nv);m->n.assign((V*)n,(V*)n+nv);if(uv)m->uv.assign(uv,uv+2*nv);if(c)m->c.assign((V*)c,(V*)c+nv);m->t.assign(t,t+3*(size_t)nt);m->mat=mat;m->p.push_back(V());
 RTCGeometry g=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_TRIANGLE);rtcSetSharedGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,m->p.data(),0,12,nv);rtcSetSharedGeometryBuffer(g,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,m->t.data(),0,12,nt);
 rtcSetGeometryMask(g,(mats[mat].flags&1)?1:3);rtcCommitGeometry(g);rtcAttachGeometryByID(sc,g,M.size());rtcReleaseGeometry(g);M.push_back(m);}
void rt_commit(){rtcCommitScene(sc);}
}
static f tr(V o,V d,f tmax){RTCRay r;r.org_x=o.x;r.org_y=o.y;r.org_z=o.z;r.dir_x=d.x;r.dir_y=d.y;r.dir_z=d.z;r.tnear=0;r.tfar=tmax;r.mask=2;r.flags=0;r.time=0;rtcOccluded1(sc,&r);return r.tfar<0?0:1;}
struct Hit{bool ok;V p,n,ng,alb,em;f rough,spec,metal,trans,sheen;f t;int fl;};
static Hit trace(V o,V d,f&lt,int&li,bool prim){RTCRayHit h;h.ray.org_x=o.x;h.ray.org_y=o.y;h.ray.org_z=o.z;h.ray.dir_x=d.x;h.ray.dir_y=d.y;h.ray.dir_z=d.z;h.ray.tnear=0;h.ray.tfar=1e30f;h.ray.mask=prim?3:2;h.ray.flags=0;h.ray.time=0;h.hit.geomID=RTC_INVALID_GEOMETRY_ID;h.hit.instID[0]=RTC_INVALID_GEOMETRY_ID;
 rtcIntersect1(sc,&h);Hit H;H.ok=h.hit.geomID!=RTC_INVALID_GEOMETRY_ID;f t=h.ray.tfar;li=-1;
 for(int i=0;i<(int)LT.size();i++){if(prim&&!LT[i].vis)continue;f dn=dot(d,LT[i].n);if(dn>-1e-6f)continue;f s=dot(LT[i].c-o,LT[i].n)/dn;if(s<=1e-4f||s>=t)continue;V q=o+d*s-LT[i].c;f a=dot(q,LT[i].u)/dot(LT[i].u,LT[i].u),b=dot(q,LT[i].v)/dot(LT[i].v,LT[i].v);if(fabsf(a)<1&&fabsf(b)<1){t=s;li=i;}}
 lt=t;if(li>=0||!H.ok){H.ok=false;return H;}
 Mesh&m=*M[h.hit.geomID];unsigned*q=&m.t[3*(size_t)h.hit.primID];f u=h.hit.u,v=h.hit.v,w=1-u-v;const Mat&a=mats[m.mat];
 H.t=t;H.p=o+d*t;H.ng=norm(V(h.hit.Ng_x,h.hit.Ng_y,h.hit.Ng_z));H.n=norm(m.n[q[0]]*w+m.n[q[1]]*u+m.n[q[2]]*v);if(dot(H.ng,d)>0)H.ng=-H.ng;if(dot(H.n,H.ng)<0)H.n=-H.n;
 f c=dot(H.n,d);if(c>-.02f)H.n=norm(H.n-d*(c+.02f));
 H.alb=a.base;H.em=a.emit;V vc(1);if(m.c.size()){vc=m.c[q[0]]*w+m.c[q[1]]*u+m.c[q[2]]*v;if(a.flags&2)H.em=H.em*vc;else H.alb=H.alb*vc;}
 if(a.tex>=0&&m.uv.size()){f U=m.uv[2*q[0]]*w+m.uv[2*q[1]]*u+m.uv[2*q[2]]*v,W=m.uv[2*q[0]+1]*w+m.uv[2*q[1]+1]*u+m.uv[2*q[2]+1]*v;V s=samp(tx[a.tex],U,W);H.alb=H.alb*s;if(a.flags&8)H.em=H.em*s;}
 H.rough=a.rough;H.spec=a.spec;H.metal=a.metal;H.trans=a.trans;H.sheen=a.sheen;H.fl=a.flags;return H;}
static void basis(V n,V&t,V&b){f s=copysignf(1.f,n.z),a=-1/(s+n.z),c=n.x*n.y*a;t={1+s*n.x*n.x*a,s*c,-s*n.x};b={c,s+n.y*n.y*a,-n.y};}
static f D_(f nh,f a2){f k=nh*nh*(a2-1)+1;return a2/(3.14159265f*k*k+1e-20f);}static f G1(f nx,f a2){return 2*nx/(nx+sqrtf(a2+(1-a2)*nx*nx)+1e-9f);}
static f lum(V a){return .3f*a.x+.6f*a.y+.1f*a.z;}
// value of bsdf*cos and pdf
static V bsdf(const Hit&h,V v,V l,f ps,f&pdf){f nl=dot(h.n,l),nv=max(dot(h.n,v),.02f);pdf=0;V dif=h.alb*((1-h.metal)*(1/3.14159265f));f pd=1-ps;
 if(nl<=0){pdf=pd*h.trans*(-nl)/3.14159265f;return dif*(h.trans*-nl);}
 f a=max(h.rough*h.rough,.0025f),a2=a*a;V H=norm(v+l);f nh=max(dot(h.n,H),0.f),vh=max(dot(v,H),0.f);V F0=mix(V(h.spec),h.alb,h.metal);V F=F0+(V(1)-F0)*powf(1-vh,5)*(1-.7f*h.rough);f D=D_(nh,a2);V s=F*(D*G1(nl,a2)*G1(nv,a2)/(4*nv));
 pdf=ps*D*G1(nv,a2)*vh/(nv)/(4*vh+1e-9f)+pd*(1-h.trans)*nl/3.14159265f; return dif*((1-h.trans)*nl)*(V(1)-F)+s+h.alb*(h.sheen*powf(1-nv,3)*nl);}
extern "C" void rt_render(const f*cam,int W,int H,int spp,int seed,int bounces,f*out,f*al,f*no){
 V eye(cam[0],cam[1],cam[2]),at(cam[3],cam[4],cam[5]),up(cam[6],cam[7],cam[8]);f fov=cam[9],ap=cam[10],fd=cam[11];V w=norm(at-eye),u=norm(cross(w,up)),v=cross(u,w);f th=tanf(fov*.5f);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V C,A,N;for(int s=0;s<spp;s++){Rng r{hsh(hsh(x+y*8191)+seed*7919+s*104729)};r();
  f px=((x+(s%2+r())/2)/W*2-1)*th*W/H,py=(1-(y+((s/2)%2+r())/2)/H*2)*th;V d=norm(w+u*px+v*py),o=eye,d0=d;if(ap>0){V fp=eye+d*(fd/dot(d,w));f a=6.2831853f*r(),q=ap*sqrtf(r());o=eye+u*(q*cosf(a))+v*(q*sinf(a));d=norm(fp-o);}
  V T(1),L;f lp=0;bool sp=true;
  for(int b=0;;b++){f lt;int li;Hit h=trace(o,d,lt,li,b==0);
   if(li>=0){V e=LT[li].e;f wt=1;if(!(b==0)){f pl=lt*lt/(max(-dot(d,LT[li].n),1e-4f)*LT[li].area*LT.size());wt=0;wt=lp/(lp+pl)*1.f;wt=lp*lp/(lp*lp+pl*pl);wt=isfinite(wt)?wt:1;}L=L+T*e*wt;if(b==0){A=A+V(min(e.x,1.f),min(e.y,1.f),min(e.z,1.f));}break;}
   if(!h.ok){V e=env(b==0?d0:d);L=L+T*e;if(b==0)A=A+V(min(e.x,1.f),min(e.y,1.f),min(e.z,1.f));break;}
   if(b==0){V a=mix(h.alb,V(1),0);A=A+a+V(min(h.em.x,1.f),min(h.em.y,1.f),min(h.em.z,1.f));N=N+h.n;}
   L=L+T*h.em;if(h.fl&16)break;if(b>=bounces)break;
   V vv=-d;f F=h.spec+(1-h.spec)*powf(1-max(dot(h.n,vv),0.f),5)*(1-.7f*h.rough);f ps=h.metal>.5f?1.f:min(max(F/(F+lum(h.alb)+1e-3f),.12f),.9f);if(h.spec<=0&&h.metal<=0)ps=0;
   V po=h.p+h.ng*(2e-4f+1e-5f*h.t),pi=h.p-h.ng*(2e-4f+1e-5f*h.t);
   if(LT.size()){int k=min((int)(r()*LT.size()),(int)LT.size()-1);Light&l=LT[k];V q=l.c+l.u*(2*r()-1)+l.v*(2*r()-1);V D=q-h.p;f d2=dot(D,D),ds=sqrtf(d2);D=D*(1/ds);f cl=-dot(D,l.n);if(cl>1e-4f){f pl=d2/(cl*l.area*LT.size()),pb;V B=bsdf(h,vv,D,ps,pb);if(mx(B)>1e-6f){bool in=dot(D,h.ng)>0;V O=in?po:pi;if((in==(dot(D,h.n)>0))&&tr(O,D,ds*.999f)>0){f wt=pl*pl/(pl*pl+pb*pb);V c=T*B*l.e*(wt/pl);f m=mx(c);if(b>0&&m>6)c=c*(6/m);L=L+c;}}}}
   V t,bt;basis(h.n,t,bt);V l;if(r()<ps){f a=max(h.rough*h.rough,.0025f);V ve(dot(vv,t)*a,dot(vv,bt)*a,max(dot(vv,h.n),.02f));ve=norm(ve);f ln=ve.x*ve.x+ve.y*ve.y;V t1=ln>1e-8f?V(-ve.y,ve.x,0)*(1/sqrtf(ln)):V(1,0,0),t2=cross(ve,t1);f q=sqrtf(r()),ph=6.2831853f*r(),a1=q*cosf(ph),a2=q*sinf(ph),S=.5f*(1+ve.z);a2=(1-S)*sqrtf(max(0.f,1-a1*a1))+S*a2;V m=t1*a1+t2*a2+ve*sqrtf(max(0.f,1-a1*a1-a2*a2));m=norm(V(a*m.x,a*m.y,max(m.z,0.f)));V hh=t*m.x+bt*m.y+h.n*m.z;l=hh*(2*dot(vv,hh))-vv;if(dot(l,h.n)<=0)break;}
   else{f q=sqrtf(r()),ph=6.2831853f*r();l=t*(q*cosf(ph))+bt*(q*sinf(ph))+h.n*sqrtf(max(0.f,1-q*q));if(r()<h.trans)l=l-h.n*(2*dot(l,h.n));}
   f pb;V B=bsdf(h,vv,l,ps,pb);if(pb<1e-8f)break;T=T*B*(1/pb);f m=mx(T);if(m<1e-3f)break;if(b>=1){f q=min(m,.95f);if(r()>q)break;T=T*(1/q);}
   bool in=dot(l,h.ng)>0;if(in!=(dot(l,h.n)>0))break;o=in?po:pi;d=norm(l);lp=pb;}
  f m=mx(L);if(!isfinite(m)){L=V();m=0;}if(m>40)L=L*(40/m);C=C+L;}
  f k=1.f/spp;size_t i=3*((size_t)y*W+x);C=C*k;A=A*k;N=N*k;memcpy(out+i,&C,12);memcpy(al+i,&A,12);memcpy(no+i,&N,12);}}
