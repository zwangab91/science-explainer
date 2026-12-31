// 1000 double pendulums, double precision, only for the crowd scene
#include <vector>
#define run run1
// double pendulum: two uniform rods + end weights, exact Lagrangian, RK4 in long double / __float128-free
#include <cmath>
typedef double D;
struct Pm{D I1,I2,C,g1,g2;D c1,c2;};
static void f(const Pm&p,const D*s,D*o){D a=s[0],b=s[1],w=s[2],v=s[3];D d=a-b,c=cos(d),sn=sin(d);
 D r1=-p.C*v*v*sn-p.g1*sin(a)-p.c1*w-p.c2*(w-v),r2=p.C*w*w*sn-p.g2*sin(b)+p.c2*(w-v);D m=p.C*c,det=p.I1*p.I2-m*m;
 o[0]=w;o[1]=v;o[2]=(r1*p.I2-m*r2)/det;o[3]=(p.I1*r2-m*r1)/det;}
extern "C" void run(const double*pm,double a,double b,double da,int n,double dt,int sub,double*out){Pm p{pm[0],pm[1],pm[2],pm[3],pm[4],pm[5],pm[6]};D s[4]={(D)a+(D)da,(D)b,0,0},k[4][4],t[4];D h=(D)dt/sub;
 for(int i=0;i<n;i++){for(int j=0;j<4;j++)out[i*4+j]=s[j];for(int q=0;q<sub;q++){f(p,s,k[0]);for(int j=0;j<4;j++)t[j]=s[j]+h/2*k[0][j];f(p,t,k[1]);for(int j=0;j<4;j++)t[j]=s[j]+h/2*k[1][j];f(p,t,k[2]);for(int j=0;j<4;j++)t[j]=s[j]+h*k[2][j];f(p,t,k[3]);for(int j=0;j<4;j++)s[j]+=h/6*(k[0][j]+2*k[1][j]+2*k[2][j]+k[3][j]);}}}
extern "C" double energy(const double*pm,const double*s){return .5*pm[0]*s[2]*s[2]+.5*pm[1]*s[3]*s[3]+pm[2]*cos(s[0]-s[1])*s[2]*s[3]-pm[3]*cos(s[0])-pm[4]*cos(s[1]);}
#undef run
extern "C" void crowd(const double*pm,double a,double b,const double*da,int m,int n,double dt,int sub,float*o){
#pragma omp parallel for schedule(dynamic)
 for(int i=0;i<m;i++){std::vector<double> t(n*4);run1(pm,a,b,da[i],n,dt,sub,t.data());for(int k=0;k<n;k++){o[(size_t)(i*(size_t)n+k)*2]=t[k*4];o[(i*(size_t)n+k)*2+1]=t[k*4+1];}}}
