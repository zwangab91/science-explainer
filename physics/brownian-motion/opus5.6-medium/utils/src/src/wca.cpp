// WCA fluid + one big ball, 2D or 3D, periodic box, velocity Verlet + weak bulk thermostat off. Usage: wca dim L n R M sub frames dt T seed out sig
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std;
int main(int c,char**v){int d=atoi(v[1]);double L=atof(v[2]);int n=atoi(v[3]);double R=atof(v[4]),M=atof(v[5]);int sub=atoi(v[6]),F=atoi(v[7]);double dt=atof(v[8]),T=atof(v[9]);int seed=atoi(v[10]);double s=atof(v[12]),m=d==2?s*s:s*s*s;T*=m; // energy per particle grows with particle mass: same warmth per kg, same speed
 mt19937 g(seed);normal_distribution<double>N(0,1);int k=d==2?ceil(sqrt(n*1.35)):ceil(cbrt(n*1.35));double a=L/k;
 vector<double>x,y,z,vx,vy,vz;double bx=L/2,by=L/2,bz=d==3?L/2:0,ux=0,uy=0,uz=0;vector<int>o;for(int i=0;i<(d==2?k*k:k*k*k);i++)o.push_back(i);shuffle(o.begin(),o.end(),g);
 for(int i:o){double X=(i%k+.5)*a,Y=(i/k%k+.5)*a,Z=d==3?(i/k/k+.5)*a:0;double q=hypot(X-bx,Y-by,Z-bz);if(q<R+s*.55||(int)x.size()>=n)continue;x.push_back(X);y.push_back(Y);z.push_back(Z);double q0=sqrt(T/m);vx.push_back(q0*N(g));vy.push_back(q0*N(g));vz.push_back(d==3?q0*N(g):0);}
 n=x.size();ux=sqrt(T/M)*N(g);uy=sqrt(T/M)*N(g);uz=d==3?sqrt(T/M)*N(g):0;double rc=s*pow(2,1./6),e=T;int C=max(3,(int)(L/rc));double cs=L/C;int Cz=d==3?C:1;vector<int>h(C*C*Cz),nx(n);vector<double>fx(n),fy(n),fz(n);double Bx,By,Bz;vector<char>in(n,0);vector<float>hit;
 auto mi=[&](double q){return q-L*round(q/L);};
 auto force=[&](){fill(h.begin(),h.end(),-1);for(int i=0;i<n;i++){fx[i]=fy[i]=fz[i]=0;int a=(int)(x[i]/cs)%C,b=(int)(y[i]/cs)%C,q=d==3?(int)(z[i]/cs)%C:0;int I=(q*C+b)*C+a;nx[i]=h[I];h[I]=i;}Bx=By=Bz=0;
  for(int q=0;q<Cz;q++)for(int b=0;b<C;b++)for(int a=0;a<C;a++)for(int dz=(d==3?-1:0);dz<=(d==3?1:0);dz++)for(int dy=-1;dy<=1;dy++)for(int dx=-1;dx<=1;dx++){int J=(((q+dz+Cz)%Cz)*C+(b+dy+C)%C)*C+(a+dx+C)%C;for(int i=h[(q*C+b)*C+a];i>=0;i=nx[i])for(int j=h[J];j>=0;j=nx[j])if(j>i){double X=mi(x[i]-x[j]),Y=mi(y[i]-y[j]),Z=d==3?mi(z[i]-z[j]):0,r=X*X+Y*Y+Z*Z;if(r<rc*rc){double w=s*s/r;w=w*w*w;double f=24*e*(2*w*w-w)/r;fx[i]+=f*X;fy[i]+=f*Y;fz[i]+=f*Z;fx[j]-=f*X;fy[j]-=f*Y;fz[j]-=f*Z;}}}
  for(int i=0;i<n;i++){double X=mi(x[i]-bx),Y=mi(y[i]-by),Z=d==3?mi(z[i]-bz):0,r=sqrt(X*X+Y*Y+Z*Z),q=r-(R-s*.5);if(q<rc){double w=pow(s/q,6),f=24*e*(2*w*w-w)/q/r;fx[i]+=f*X;fy[i]+=f*Y;fz[i]+=f*Z;Bx-=f*X;By-=f*Y;Bz-=f*Z;if(!in[i]){in[i]=1;hit.push_back(i);hit.push_back(X/r);hit.push_back(Y/r);hit.push_back(Z/r);}}else if(q>rc*1.05)in[i]=0;}};
 force();FILE*o1=fopen((string(v[11])+".pos").c_str(),"wb"),*o2=fopen((string(v[11])+".ball").c_str(),"wb"),*o3=fopen((string(v[11])+".hit").c_str(),"wb");double Ux=0,Uy=0,Uz=0,E0=0;int eq=sub*60;
 vector<float>P(n*3);for(int st=-eq;st<(long)F*sub;st++){if(st==0)hit.clear();
  auto kick=[&](){for(int i=0;i<n;i++){vx[i]+=.5*dt*fx[i]/m;vy[i]+=.5*dt*fy[i]/m;vz[i]+=.5*dt*fz[i]/m;}ux+=.5*dt*Bx/M;uy+=.5*dt*By/M;uz+=.5*dt*Bz/M;};
  kick();auto w=[&](double q){q=fmod(q,L);return q<0?q+L:q;};for(int i=0;i<n;i++){x[i]=w(x[i]+dt*vx[i]);y[i]=w(y[i]+dt*vy[i]);if(d==3)z[i]=w(z[i]+dt*vz[i]);}bx=w(bx+dt*ux);by=w(by+dt*uy);if(d==3)bz=w(bz+dt*uz);if(st>=0){Ux+=dt*ux;Uy+=dt*uy;Uz+=dt*uz;}force();kick();
  if(st<0&&st%20==0){double K=0;for(int i=0;i<n;i++)K+=m*(vx[i]*vx[i]+vy[i]*vy[i]+vz[i]*vz[i]);double q=sqrt(T*d*n/K);for(int i=0;i<n;i++){vx[i]*=q;vy[i]*=q;vz[i]*=q;}}
  if(st>=0&&st%sub==0){for(int i=0;i<n;i++){P[i*3]=mi(x[i]-bx)+Ux;P[i*3+1]=mi(y[i]-by)+Uy;P[i*3+2]=d==3?mi(z[i]-bz)+Uz:0;}fwrite(P.data(),4,n*3,o1);float b[7]={(float)Ux,(float)Uy,(float)Uz,(float)ux,(float)uy,(float)uz,(float)(hit.size()/4)};fwrite(b,4,7,o2);fwrite(hit.data(),4,hit.size(),o3);hit.clear();
   if(st%(sub*100)==0){double K=0;for(int i=0;i<n;i++)K+=m*(vx[i]*vx[i]+vy[i]*vy[i]+vz[i]*vz[i]);printf("%d n %d T/T0 %.3f ball %.2f %.2f %.2f\n",st/sub,n,K/d/n/T,Ux,Uy,Uz);fflush(stdout);}}}
}
