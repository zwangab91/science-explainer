#include "sim.h"
// argv: n Mboard(g) cb mu fixed spread seed T mode
int main(int c,char**a){int n=atoi(a[1]);double Mb=atof(a[2])*1e-3,cb=atof(a[3]),mu=atof(a[4]);int fx=atoi(a[5]);double sp=atof(a[6]);int seed=atoi(a[7]);double T=atof(a[8]);double thc=atof(a[9]),f0=atof(a[10]),Amp=atof(a[11]),Qc=atof(a[12]);
 mt19937 R(seed);auto U=[&]{return (R()+.5)/4294967296.;};auto G=[&]{return sqrt(-2*log(U()))*cos(6.283185307*U());};
 Sys s;s.fixed=fx;s.cb=cb;s.mu=mu;s.x=s.v=s.t=0;double m=.0226,r=.0225,box=.0828;s.M=Mb+n*box;s.ticks.resize(n);
 for(int i=0;i<n;i++){Met q;q.m=m;q.r=r;double w0=6.283185307*f0*(1+sp*G());q.I=m*g*r/(w0*w0);q.c=Qc*q.I;q.thc=thc;
  double A=Amp;q.J=q.c*w0*A*3.14159265/2/sqrt(1-pow(thc/A,2))*1.0;/*energy balance: loss pi c w A^2 per cycle = 2*J*w*sqrt(A^2-thc^2)*/
  q.J=3.14159265*q.c*w0*A*A/(2*w0*sqrt(A*A-thc*thc));
  double ph=6.283185307*U();if(getenv("ODD")&&i==n-1){double z=1+atof(getenv("ODD"));q.I/=z*z;q.c/=z*z;q.J/=z*z;w0*=z;}if(n==2)ph=i?atof(a[13]):0;q.th=A*cos(ph);q.w=-A*w0*sin(ph);s.p.push_back(q);}
 double h=5e-4;double nxt=0;while(s.t<T){s.step(h);if(s.t>=nxt){nxt+=T/12;double C=0,S=0,amin=9,amax=0;for(auto&q:s.p){double w0=sqrt(q.m*g*q.r/q.I);double p=atan2(-q.w/w0/1.0,q.th);C+=cos(p);S+=sin(p);double A=acos(1-(1-cos(q.th))-q.w*q.w/(2*w0*w0));amin=min(amin,A);amax=max(amax,A);}
  printf("t %6.1f R %.3f amp %.1f-%.1f x %.2fmm",s.t,hypot(C,S)/n,amin*57.3,amax*57.3,s.x*1e3);if(n==2){auto&p=s.p[0];auto&q=s.p[1];double w0=2*3.14159*f0;double d=remainder(atan2(-p.w/w0,p.th)-atan2(-q.w/w0,q.th),6.2831853);printf(" dphi %.0f",d*57.3);}puts("");}}
 for(int i=0;i<min(n,4);i++){auto&k=s.ticks[i];if(k.size()>40)printf("rate %.4f ticks/s\n",20/(k.back()-k[k.size()-21]));}}
