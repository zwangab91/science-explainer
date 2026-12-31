// Double pendulum, own check: Hamiltonian form, Bulirsch-Stoer extrapolation, 33-digit numbers (__float128).
// Two uniform rods (30 cm, 60 g), 250 g at the elbow and at the tip, no friction, released at rest at 2.1 rad.
#include <quadmath.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
typedef __float128 Q;
static const Q g=9.81Q,L=.3Q,mb=.25Q,mr=.06Q,I1=mr*L*L/3+(2*mb+mr)*L*L,I2=mr*L*L/3+mb*L*L,C=(mr/2+mb)*L*L,G1=(mr/2+2*mb+mr)*g*L,G2=(mr/2+mb)*g*L;
struct S{Q a,b,p,q;};
static S F(const S&s){Q c=C*cosq(s.a-s.b),d=I1*I2-c*c,w=(I2*s.p-c*s.q)/d,v=(I1*s.q-c*s.p)/d,k=C*w*v*sinq(s.a-s.b);return{w,v,-k-G1*sinq(s.a),k-G2*sinq(s.b)};}
static S ax(const S&s,Q h,const S&k){return{s.a+h*k.a,s.b+h*k.b,s.p+h*k.p,s.q+h*k.q};}
static S mid(S s,Q H,int n){Q h=H/n;S z0=s,z1=ax(s,h,F(s));for(int i=1;i<n;i++){S z2=ax(z0,2*h,F(z1));z0=z1;z1=z2;}S f=F(z1);return{(z0.a+z1.a+h*f.a)/2,(z0.b+z1.b+h*f.b)/2,(z0.p+z1.p+h*f.p)/2,(z0.q+z1.q+h*f.q)/2};}
static S step(const S&s,Q H,int K){std::vector<S>T(K);for(int i=0;i<K;i++){T[i]=mid(s,H,2*(i+1));for(int j=i-1;j>=0;j--){Q r=Q(i+1)/(j+1);r=r*r-1;S&A=T[j];const S&B=T[j+1];A={B.a+(B.a-A.a)/r,B.b+(B.b-A.b)/r,B.p+(B.p-A.p)/r,B.q+(B.q-A.q)/r};}}return T[0];}
static double gap(const S&x,const S&y){return hypot((double)(L*(sinq(x.a)-sinq(y.a)+sinq(x.b)-sinq(y.b))),(double)(L*(cosq(x.a)-cosq(y.a)+cosq(x.b)-cosq(y.b))));}
static Q en(const S&s){S f=F(s);return I1*f.a*f.a/2+I2*f.b*f.b/2+C*cosq(s.a-s.b)*f.a*f.b-G1*cosq(s.a)-G2*cosq(s.b);}
// time at which the tips are 10 cm apart, for several starting gaps
static void part(double A,const std::vector<double>&g0,int n,int K,std::vector<double>&o,double Tm=20){int m=g0.size();Q H=Q(1)/n;S b{(Q)A,(Q)A,0,0};std::vector<S>s(m);for(int i=0;i<m;i++)s[i]={(Q)A+(Q)g0[i]/L,(Q)A,0,0};o.assign(m,-1);std::vector<double>pg(m,0);Q e0=en(b);
 for(int t=1;t<=Tm*n;t++){b=step(b,H,K);bool all=true;for(int i=0;i<m;i++)if(o[i]<0){all=false;s[i]=step(s[i],H,K);double d=gap(b,s[i]);if(d>.1)o[i]=(t-1+(.1-pg[i])/(d-pg[i]))/n;pg[i]=d;}if(all)break;}
 if(getenv("E"))printf("   energy error %.1e of the full swing\n",(double)fabsq((en(b)-e0)/G1));}
int main(){std::vector<double>g0{7e-5,7e-8,1e-10,1.7e-15},o;
 setenv("E","1",1);for(auto c:{std::pair<int,int>{120,8},{240,8},{240,10}}){part(2.1,g0,c.first,c.second,o);printf("steps/s %d, order %d: hair %.2f s, virus %.2f s, atom %.2f s, proton %.2f s\n",c.first,2*c.second,o[0],o[1],o[2],o[3]);}unsetenv("E");
 // seconds gained per factor of ten, 24 nearby releases
 double s=0,lo=9,hi=0;int N=24;for(int i=0;i<N;i++){part(2.04+.005*i,{7e-5,1.7e-15},120,7,o,30);double r=(o[1]-o[0])/log10(7e-5/1.7e-15);s+=r;lo=std::min(lo,r);hi=std::max(hi,r);}printf("seconds gained per factor of ten, 24 releases from 117 to 124 degrees: mean %.2f, range %.2f to %.2f\n",s/N,lo,hi);}
