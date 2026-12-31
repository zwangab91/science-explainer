// Egg drop: MLS-MPM (white = viscous fluid, yolk = soft Maxwell gel) + rigid shell shards coupled via the grid. cgs units.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef float R;
struct V{R x,y,z;}; static V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};} static V operator*(V a,R s){return{a.x*s,a.y*s,a.z*s};}
static R dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static V cr(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
struct M{R a[9];}; static M mul(const M&A,const M&B){M C;for(int i=0;i<3;i++)for(int j=0;j<3;j++)C.a[i*3+j]=A.a[i*3]*B.a[j]+A.a[i*3+1]*B.a[3+j]+A.a[i*3+2]*B.a[6+j];return C;}
static V mv(const M&A,V v){return{A.a[0]*v.x+A.a[1]*v.y+A.a[2]*v.z,A.a[3]*v.x+A.a[4]*v.y+A.a[5]*v.z,A.a[6]*v.x+A.a[7]*v.y+A.a[8]*v.z};}
static M T(const M&A){return{{A.a[0],A.a[3],A.a[6],A.a[1],A.a[4],A.a[7],A.a[2],A.a[5],A.a[8]}};}
const R dx=.2,L=28,H=14; const int NX=L/dx,NZ=H/dx; const R g=981;
struct P{V x,v;M C,b;R J,m,vol;int t;int s;V r;}; // t 0 white 1 yolk 2 shell
struct Cell{R m,x,y,z;};
struct Sh{V x,v,w;M Q;R m;M I0;};
static M inv(const M&A){const R*a=A.a;R d=a[0]*(a[4]*a[8]-a[5]*a[7])-a[1]*(a[3]*a[8]-a[5]*a[6])+a[2]*(a[3]*a[7]-a[4]*a[6]);d=1/d;return{{(a[4]*a[8]-a[5]*a[7])*d,(a[2]*a[7]-a[1]*a[8])*d,(a[1]*a[5]-a[2]*a[4])*d,(a[5]*a[6]-a[3]*a[8])*d,(a[0]*a[8]-a[2]*a[6])*d,(a[2]*a[3]-a[0]*a[5])*d,(a[3]*a[7]-a[4]*a[6])*d,(a[1]*a[6]-a[0]*a[7])*d,(a[0]*a[4]-a[1]*a[3])*d}};}
// egg: long axis y, radius profile
static R prof(R u){return 2.2f*sqrt(max(0.f,1-u*u))*(1+.12f*u);} const R HL=2.9;
int main(int c,char**v){R vz=atof(v[1]),vx=atof(v[2]),wy=atof(v[3]),tend=atof(v[4]);R dt=c>5?atof(v[5]):5e-5;R sp=c>6?atof(v[6]):.1;
 mt19937 rg(getenv("SEED")?atoi(getenv("SEED")):5);uniform_real_distribution<R>U(0,1);vector<P>p;V c0{L/2-2,L/2,2.46f};
 V yc{-.35,-.75,.2};R yr=1.5;
 for(R x=-2.6;x<2.6;x+=sp)for(R y=-HL;y<HL;y+=sp)for(R z=-2.6;z<2.6;z+=sp){V r{x+(U(rg)-.5f)*sp*.6f,y+(U(rg)-.5f)*sp*.6f,z+(U(rg)-.5f)*sp*.6f};R ry=r.y/HL;if(fabs(ry)>1)continue;if(hypot(r.x,r.z)>prof(ry)-.09f||hypot(r.x,r.y,r.z)>9)continue;
  P q;q.r=r;q.t=hypot(r.x-yc.x,r.y-yc.y,r.z-yc.z)<yr;q.vol=sp*sp*sp;q.m=q.vol*1.035;q.s=-1;p.push_back(q);}
 // shards: Voronoi, small near the impact point (bottom), large on top
 vector<V>sd;rg.seed(getenv("SEED")?atoi(getenv("SEED")):5);for(int i=0;i<260;i++){R u=U(rg)*2-1,a=U(rg)*6.2832f;V d{prof(u)*cos(a),u*HL,prof(u)*sin(a)};R w=d.z<-1.2?.9:d.z<.4?.42:.07;if(U(rg)<w)sd.push_back(d);}
 int S=sd.size();vector<Sh>s(S);{int n=7000*.01/(sp*sp)*1.0;double A=0;vector<V>q;for(int i=0;i<n*3;i++){R u=2*(i+.5f)/(n*3)-1,a=i*2.399963f;R rr=prof(u);if(U(rg)*2.4>hypot(rr,.9f*fabs(u)*2.2f))continue;q.push_back({rr*cos(a),u*HL,rr*sin(a)});}
  R mp=5.8/q.size();for(auto r:q){int b=0;R bd=1e9;for(int k=0;k<S;k++){V d=r-sd[k];R e=dot(d,d);if(e<bd){bd=e;b=k;}}P o;o.r=r;o.t=2;o.s=b;o.m=mp;o.vol=mp/2.2;p.push_back(o);s[b].m+=mp;s[b].x=s[b].x+r*mp;}}
 V w{0,wy,0};for(auto&h:s){if(h.m>0)h.x=h.x*(1/h.m);h.Q={{1,0,0,0,1,0,0,0,1}};h.I0={{0,0,0,0,0,0,0,0,0}};}
 for(auto&q:p){if(q.t==2){Sh&h=s[q.s];q.r=q.r-h.x;V r=q.r;R d=dot(r,r)+.01;R*a=h.I0.a;a[0]+=q.m*(d-r.x*r.x);a[4]+=q.m*(d-r.y*r.y);a[8]+=q.m*(d-r.z*r.z);a[1]-=q.m*r.x*r.y;a[3]-=q.m*r.x*r.y;a[2]-=q.m*r.x*r.z;a[6]-=q.m*r.x*r.z;a[5]-=q.m*r.y*r.z;a[7]-=q.m*r.y*r.z;}
  V r=q.t==2?q.r+s[q.s].x:q.r;q.x=c0+r;q.v=V{vx,0,vz}+cr(w,r);q.C={{0,-w.z,w.y,w.z,0,-w.x,-w.y,w.x,0}};q.b={{1,0,0,0,1,0,0,0,1}};q.J=1;}
 for(auto&h:s){h.v=V{vx,0,vz}+cr(w,h.x);h.x=h.x+c0;h.w=w;}
 int N=p.size();fprintf(stderr,"N %d shards %d\n",N,S);
 vector<Cell>G((size_t)NX*NX*NZ);const R id=1/dx,D=4*id*id;const R c2=1100*1100.;const R mu=getenv("MU")?atof(getenv("MU")):2.5,muW=getenv("GW")?atof(getenv("GW")):100,tauW=.1,muY=3000,etaY=6,tauY=.35;
 const R DR=atof(getenv("DR"));int nsl=NX/4+1;vector<vector<int>>B(nsl);int zmax=NZ;
 FILE*f=fopen(c>7?v[7]:"sim.bin","wb");int hd[2]={N,S};fwrite(hd,4,2,f);for(auto&q:p){int k[2]={q.t,q.s};fwrite(k,4,2,f);fwrite(&q.r,4,3,f);}
 int fr=0;double t=0;const double fdt=1/240.;double wt=omp_get_wtime();
 for(int it=0;t<tend;it++){
  if(t>=(fr<=96?fr/720.:96/720.+(fr-96)*fdt)-1e-9){for(auto&q:p)fwrite(&q.x,4,3,f);for(auto&h:s){fwrite(&h.x,4,3,f);fwrite(h.Q.a,4,9,f);}double e=0,mz=0,xm=0;for(auto&q:p){e+=.5*q.m*dot(q.v,q.v);mz=max<double>(mz,q.x.z);xm=max<double>(xm,fabs(q.x.x-L/2));}if(fr%12==0)fprintf(stderr,"f%d t%.3f KE %.0f zmax %.2f xmax %.2f wall %.0f\n",fr,t,e,mz,xm,omp_get_wtime()-wt);fr++;}
  R zm=0;
  #pragma omp parallel for reduction(max:zm)
  for(int i=0;i<N;i++)zm=max(zm,p[i].x.z);
  zmax=min(NZ,(int)(zm*id)+4);
  #pragma omp parallel for
  for(int i=0;i<NX;i++)for(int j=0;j<NX;j++)memset(&G[((size_t)i*NX+j)*NZ],0,sizeof(Cell)*zmax);
  for(auto&b:B)b.clear();for(int i=0;i<N;i++)B[(int)(p[i].x.x*id-.5f)/4].push_back(i);
  for(int col=0;col<2;col++)
  #pragma omp parallel for schedule(dynamic,1)
  for(int k=col;k<nsl;k+=2)for(int i:B[k]){P&q=p[i];int bx=q.x.x*id-.5f,by=q.x.y*id-.5f,bz=q.x.z*id-.5f;R fx[3]={q.x.x*id-bx,q.x.y*id-by,q.x.z*id-bz};R wg[3][3];for(int a=0;a<3;a++){R u=fx[a];wg[0][a]=.5f*(1.5f-u)*(1.5f-u);wg[1][a]=.75f-(u-1)*(u-1);wg[2][a]=.5f*(u-.5f)*(u-.5f);}
   M A;for(int a=0;a<9;a++)A.a[a]=q.C.a[a]*q.m;
   if(q.t<2){R pr=1.035f*c2*(q.J-1);if(q.J>1)pr*=q.t?.3f:.02f;R e=q.t?etaY:mu;R k=-dt*q.vol*D;R tr=(q.b.a[0]+q.b.a[4]+q.b.a[8])/3;
    for(int a=0;a<3;a++)for(int b=0;b<3;b++){R st=e*(q.C.a[a*3+b]+q.C.a[b*3+a]);if(a==b)st+=pr;st+=(q.t?muY:muW)*(q.b.a[a*3+b]-(a==b?tr:0));A.a[a*3+b]+=k*st;}}
   V mvv=q.v*q.m;for(int a=0;a<3;a++)for(int b=0;b<3;b++){Cell*cc=&G[((size_t)(bx+a)*NX+by+b)*NZ+bz];for(int d=0;d<3;d++){R wt=wg[a][0]*wg[b][1]*wg[d][2];V dp{(a-fx[0])*dx,(b-fx[1])*dx,(d-fx[2])*dx};V m=mvv+mv(A,dp);Cell&n=cc[d];n.m+=wt*q.m;n.x+=wt*m.x;n.y+=wt*m.y;n.z+=wt*m.z;}}}
  const R fl=.2; // floor height
  #pragma omp parallel for
  for(int i=0;i<NX;i++)for(int j=0;j<NX;j++){Cell*cc=&G[((size_t)i*NX+j)*NZ];for(int k=0;k<zmax;k++){Cell&n=cc[k];if(n.m<=0)continue;R im=1/n.m;n.x*=im;n.y*=im;n.z*=im;n.z-=g*dt;if(k*dx<=fl+1e-4&&n.z<0){R dv=-n.z;n.z=0;R sp=hypot(n.x,n.y);R f=max(0.f,1-.3f*dv/max(sp,1e-6f))*exp(-dt*DR);n.x*=f;n.y*=f;}if(i<3||i>NX-4)n.x=0;if(j<3||j>NX-4)n.y=0;}}
  vector<V>sv(S,{0,0,0}),sl(S,{0,0,0});
  #pragma omp parallel for schedule(static)
  for(int i=0;i<N;i++){P&q=p[i];int bx=q.x.x*id-.5f,by=q.x.y*id-.5f,bz=q.x.z*id-.5f;R fx[3]={q.x.x*id-bx,q.x.y*id-by,q.x.z*id-bz};R wg[3][3];for(int a=0;a<3;a++){R u=fx[a];wg[0][a]=.5f*(1.5f-u)*(1.5f-u);wg[1][a]=.75f-(u-1)*(u-1);wg[2][a]=.5f*(u-.5f)*(u-.5f);}
   V nv{0,0,0};M C{};for(int a=0;a<3;a++)for(int b=0;b<3;b++){Cell*cc=&G[((size_t)(bx+a)*NX+by+b)*NZ+bz];for(int d=0;d<3;d++){R w=wg[a][0]*wg[b][1]*wg[d][2];V u{cc[d].x*w,cc[d].y*w,cc[d].z*w};nv=nv+u;R dp[3]={(a-fx[0]),(b-fx[1]),(d-fx[2])};for(int e=0;e<3;e++){C.a[e]+=4*id*u.x*dp[e];C.a[3+e]+=4*id*u.y*dp[e];C.a[6+e]+=4*id*u.z*dp[e];}}}
   q.v=nv;if(q.t==2)continue;q.C=C;q.x=q.x+nv*dt;R tr=C.a[0]+C.a[4]+C.a[8];q.J*=1+dt*tr;q.J=min(max(q.J,.6f),1.02f);
   {M A=C;for(int a=0;a<9;a++)A.a[a]=A.a[a]*dt+(a%4==0);q.b=mul(mul(A,q.b),T(A));R t3=(q.b.a[0]+q.b.a[4]+q.b.a[8])/3;R k=dt/(q.t?tauY:tauW);if(t3>2.2)k+=.05;for(int a=0;a<9;a++)q.b.a[a]+=k*((a%4==0)-q.b.a[a]);}
   q.x.x=min(max(q.x.x,.7f),L-.7f);q.x.y=min(max(q.x.y,.7f),L-.7f);q.x.z=min(max(q.x.z,fl+.02f),H-.7f);}
  for(auto&q:p)if(q.t==2){Sh&h=s[q.s];sv[q.s]=sv[q.s]+q.v*q.m;sl[q.s]=sl[q.s]+cr(q.x-h.x,q.v)*q.m;}
  for(int k=0;k<S;k++){Sh&h=s[k];if(h.m<=0)continue;h.v=sv[k]*(1/h.m);M I=mul(mul(h.Q,h.I0),T(h.Q));h.w=mv(inv(I),sl[k]);R wl=sqrt(dot(h.w,h.w));if(wl>150)h.w=h.w*(150/wl);h.x=h.x+h.v*dt;
   V w=h.w*dt;M K{{1,-w.z,w.y,w.z,1,-w.x,-w.y,w.x,1}};h.Q=mul(K,h.Q);V a{h.Q.a[0],h.Q.a[3],h.Q.a[6]},b{h.Q.a[1],h.Q.a[4],h.Q.a[7]};a=a*(1/sqrt(dot(a,a)));b=b-a*dot(a,b);b=b*(1/sqrt(dot(b,b)));V c=cr(a,b);h.Q={{a.x,b.x,c.x,a.y,b.y,c.y,a.z,b.z,c.z}};}
  vector<R>lo(S,9);for(auto&q:p)if(q.t==2){Sh&h=s[q.s];q.x=h.x+mv(h.Q,q.r);lo[q.s]=min(lo[q.s],q.x.z);}
  for(int k=0;k<S;k++)if(lo[k]<fl+.03f)s[k].x.z+=fl+.03f-lo[k];
  for(auto&q:p)if(q.t==2){Sh&h=s[q.s];q.x=h.x+mv(h.Q,q.r);V w=h.w;q.v=h.v+cr(w,q.x-h.x);q.C={{0,-w.z,w.y,w.z,0,-w.x,-w.y,w.x,0}};q.x.x=min(max(q.x.x,.7f),L-.7f);q.x.y=min(max(q.x.y,.7f),L-.7f);q.x.z=min(max(q.x.z,.25f),H-.7f);}
  t+=dt;}
 fclose(f);fprintf(stderr,"frames %d wall %.0f\n",fr,omp_get_wtime()-wt);}
