// Flow solver for the turbulence film: lattice Boltzmann D3Q19, recursive regularized collision,
// half-way bounce-back walls, tracer particles for dye. Modes: tgv | pour <nudge> | stir | rings | pipe <Re>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <random>
#include <cstring>
#include <algorithm>
#include <omp.h>
#include <zlib.h>
#include <sys/stat.h>
using std::vector; typedef float F;
#include "kern.inc"
int NX,NY,NZ,SX,SY,SZ; size_t N; F*A[19],*B[19]; F*ux,*uy,*uz,*rh; vector<uint32_t> lk; vector<uint8_t> sol; F om=1; bool lid=false,open_x=false,useF=false; F*fz=nullptr;
vector<F> fx3; // unused
inline size_t id(int x,int y,int z){return (size_t)(x+1)+(size_t)SX*((y+1)+(size_t)SY*(z+1));}
F*al(size_t n){F*p=(F*)aligned_alloc(64,(n*4+127)/64*64);
#pragma omp parallel for
 for(size_t i=0;i<n;i++)p[i]=0;return p;}
void init(int a,int b,int c){NX=a;NY=b;NZ=c;SX=(NX+2+15)/16*16;SY=NY+2;SZ=NZ+2;N=(size_t)SX*SY*SZ;for(int i=0;i<19;i++){A[i]=al(N);B[i]=al(N);}ux=al(N);uy=al(N);uz=al(N);rh=al(N);sol.assign(N,0);lk.assign(N,0);}
void links(){
#pragma omp parallel for
 for(int z=0;z<NZ;z++)for(int y=0;y<NY;y++)for(int x=0;x<NX;x++){size_t n=id(x,y,z);uint32_t b=0;for(int i=1;i<19;i++){int X=x-CX[i],Y=y-CY[i],Z=z-CZ[i];if(lid&&Z>=NZ)Z=NZ-1;if(lid&&Z<0){b|=1u<<i;continue;}X=(X+NX)%NX;Y=(Y+NY)%NY;Z=(Z+NZ)%NZ;if(sol[id(X,Y,Z)])b|=1u<<i;}lk[n]=b;}}
inline F feq(int i,F r,F u,F v,F w){F c=3*(CX[i]*u+CY[i]*v+CZ[i]*w);return WT[i]*r*(1+c+.5f*c*c-1.5f*(u*u+v*v+w*w));}
void seteq(){
#pragma omp parallel for
 for(int z=0;z<NZ;z++)for(int y=0;y<NY;y++)for(int x=0;x<NX;x++){size_t n=id(x,y,z);for(int i=0;i<19;i++)A[i][n]=feq(i,rh[n],ux[n],uy[n],uz[n]);}}
void halo(){
#pragma omp parallel for
 for(int i=0;i<19;i++){F*f=A[i];
  for(int z=0;z<NZ;z++)for(int y=0;y<NY;y++){f[id(-1,y,z)]=f[id(NX-1,y,z)];f[id(NX,y,z)]=f[id(0,y,z)];}
  for(int z=0;z<NZ;z++){memcpy(&f[id(-1,-1,z)],&f[id(-1,NY-1,z)],4*(NX+2));memcpy(&f[id(-1,NY,z)],&f[id(-1,0,z)],4*(NX+2));}}
 #pragma omp parallel for
 for(int i=0;i<19;i++){F*f=A[i];size_t L=(size_t)SX*SY*4;
  if(!lid){memcpy(f+id(-1,-1,-1),f+id(-1,-1,NZ-1),L-4*0);memcpy(f+id(-1,-1,NZ),f+id(-1,-1,0),L);}
  else if(CZ[i]==-1)memcpy(f+id(-1,-1,NZ),A[MIRZ[i]]+id(-1,-1,NZ-1),L);}}
const F CS2=.01f; // Smagorinsky constant squared (Cs=0.1): drains motion too small for the grid
void step(){halo();const F t0=1/om;
#pragma omp parallel for schedule(static)
 for(int z=0;z<NZ;z++)for(int y=0;y<NY;y++){size_t n0=id(0,y,z);const uint32_t*l=&lk[n0];const uint8_t*so=&sol[n0];
#define S(i) const F*a##i=A[i]+n0-(CX[i]+(ptrdiff_t)SX*(CY[i]+(ptrdiff_t)SY*CZ[i]));const F*q##i=A[OPP[i]]+n0;F*b##i=B[i]+n0;
S(0)S(1)S(2)S(3)S(4)S(5)S(6)S(7)S(8)S(9)S(10)S(11)S(12)S(13)S(14)S(15)S(16)S(17)S(18)
 F*UX=ux+n0,*UY=uy+n0,*UZ=uz+n0,*R=rh+n0;const F*G=useF?fz+n0:nullptr;static const vector<F> zero(4096,0.f);if(!G)G=zero.data();
#pragma omp simd
 for(int x=0;x<NX;x++){uint32_t k=l[x];
#define P(i) F f##i=(k>>i)&1?q##i[x]:a##i[x];
P(0)P(1)P(2)P(3)P(4)P(5)P(6)P(7)P(8)P(9)P(10)P(11)P(12)P(13)P(14)P(15)P(16)P(17)P(18)
 MOMENTS
 F s=so[x];F ir=1.f/(r+s*(r<.1f?1.f:0.f));F g=G[x];
 F u=jx*ir,v=jy*ir,w=(jz+.5f*g)*ir;u*=1-s;v*=1-s;w*=1-s;UX[x]=u;UY[x]=v;UZ[x]=w;R[x]=r;
 F jxn=jx,jyn=jy,jzn=jz+g;
 F nxx=pxx-r*u*u,nyy=pyy-r*v*v,nzz=pzz-r*w*w,nxy=pxy-r*u*v,nxz=pxz-r*u*w,nyz=pyz-r*v*w;
 F tau=.5f*(t0+sqrtf(t0*t0+25.456f*CS2*ir*sqrtf(nxx*nxx+nyy*nyy+nzz*nzz+2*(nxy*nxy+nxz*nxz+nyz*nyz))));F o1=1-1/tau;
 F axx=r*u*u+o1*nxx,ayy=r*v*v+o1*nyy,azz=r*w*w+o1*nzz,axy=r*u*v+o1*nxy,axz=r*u*w+o1*nxz,ayz=r*v*w+o1*nyz;
 F xxy=r*u*u*v+o1*(2*u*nxy+v*nxx),yzz=r*w*w*v+o1*(2*w*nyz+v*nzz),xzz=r*w*w*u+o1*(2*w*nxz+u*nzz),xyy=r*v*v*u+o1*(2*v*nxy+u*nyy),yyz=r*v*v*w+o1*(2*v*nyz+w*nyy),xxz=r*u*u*w+o1*(2*u*nxz+w*nxx);
 F t1=xxy+yzz,t2=xzz+xyy,t3=yyz+xxz,t4=xxy-yzz,t5=xzz-xyy,t6=yyz-xxz;
 OUTPUTS
#define Q(i) b##i[x]=g##i;
Q(0)Q(1)Q(2)Q(3)Q(4)Q(5)Q(6)Q(7)Q(8)Q(9)Q(10)Q(11)Q(12)Q(13)Q(14)Q(15)Q(16)Q(17)Q(18)
 }}
 for(int i=0;i<19;i++)std::swap(A[i],B[i]);}
// impose a velocity on a cell (jet nozzle, spoon, inlet): equilibrium at the wanted velocity
inline void force(size_t n,F u,F v,F w,F r){for(int i=0;i<19;i++)A[i][n]=feq(i,r,u,v,w);ux[n]=u;uy[n]=v;uz[n]=w;}
struct Pt{F x,y,z;}; 
inline void vel(const Pt&p,F&u,F&v,F&w){F x=p.x-.5f,y=p.y-.5f,z=p.z-.5f;if(lid)z=std::min(std::max(z,0.f),NZ-1.001f);if(open_x)x=std::min(std::max(x,0.f),NX-1.001f);
 int i=floorf(x),j=floorf(y),k=floorf(z);F a=x-i,b=y-j,c=z-k;auto W=[&](int q,int n){return q<0?q+n:q>=n?q-n:q;};int i1=W(i+1,NX),j1=W(j+1,NY),k1=W(k+1,NZ);i=W(i,NX);j=W(j,NY);k=W(k,NZ);
 size_t n[8]={id(i,j,k),id(i1,j,k),id(i,j1,k),id(i1,j1,k),id(i,j,k1),id(i1,j,k1),id(i,j1,k1),id(i1,j1,k1)};F q[8]={(1-a)*(1-b)*(1-c),a*(1-b)*(1-c),(1-a)*b*(1-c),a*b*(1-c),(1-a)*(1-b)*c,a*(1-b)*c,(1-a)*b*c,a*b*c};u=v=w=0;for(int m=0;m<8;m++){u+=q[m]*ux[n[m]];v+=q[m]*uy[n[m]];w+=q[m]*uz[n[m]];}}
void advect(vector<Pt>&p,F dt){F LX=NX,LY=NY,LZ=NZ;
#pragma omp parallel for schedule(static)
 for(size_t m=0;m<p.size();m++){Pt q=p[m];if(q.x<-1e8f)continue;F u,v,w,a,b,c;vel(q,u,v,w);Pt h={q.x+u*dt,q.y+v*dt,q.z+w*dt};auto wr=[&](Pt&e){if(!open_x){if(e.x<0)e.x+=LX;if(e.x>=LX)e.x-=LX;}if(e.y<0)e.y+=LY;if(e.y>=LY)e.y-=LY;if(lid)e.z=std::min(std::max(e.z,.01f),LZ-.01f);else{if(e.z<0)e.z+=LZ;if(e.z>=LZ)e.z-=LZ;}};wr(h);vel(h,a,b,c);q.x+=.5f*(u+a)*dt;q.y+=.5f*(v+b)*dt;q.z+=.5f*(w+c)*dt;wr(q);if(open_x&&q.x>=LX)q.x=-1e9f;p[m]=q;}}
// keep tracers in memory order (only speed, no effect on where they go)
void tidy(vector<Pt>&p){int bx=NX/8+2,by=NY/8+2,bz=NZ/8+2;vector<uint32_t> k(p.size());vector<size_t> c((size_t)bx*by*bz+1,0);
#pragma omp parallel for
 for(size_t i=0;i<p.size();i++)k[i]=p[i].x<-1e8f?0:(int)(p[i].x/8)+bx*((int)(p[i].y/8)+by*(int)(p[i].z/8));
 for(auto a:k)c[a+1]++;for(size_t i=1;i<c.size();i++)c[i]+=c[i-1];vector<Pt> q(p.size());for(size_t i=0;i<p.size();i++)q[c[k[i]]++]=p[i];p.swap(q);}
// deposit particles on a grid s times finer, quadratic-spline kernel; returns counts
void depo(const vector<Pt>&p,F s,vector<F>&g,int&gx,int&gy,int&gz){gx=lroundf(NX*s);gy=lroundf(NY*s);gz=lroundf(NZ*s);g.assign((size_t)gx*gy*gz,0);int T=omp_get_max_threads();
 vector<vector<uint32_t>> bin(T*T);size_t M=p.size(); // bin by z slab so that threads do not collide
#pragma omp parallel num_threads(T)
 {int t=omp_get_thread_num();for(size_t m=M*t/T;m<M*(t+1)/T;m++){if(p[m].x<-1e8f)continue;int k=std::min(T-1,std::max(0,(int)(p[m].z*s*T/gz)));bin[t*T+k].push_back(m);}
#pragma omp barrier
 for(int ph=0;ph<2;ph++){
#pragma omp barrier
 if((t&1)==ph)for(int q=0;q<T;q++)for(uint32_t m:bin[q*T+t]){F x=p[m].x*s-.5f,y=p[m].y*s-.5f,z=p[m].z*s-.5f;int i=lroundf(x),j=lroundf(y),k=lroundf(z);F a=x-i,b=y-j,c=z-k;F wx[3]={.5f*(.5f-a)*(.5f-a),.75f-a*a,.5f*(.5f+a)*(.5f+a)},wy[3]={.5f*(.5f-b)*(.5f-b),.75f-b*b,.5f*(.5f+b)*(.5f+b)},wz[3]={.5f*(.5f-c)*(.5f-c),.75f-c*c,.5f*(.5f+c)*(.5f+c)};
  for(int K=0;K<3;K++){int zz=k+K-1;if(zz<0||zz>=gz)continue;for(int J=0;J<3;J++){int yy=j+J-1;if(yy<0||yy>=gy)continue;F*o=&g[((size_t)zz*gy+yy)*gx];F q2=wz[K]*wy[J];for(int I=0;I<3;I++){int xx=i+I-1;if(xx>=0&&xx<gx)o[xx]+=q2*wx[I];}}}}}}}
void save(const std::string&fn,const vector<F>&g,int gx,int gy,int gz,F sc){vector<uint8_t> o(g.size());
#pragma omp parallel for
 for(size_t i=0;i<g.size();i++)o[i]=(uint8_t)std::min(255.f,255*sqrtf(std::max(0.f,g[i]*sc))+.5f);gzFile f=gzopen((fn+".tmp").c_str(),"wb1");int h[3]={gx,gy,gz};gzwrite(f,h,12);gzwrite(f,o.data(),o.size());gzclose(f);rename((fn+".tmp").c_str(),fn.c_str());}
double umax(){double m=0;
#pragma omp parallel for reduction(max:m)
 for(size_t i=0;i<N;i++)m=std::max(m,(double)(ux[i]*ux[i]+uy[i]*uy[i]+uz[i]*uz[i]));return sqrt(m);}
void dump(const char*fn,vector<Pt>&p){FILE*f=fopen(fn,"wb");for(int i=0;i<19;i++)fwrite(A[i],4,N,f);size_t n=p.size();fwrite(&n,8,1,f);fwrite(p.data(),12,n,f);fclose(f);}
void load(const char*fn,vector<Pt>&p){FILE*f=fopen(fn,"rb");for(int i=0;i<19;i++)if(fread(A[i],4,N,f)!=N)exit(1);size_t n;if(!fread(&n,8,1,f))exit(1);p.resize(n);if(fread(p.data(),12,n,f)!=n)exit(1);fclose(f);}

int tgv(int n,F Re){init(n,n,n);F U=.05,L=n/(2*M_PI),nu=U*L/Re;om=1/(3*nu+.5f);
 for(int z=0;z<n;z++)for(int y=0;y<n;y++)for(int x=0;x<n;x++){F X=(x+.5)/L,Y=(y+.5)/L,Z=(z+.5)/L;size_t i=id(x,y,z);ux[i]=U*sin(X)*cos(Y)*cos(Z);uy[i]=-U*cos(X)*sin(Y)*cos(Z);uz[i]=0;rh[i]=1+3*U*U/16*(cos(2*X)+cos(2*Y))*(cos(2*Z)+2);}
 links();seteq();int st=lroundf(.25f*L/U);double e0=0,w=omp_get_wtime();int k=0;for(int t=0;t<=20*L/U/2*1.2;t++){step();if(t%st==0){double e=0,o=0;
#pragma omp parallel for reduction(+:e,o)
 for(int z=0;z<n;z++)for(int y=0;y<n;y++)for(int x=0;x<n;x++){size_t i=id(x,y,z);e+=ux[i]*ux[i]+uy[i]*uy[i]+uz[i]*uz[i];auto d=[&](F*q,int a){int xp=(x+(a==0))%n,xm=(x-(a==0)+n)%n,yp=(y+(a==1))%n,ym=(y-(a==1)+n)%n,zp=(z+(a==2))%n,zm=(z-(a==2)+n)%n;return .5*(q[id(xp,yp,zp)]-q[id(xm,ym,zm)]);};double a=d(uz,1)-d(uy,2),b=d(ux,2)-d(uz,0),c=d(uy,0)-d(ux,1);o+=a*a+b*b+c*c;}
 double V=(double)n*n*n;e/=2*V*U*U;printf("t %.2f E %.5f -dE/dt %.5f  2nuZ %.5f\n",t*U/L,e,k?(e0-e)/.25:0.,nu*o/V*L/(U*U*U));fflush(stdout);e0=e;k++;}}
 printf("%.1f MLUPS\n",20*L/U/2*1.2*n*n*n/1e6/(omp_get_wtime()-w));return 0;}

// glass of tea. cell = 0.4375 mm; liquid 70 mm wide, 87.5 mm deep; water viscosity 1e-6 m2/s
int glass(bool stir,F nudge,int seed,const char*out,int frames){const int n=164,h=200;lid=true;init(n,n,h);const F dx=.4375e-3,W=.12,V=.35,dt=W*dx/V,nu=1e-6*dt/(dx*dx);om=1/(3*nu+.5f);F c=n/2.,R=80;
 for(int z=0;z<h;z++)for(int y=0;y<n;y++)for(int x=0;x<n;x++)if(hypot(x+.5-c,y+.5-c)>R)sol[id(x,y,z)]=1;
 for(auto i=0ul;i<N;i++)rh[i]=1;links();seteq();useF=true;fz=al(N);mkdir(out,0755);
 vector<Pt> p;std::mt19937 g(seed);std::uniform_real_distribution<F> r01(0,1);const F rj=5.7,fps=stir?48:288;const F sf=1/(fps*dt);const F gb=9.81*.03*dt*dt/dx;const int PC=46; // particles per undiluted cell
 const F Tp=1.25;double acc=0;if(stir){load("sim/pour.state",p);step();}
 printf("nu %.2e om %.4f dt %.2e steps/frame %.1f g' %.2e\n",nu,om,dt,sf,gb);const int sub=stir?8:4;long t=0;vector<F> cg,gg;int gx,gy,gz;double w0=omp_get_wtime();int fr=0;double nextf=0;
 for(;;t++){double T=t*dt;
  if(t%sub==0){ // tracers, buoyancy
   if(!stir&&T<Tp){F a=std::min(1.,T/.05)*std::min(1.,(Tp-T)/.25);acc+=M_PI*rj*rj*a*W*sub*PC;int m=acc;acc-=m;F ph=T*9,jx=c+nudge+.8*sinf(ph*1.3),jy=c+.8*sinf(ph+1);F rr=rj*sqrtf(a);for(int i=0;i<m;i++){F q=rr*sqrtf(r01(g)),b=6.2831853f*r01(g);p.push_back({jx+q*cosf(b),jy+q*sinf(b),h-3-r01(g)*W*a*sub*1.f});}}
   if(p.size()){advect(p,sub);if(t%(2*sub)==0){depo(p,1,cg,gx,gy,gz);
#pragma omp parallel for
   for(int z=0;z<h;z++)for(int y=0;y<n;y++)for(int x=0;x<n;x++)fz[id(x,y,z)]=-gb*std::min(1.f,cg[((size_t)z*n+y)*n+x]/PC);}}}
  step();
  if(!stir&&T<Tp){F a=std::min(1.,T/.05)*std::min(1.,(Tp-T)/.25);F ph=T*9,jx=c+nudge+.8*sinf(ph*1.3),jy=c+.8*sinf(ph+1),rr=rj*sqrtf(a);for(int z=h-4;z<h;z++)for(int y=c-10;y<c+10;y++)for(int x=c-10;x<c+10;x++){F d=hypotf(x+.5-jx,y+.5-jy);if(d<rr)force(id(x,y,z),.004f*sinf(ph*3.1f+z),.004f*cosf(ph*2.3f),-W*a,rh[id(x,y,z)]);}}
  if(stir){ // a round glass rod, 6 mm thick, going round 1.4 times a second on a 17 mm circle
   F sp=std::min(1.,T/.5),om_=2*M_PI*1.4*sp,ph=T<.5?2*M_PI*1.4*T*T:2*M_PI*1.4*(T-.25);F stop=1;if(T>3.2){double q=std::min(1.,(T-3.2)/.4);ph=2*M_PI*1.4*(2.95+.4*(q-q*q/2));stop=1-q;}
   F Rr=17e-3/dx,X=c+Rr*cosf(ph),Y=c+Rr*sinf(ph),v=Rr*om_*stop*dt,vx=-v*sinf(ph),vy=v*cosf(ph);
#pragma omp parallel for
   for(int z=14;z<h;z++)for(int y=std::max(0.f,Y-9);y<std::min((F)n,Y+9);y++)for(int x=std::max(0.f,X-9);x<std::min((F)n,X+9);x++)if(hypotf(x+.5-X,y+.5-Y)<6.86f){size_t q=id(x,y,z);if(!sol[q])force(q,vx,vy,0,rh[q]);}}
  if(t>=nextf){char b[99];sprintf(b,"%s/%04d.gz",out,fr);depo(p,1.5,gg,gx,gy,gz);save(b,gg,gx,gy,gz,1.f/(PC/3.375f*1.3f));double m=umax();if(fr%8==0){printf("frame %d T %.3f np %zu umax %.3f  %.1f steps/s\n",fr,T,p.size(),m,t/(omp_get_wtime()-w0));fflush(stdout);}if(!(m<.8)){puts("BLOWUP");return 1;}fr++;nextf+=sf;if(fr>=frames)break;if(fr%6==0)tidy(p);}}
 if(!stir&&nudge==0)dump("sim/pour.state",p);return 0;}

// two vortex rings fired at each other, after McKeown et al. (2018, 2020)
int rings(int n,int nz,F Re,int frames,int spf){init(n,n,nz);const F R=n*.0975,sg=.15*R,Gm=.034*2*M_PI*sg/.638*3.4,nu=Gm/Re;om=1/(3*nu+.5f);F c=n/2.;mkdir("sim/rings",0755);std::mt19937 g(5);std::uniform_real_distribution<F> r01(0,1);std::normal_distribution<F> nn;
 printf("R %.1f core %.2f Gamma %.3f nu %.2e om %.4f\n",R,sg,Gm,nu,om);
 // velocity from the vector potential of gaussian-core rings: solve on the (r,z) half-plane by summing thin rings
 F z0[2]={nz/2.f-1.7f*R,nz/2.f+1.7f*R};const int nt=360;vector<F> am(24),aph(24);for(int m=0;m<24;m++){am[m]=.012f*nn(g);aph[m]=6.28f*r01(g);}
 int rn=n*.75,zn=nz;vector<F> Ur((size_t)rn*zn),Uz((size_t)rn*zn); // field of one ring at z=0 (table: r, |z|)
#pragma omp parallel for schedule(dynamic)
 for(int k=0;k<zn;k++)for(int i=0;i<rn;i++){double r=i,z=k,ur=0,uz_=0;for(int a=0;a<nt;a++){double th=2*M_PI*(a+.5)/nt,px=R*cos(th),py=R*sin(th),X=r-px,Y=-py,Z=z,d2=X*X+Y*Y+Z*Z,d=sqrt(d2)+1e-6,q=d/sg,ker=(erf(q/sqrt(2.))-sqrt(2/M_PI)*q*exp(-q*q/2))/(d*d*d);double tx=-sin(th),ty=cos(th),dl=2*M_PI*R/nt;double cx=ty*Z,cz=tx*Y-ty*X;ur+=cx*ker*dl;uz_+=cz*ker*dl;}Ur[(size_t)k*rn+i]=Gm/(4*M_PI)*ur;Uz[(size_t)k*rn+i]=Gm/(4*M_PI)*uz_;}
#pragma omp parallel for
 for(int z=0;z<nz;z++)for(int y=0;y<n;y++)for(int x=0;x<n;x++){size_t q=id(x,y,z);F U=0,V=0,W=0;for(int s=0;s<2;s++){F X=x+.5-c,Y=y+.5-c,th=atan2f(Y,X),dz=0,dr=0;for(int m=0;m<12;m++){dz+=am[m+12*s*0]*(s?1:-1)*cosf((m+3)*th+aph[m]+s*2.1f*m);dr+=am[m+12]*cosf((m+3)*th+aph[m+12]+s*1.3f*m);}F r=hypotf(X,Y)*(1+dr),Z=z+.5-z0[s]+dz*R;F az=fabsf(Z);int i=std::min((int)r,rn-2),k=std::min((int)az,zn-2);F a=std::min(1.f,r-i),b=std::min(1.f,az-k);auto T=[&](vector<F>&t){return (1-a)*(1-b)*t[(size_t)k*rn+i]+a*(1-b)*t[(size_t)k*rn+i+1]+(1-a)*b*t[(size_t)(k+1)*rn+i]+a*b*t[(size_t)(k+1)*rn+i+1];};F ur=T(Ur)*(Z<0?-1:1),w=T(Uz);F sg_=s?-1:1;ur*=sg_;w*=sg_;F rr=hypotf(X,Y)+1e-6f;U+=ur*X/rr;V+=ur*Y/rr;W+=w;}
  ux[q]=U;uy[q]=V;uz[q]=W;rh[q]=1;}
 links();seteq();printf("umax0 %.3f\n",umax());
 vector<Pt> p[2];const size_t M=4000000;for(int s=0;s<2;s++)for(size_t i=0;i<M;i++){F th=6.2831853f*r01(g),q=1.75f*sg*sqrtf(r01(g)),b=6.2831853f*r01(g);F r=R+q*cosf(b);p[s].push_back({c+r*cosf(th),c+r*sinf(th),z0[s]+q*sinf(b)});}
 tidy(p[0]);tidy(p[1]);F PC=M/(2*M_PI*R*M_PI*powf(1.75*sg,2));int gx,gy,gz;vector<F> gg;double w0=omp_get_wtime();
 for(int fr=0;fr<frames;fr++){for(int s=0;s<2;s++){char b[99];sprintf(b,"sim/rings/%c%04d.gz","ab"[s],fr);depo(p[s],1,gg,gx,gy,gz);save(b,gg,gx,gy,gz,1/(PC*1.2f));}
  double m=umax();if(fr%8==0){F rm=0;for(size_t i=0;i<M;i+=100)rm+=hypotf(p[0][i].x-c,p[0][i].y-c);printf("frame %d umax %.3f mean radius/R0 %.2f  %.1f steps/s\n",fr,m,rm/(M/100)/R,fr*spf/(omp_get_wtime()-w0+1e-3));fflush(stdout);}if(!(m<.8)){puts("BLOWUP");return 1;}
  for(int k=0;k<spf;k++){step();if(k==9&&!(umax()<.8)){puts("BLOWUP");return 1;}if(k%4==3){advect(p[0],4);advect(p[1],4);}}if(fr%4==0){tidy(p[0]);tidy(p[1]);}}
 return 0;}

// Reynolds's pipe: parabolic inflow, a small bump on the wall, dye thread let in on the axis
int pipe(F Re,int D,int LD,int dye,int skip,int frames,int spf,const char*out,F bump){int n=D+4,L=D*LD;open_x=true;init(L,n,n);const F U=.06,nu=U*D/Re;om=1/(3*nu+.5f);F c=n/2.,R=D/2.;mkdir(out,0755);printf("nu %.2e om %.4f\n",nu,om);
 auto prof=[&](F y,F z){F r2=((y-c)*(y-c)+(z-c)*(z-c))/(R*R);return r2<1?2*U*(1-r2):0.f;};F bx=D*.55,br=D*bump;
 for(int z=0;z<n;z++)for(int y=0;y<n;y++)for(int x=0;x<L;x++){size_t i=id(x,y,z);F r=hypot(y+.5-c,z+.5-c);if(r>R)sol[i]=1;if(hypot(hypot(x+.5-bx,y+.5-(c-.2*R)),z+.5-(c-R))<br)sol[i]=1;rh[i]=1;ux[i]=sol[i]?0:prof(y+.5,z+.5);}
 links();seteq();vector<Pt> p;std::mt19937 g(3);std::uniform_real_distribution<F> r01(0,1);std::normal_distribution<F> nn;const F rd=D*.022;const F PC=60*(84.f/D)*(84.f/D)*(84.f/D);double acc=0;int gx,gy,gz;vector<F> gg;double w0=omp_get_wtime();
 for(long t=0;;t++){
  step();
#pragma omp parallel for
  for(int z=0;z<n;z++)for(int y=0;y<n;y++){size_t i=id(0,y,z),o=id(L-1,y,z),m=id(L-2,y,z);if(sol[i])continue;F r=std::min(1.03f,std::max(.97f,rh[id(1,y,z)]));force(i,prof(y+.5,z+.5),0,0,r);
   F u=ux[m],v=uy[m],w=uz[m];u=std::max(0.f,u);force(o,u,v,w,1);} // inlet, outlet
  if(t%4==0&&t>=dye){acc+=M_PI*rd*rd*2*U*4*PC;int m=acc;acc-=m;for(int i=0;i<m;i++){F q=rd*sqrtf(r01(g)),b=6.2831853f*r01(g);p.push_back({r01(g)*2*U*4,c+q*cosf(b),c+q*sinf(b)});}advect(p,4);if(t%2000==0)p.erase(std::remove_if(p.begin(),p.end(),[](const Pt&a){return a.x<-1e8f;}),p.end());}
  if(t%1000==0){double m=umax();printf("t %ld umax %.3f np %zu %.1f steps/s\n",t,m,p.size(),t/(omp_get_wtime()-w0));fflush(stdout);if(!(m<.8)){puts("BLOWUP");return 1;}}
  if(t>=skip&&(t-skip)%spf==0){int fr=(t-skip)/spf;if(fr>=frames)break;char b[99];sprintf(b,"%s/%04d.gz",out,fr);F sc=84.f/D;depo(p,sc,gg,gx,gy,gz);save(b,gg,gx,gy,gz,sc*sc*sc/(PC*1.2f));}}
 return 0;}
// a box of turbulence: random big swirls (3 or fewer waves across) left to break up. Writes swirl strength (vorticity size / 6 rms)
int boxt(int n,F Re,int skip,int frames,int spf){init(n,n,n);std::mt19937 g(11);std::normal_distribution<double> nn;struct M{double k[3],a[3],p;};vector<M> m;double e=0;
 for(int a=-3;a<=3;a++)for(int b=-3;b<=3;b++)for(int c=-3;c<=3;c++){int k2=a*a+b*b+c*c;if(k2<1||k2>9||(a<0||(a==0&&(b<0||(b==0&&c<0)))))continue;double v[3]={nn(g),nn(g),nn(g)},d=(v[0]*a+v[1]*b+v[2]*c)/k2,am=pow(k2,-.9);M q={{(double)a,(double)b,(double)c},{(v[0]-d*a)*am,(v[1]-d*b)*am,(v[2]-d*c)*am},6.2831853*(nn(g))};m.push_back(q);for(double x:q.a)e+=x*x/2;}
 const F u1=.055;double sc=u1*sqrt(3/e);const F nu=u1*(n/(2*M_PI*1.5))/Re;om=1/(3*nu+.5f);printf("nu %.2e om %.4f modes %zu\n",nu,om,m.size());
#pragma omp parallel for
 for(int z=0;z<n;z++)for(int y=0;y<n;y++)for(int x=0;x<n;x++){double u=0,v=0,w=0;for(auto&q:m){double c=cos(2*M_PI/n*(q.k[0]*(x+.5)+q.k[1]*(y+.5)+q.k[2]*(z+.5))+q.p);u+=q.a[0]*c;v+=q.a[1]*c;w+=q.a[2]*c;}size_t i=id(x,y,z);ux[i]=sc*u;uy[i]=sc*v;uz[i]=sc*w;rh[i]=1;}
 links();seteq();mkdir("sim/box",0755);vector<F> o((size_t)n*n*n);double w0=omp_get_wtime();
 for(int t=0;;t++){step();bool out=t>=skip&&(t-skip)%spf==0;if(!out&&t%200)continue;double E=0,Z=0;
#pragma omp parallel for reduction(+:E,Z)
 for(int z=0;z<n;z++)for(int y=0;y<n;y++)for(int x=0;x<n;x++){size_t i=id(x,y,z);E+=.5*(ux[i]*ux[i]+uy[i]*uy[i]+uz[i]*uz[i]);auto d=[&](F*q,int a){int xp=(x+(a==0))%n,xm=(x-(a==0)+n)%n,yp=(y+(a==1))%n,ym=(y-(a==1)+n)%n,zp=(z+(a==2))%n,zm=(z-(a==2)+n)%n;return .5f*(q[id(xp,yp,zp)]-q[id(xm,ym,zm)]);};F a=d(uz,1)-d(uy,2),b=d(ux,2)-d(uz,0),c=d(uy,0)-d(ux,1);F q=a*a+b*b+c*c;o[((size_t)z*n+y)*n+x]=q;Z+=q;}
 double V=(double)n*n*n,u=sqrt(E/V*2/3),ep=nu*Z/V,rms=sqrt(Z/V);if(t%200==0||(t-skip)%(20*spf)==0){printf("t %d u' %.4f eps %.2e eta/dx %.2f Re_lambda %.0f max w/rms %.1f  %.1f st/s\n",t,u,ep,pow(nu*nu*nu/ep,.25),u*u*sqrt(15/(nu*ep)),sqrt(*std::max_element(o.begin(),o.end()))/rms,t/(omp_get_wtime()-w0));fflush(stdout);}
 if(out){int f=(t-skip)/spf;if(f>=frames)break;for(auto&a:o)a=sqrtf(a);char b[99];sprintf(b,"sim/box/%04d.gz",f);save(b,o,n,n,n,1/(8*rms));if(f==0||f==frames-1){FILE*h=fopen(f?"sim/box_u1.f4":"sim/box_u0.f4","wb");for(F*q:{ux,uy,uz})for(int z=0;z<n;z++)for(int y=0;y<n;y++)fwrite(q+id(0,y,z),4,n,h);fclose(h);}}}
 return 0;}
int main(int c,char**v){std::string m=v[1];if(m=="tgv")return tgv(atoi(v[2]),atof(v[3]));
 if(m=="pour")return glass(false,atof(v[2]),1,v[3],atoi(v[4]));if(m=="stir")return glass(true,0,2,"sim/stir",atoi(v[2]));
 if(m=="rings")return rings(atoi(v[2]),atoi(v[3]),atof(v[4]),atoi(v[5]),atoi(v[6]));
 if(m=="box")return boxt(atoi(v[2]),atof(v[3]),atoi(v[4]),atoi(v[5]),atoi(v[6]));
 if(m=="pipe")return pipe(atof(v[2]),atoi(v[3]),atoi(v[4]),atoi(v[5]),atoi(v[6]),atoi(v[7]),atoi(v[8]),v[9],atof(v[10]));return 1;}
