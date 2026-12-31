// Two pendulum clocks on one heavy frame. Huygens' curved cheeks make the swing time independent of the swing size, so the pendulums obey
// s'' = -(g/L) s exactly; the only link is the tiny rocking of the frame, which loses energy (cb) when it moves.
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <vector>
int main(int c,char**a){double k=atof(a[1]),cb=atof(a[2]),A=atof(a[3])/57.3,sp=atof(a[4]),T=atof(a[5]),d0=atof(a[6])/57.3,M=atof(a[7]),Q=atof(a[8]);const char*out=c>9?a[9]:0;
 double L=.2286,m=.23,g=9.81,w0=sqrt(g/L),th[2],w[2],W[2]={w0*(1-sp/2),w0*(1+sp/2)},x=0,v=0,tc=.4*A;double cw=w0/Q,J=3.14159265*cw*A*A/(2*sqrt(A*A-tc*tc));
 for(int i=0;i<2;i++)th[i]=A*cos(i*d0),w[i]=-A*w0*sin(i*d0);double h=1./2400;long n=T/h;FILE*f=out?fopen(out,"wb"):0;
 for(long q=0;q<n;q++){double t=q*h;if(q%(n/12)==0)printf("%5.1f min dphi %4.0f frame %.4f mm\n",t/60,57.3*remainder(atan2(-w[0]/w0,th[0])-atan2(-w[1]/w0,th[1]),6.2831853),x*1e3);
  if(f&&q%20==0&&(t<12||t>=1800&&t<1812)){float o[3]={(float)th[0],(float)th[1],(float)(x*1e3)};fwrite(o,4,3,f);}
  double F[2],s=0;for(int i=0;i<2;i++){F[i]=-W[i]*W[i]*th[i]-cw*w[i];s+=F[i];}
  double ax=(-k*x-cb*v-m*L*s)/(M);for(int i=0;i<2;i++){double o=th[i];w[i]+=h*(F[i]-ax/L);th[i]+=h*w[i];if(o<tc&&th[i]>=tc)w[i]+=J;if(o>-tc&&th[i]<=-tc)w[i]-=J;}v+=h*ax;x+=h*v;}}
