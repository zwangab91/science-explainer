#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
using namespace std;const int NM=20000;
int main(int c,char**v){int halo=atoi(v[1]);float dt=atof(v[2]);int ns=atoi(v[3]),ev=atoi(v[4]);
FILE*f=fopen("cache/ic.bin","rb");fseek(f,0,2);int N=ftell(f)/28;rewind(f);vector<float>b(N*7);fread(b.data(),4,N*7,f);fclose(f);
vector<float>h2(2000);f=fopen("cache/halo.bin","rb");fread(h2.data(),4,2000,f);fclose(f);
vector<float>x(N),y(N),z(N),u(N),w(N),q(N),m(N),ax(N),ay(N),az(N);for(int i=0;i<N;i++){float*p=&b[i*7];x[i]=p[0];y[i]=p[1];z[i]=p[2];u[i]=p[3];w[i]=p[4];q[i]=p[5];m[i]=p[6]*4.30091e-6f;}
const float K=1.02271e-3f; // km/s -> kpc/Myr
auto acc=[&]{
#pragma omp parallel for schedule(dynamic,500)
for(int i=0;i<N;i++){float X=x[i],Y=y[i],Z=z[i],a=0,b=0,c=0;float*px=x.data(),*py=y.data(),*pz=z.data(),*pm=m.data();
#pragma omp simd reduction(+:a,b,c)
for(int j=0;j<NM;j++){float dx=px[j]-X,dy=py[j]-Y,dz=pz[j]-Z,r=dx*dx+dy*dy+dz*dz+.16f,s=1/sqrtf(r);s=pm[j]*s*s*s;a+=dx*s;b+=dy*s;c+=dz*s;}
if(halo){float r=sqrtf(X*X+Y*Y+Z*Z)+1e-3f,t=min(r*10,1998.f);int k=t;float h=h2[k]+(h2[k+1]-h2[k])*(t-k);h/=r*r;a-=X*h;b-=Y*h;c-=Z*h;}
ax[i]=a;ay[i]=b;az[i]=c;}};
char nm[64];sprintf(nm,"cache/gal%d.f16",halo);f=fopen(nm,"wb");vector<_Float16>o(N*3);
auto dump=[&]{for(int i=0;i<N;i++){o[i*3]=x[i];o[i*3+1]=y[i];o[i*3+2]=z[i];}fwrite(o.data(),2,N*3,f);};
acc();dump();for(int s=1;s<=ns;s++){float k=.5f*dt*K;
#pragma omp parallel for
for(int i=0;i<N;i++){u[i]+=ax[i]*k;w[i]+=ay[i]*k;q[i]+=az[i]*k;x[i]+=u[i]*dt*K;y[i]+=w[i]*dt*K;z[i]+=q[i]*dt*K;}
acc();
#pragma omp parallel for
for(int i=0;i<N;i++){u[i]+=ax[i]*k;w[i]+=ay[i]*k;q[i]+=az[i]*k;}
if(s%ev==0)dump();}
fclose(f);}
