// multi-particle collision dynamics (Malevanets-Kapral), 90 deg, n=10, kT=.4, dt=1
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;typedef uint64_t u64;struct R{u64 s;u64 n(){s^=s<<13;s^=s>>7;s^=s<<17;return s*0x2545F4914F6CDD1DULL;}float f(){return (n()>>40)*(1.f/16777216);}float g(){float a=sqrtf(-2*logf(f()+1e-8f));return a*cosf(6.2831853f*f());}}r{88172645463325252ULL};
struct P{float x,y,u,v;};int W,H;vector<P>p,p2;vector<float>cu,cv;vector<int>cn;vector<int8_t>wall;const float kT=.4f,sT=sqrtf(.4f);float U;double X0,Y0,Rr;bool cyl;
void sortp(){vector<int>c(W*H+1,0);auto id=[&](P&q){return min(H-1,int(q.y))*W+min(W-1,int(q.x));};for(auto&q:p)c[id(q)+1]++;for(int i=0;i<W*H;i++)c[i+1]+=c[i];p2.resize(p.size());for(auto&q:p)p2[c[id(q)]++]=q;swap(p,p2);}
R rt[16];vector<vector<float>>LU,LV;vector<vector<int>>LN;
void step(){float sx=r.f(),sy=r.f();int nt=omp_get_max_threads();long N=p.size();size_t M=(size_t)W*H;LU.resize(nt);LV.resize(nt);LN.resize(nt);
#pragma omp parallel num_threads(nt)
 {int id=omp_get_thread_num();R&r=rt[id];if(!r.s)r.s=(::r.s^(0x9E3779B97F4A7C15ULL*(id+3)))|1;auto&lu=LU[id];auto&lv=LV[id];auto&ln=LN[id];lu.assign(M,0);lv.assign(M,0);ln.assign(M,0);
#pragma omp for schedule(static)
 for(long i=0;i<N;i++){P&q=p[i];float ox=q.x,oy=q.y;q.x+=q.u;q.y+=q.v;
  if(cyl){float a=q.x-X0,b=q.y-Y0;if(a*a+b*b<Rr*Rr){q.x=ox;q.y=oy;q.u=-q.u;q.v=-q.v;}}
  if(q.y>=H)q.y-=H;if(q.y<0)q.y+=H;if(q.y>=H)q.y=0;if(q.x>=W)q.x-=W;if(q.x<0)q.x+=W;if(q.x>=W)q.x=0;
  if(cyl&&q.x<12){q.u=U+sT*r.g();q.v=sT*r.g();}
  int cy=int(q.y+sy),cx=int(q.x+sx);if(cy>=H)cy-=H;if(cx>=W)cx-=W;int c=cy*W+cx;lu[c]+=q.u;lv[c]+=q.v;ln[c]++;}
#pragma omp for schedule(static)
 for(size_t c=0;c<M;c++){float a=0,b=0;int n=0;for(int k=0;k<nt;k++){a+=LU[k][c];b+=LV[k][c];n+=LN[k][c];}
  if(cyl&&(wall[c]&1)&&n<10&&n>0){int k=10-n;float s=sqrtf(k*kT);a+=s*r.g();b+=s*r.g();n=10;}if(n){a/=n;b/=n;}cu[c]=a;cv[c]=b;cn[c]=n;wall[c]=(wall[c]&1)|((r.n()>>50&1)<<1);}
#pragma omp for schedule(static)
 for(long i=0;i<N;i++){P&q=p[i];int cy=int(q.y+sy),cx=int(q.x+sx);if(cy>=H)cy-=H;if(cx>=W)cx-=W;int c=cy*W+cx;float a=q.u-cu[c],b=q.v-cv[c];float s=(wall[c]&2)?1.f:-1.f;q.u=cu[c]-s*b;q.v=cv[c]+s*a;}
 }}
int main(int c,char**v){string m=v[1];
 if(m=="ladder"){ // srd ladder L  : equilibrium shear modes decay, wavelength L ; correlation of transverse momentum mode
  int L=atoi(v[2]);long n=atol(v[3]);r.s^=(u64)(c>4?atoi(v[4]):1)*0x9E3779B97F4A7C15ULL;H=L;W=L;cyl=false;cu.resize(W*H);cv=cu;cn.resize(W*H);wall.assign(W*H,0);double k=2*M_PI/L;for(int i=0;i<W*H*10;i++)p.push_back(P{r.f()*W,r.f()*H,sT*r.g(),sT*r.g()});
  int lag=max(1,int(1/(.115*k*k)/8));int K=9;vector<array<double,4>>h;for(long t=0;t<n*lag;t++){if(t%lag==0){array<double,4>a{0,0,0,0};for(auto&q:p){double cy=cos(k*q.y),sy=sin(k*q.y),cx=cos(k*q.x),sx=sin(k*q.x);a[0]+=q.u*cy;a[1]+=q.u*sy;a[2]+=q.v*cx;a[3]+=q.v*sx;}h.push_back(a);}step();if(t%50==0)sortp();}
  vector<double>C(K,0);for(int d=0;d<K;d++){long m2=h.size()-d;for(long i=0;i<m2;i++)for(int q=0;q<4;q++)C[d]+=h[i][q]*h[i+d][q]/m2;}
  printf("L %d lag %d samples %zu nu(lag2..4) %.4f  nu(2..8) %.4f\n",L,lag,h.size(),-log(C[4]/C[2])/(k*k*lag*2),-log(C[8]/C[2])/(k*k*lag*6));return 0;}
 if(m=="shear"){ if(c>4)r.s^=(u64)atoi(v[4])*0x9E3779B97F4A7C15ULL; // shear L boxes seed removeDrift // square boxes (a long box would let the wave break up by itself)
 H=W=atoi(v[2]);int ns=atoi(v[3]);cyl=false;cu.resize(W*H);cv=cu;cn.resize(W*H);double k=2*M_PI/H,S1=0,S2=0;int T1=max(3,int(.15/(.12*k*k))),T2=int(1.25/(.12*k*k));vector<double>A1,A2;
 for(int z=0;z<ns;z++){wall.assign(W*H,0);p.clear();for(int i=0;i<W*H*10;i++){P q{r.f()*W,r.f()*H,0,sT*r.g()};q.u=.12f*sinf(k*q.y)+sT*r.g();p.push_back(q);}
  if(c<=5||atoi(v[5])){double mu=0,mv=0;for(auto&q:p){mu+=q.u;mv+=q.v;}mu/=p.size();mv/=p.size();for(auto&q:p){q.u-=mu;q.v-=mv;}} // take out each box's overall drift: left in, it smears the averaged wave and adds kT/N*(T1+T2)/2 = 0.006
  for(int t=0;t<=T2;t++){if(t==T1||t==T2){double s=0;for(auto&q:p)s+=q.u*sin(k*q.y);s*=2./p.size();(t==T1?A1:A2).push_back(s);(t==T1?S1:S2)+=s;}step();if(t%60==59)sortp();}}
 double nu=-log(S2/S1)/(k*k*(T2-T1)),e=0;for(int z=0;z<ns;z++){double q=-log((S2-A2[z])/(S1-A1[z]))/(k*k*(T2-T1));e+=(q-nu)*(q-nu);}printf("L %d boxes %d nu %.4f +- %.4f\n",H,ns,nu,sqrt(e*(ns-1.)/ns));return 0;}
 if(m=="visc"){W=H=256;cyl=false;cu.resize(W*H);cv=cu;cn.resize(W*H);wall.assign(W*H,0);for(int i=0;i<W*H*10;i++){P q{r.f()*W,r.f()*H,0,sT*r.g()};q.u=.2f*sinf(2*M_PI*q.y/H)+sT*r.g();p.push_back(q);}double k=2*M_PI/H,a0=0;sortp();
  for(int t=0;t<=4500;t++){if(t%750==0){double s=0;for(auto&q:p)s+=q.u*sin(k*q.y);s*=2./p.size();if(t==750)a0=s;if(t>750)printf("t %d amp %.4f nu %.4f\n",t,s,-log(s/a0)/(k*k*(t-750)));}step();if(t%60==0)sortp();}return 0;}
 int D=atoi(v[2]);U=atof(v[3]);int n=atoi(v[4]),ev=atoi(v[5]);W=14*D;H=7*D;cyl=true;X0=3.5*D;Y0=H/2.;Rr=D/2.;cu.resize(W*H);cv=cu;cn.resize(W*H);wall.assign(W*H,0);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){double d=hypot(x-X0,y-Y0);if(d<Rr+1.5)wall[y*W+x]=1;}
 for(size_t i=0;i<(size_t)W*H*10;i++){P q{r.f()*W,r.f()*H,U+sT*r.g(),sT*r.g()};if(hypot(q.x-X0,q.y-Y0)>Rr)p.push_back(q);}sortp();
 int b=3;int nx=W/b,ny=H/b;FILE*f=fopen(m=="zoom"?"/dev/null":"sim/srd.bin","wb");int hd[4]={nx,ny,D,ev};fwrite(hd,4,4,f);vector<float>o(nx*ny*3,0);
 if(m=="zoom"){ // srd zoom D U 0 1 ck sched out ; lines "step mode b x0 y0 nx ny"  mode0: particles in rect [x0,x0+nx]x[y0,y0+ny]
  fclose(f);FILE*g=fopen(v[6],"rb");fseek(g,0,SEEK_END);size_t k=ftell(g)/16;rewind(g);p.resize(k);if(fread(p.data(),16,k,g)!=k)return 1;fclose(g);ifstream q(v[7]);FILE*o=fopen(v[8],"wb");long st,t=0;int md;double B,x0,y0;int NX,NY;
  while(q>>st>>md>>B>>x0>>y0>>NX>>NY){while(t<st){step();if(++t%50==0)sortp();}
   if(md==0){vector<P>z;for(auto&a:p)if(a.x>x0&&a.x<x0+NX&&a.y>y0&&a.y<y0+NY)z.push_back(a);int zn=z.size();fwrite(&zn,4,1,o);fwrite(z.data(),16,zn,o);}
   else{vector<float>w(NX*NY*3,0);for(auto&a:p){int i=floor((a.x-x0)/B),j=floor((a.y-y0)/B);if(i>=0&&j>=0&&i<NX&&j<NY){float*e=&w[(j*NX+i)*3];e[0]++;e[1]+=a.u;e[2]+=a.v;}}for(int i=0;i<NX*NY;i++)if(w[i*3]>0){w[i*3+1]/=w[i*3];w[i*3+2]/=w[i*3];}fwrite(w.data(),4,w.size(),o);}}
  fclose(o);return 0;}
 for(int t=1;t<=n;t++){step();if(t%50==0)sortp();if(t%5==0)for(auto&q:p){int i=q.x/b,j=q.y/b;if(i<nx&&j<ny){float*z=&o[(j*nx+i)*3];z[0]++;z[1]+=q.u;z[2]+=q.v;}}
  if(t%ev==0){for(int i=0;i<nx*ny;i++){float k=o[i*3];if(k>0){o[i*3+1]/=k;o[i*3+2]/=k;}o[i*3]=k/(ev/5)/(b*b);}fwrite(o.data(),4,o.size(),f);fflush(f);fill(o.begin(),o.end(),0);if(t%(ev*20)==0){FILE*g=fopen("sim/srd.tmp","wb");fwrite(p.data(),16,p.size(),g);fclose(g);rename("sim/srd.tmp","sim/srd.ck");}}}
}
