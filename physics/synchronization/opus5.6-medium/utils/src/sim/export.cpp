// Runs every metronome scene and writes motion (240 samples a second) and tick times.
//  usage: export <outdir>
#include "sim.h"
#include <string>
#include <fstream>
struct Cfg{const char*name;int n;double Mb;bool fixed;double sp,odd;int seed;double T0,T1;double d0;double cq;};
const double F0=1.73,AMP=.785,THC=.24,MU=5e-4;// small-swing frequency (about 200 ticks a minute), swing 45 deg, kick at 14 deg, rolling friction
Sys make(const Cfg&C){mt19937 R(C.seed);auto U=[&]{return (R()+.5)/4294967296.;};auto G=[&]{return sqrt(-2*log(U()))*cos(6.283185307*U());};
 Sys s;s.fixed=C.fixed;s.cb=0;s.mu=MU;s.x=s.v=s.t=0;s.M=C.Mb*1e-3+C.n*.0828;s.ticks.resize(C.n);double P=0;
 for(int i=0;i<C.n;i++){Met q;q.m=.0226;q.r=.0225;double w0=6.283185307*F0*(1+C.sp*G());if(C.odd&&i==11)w0*=1+C.odd;q.I=q.m*q.r*g/(w0*w0);q.c=C.cq*q.I;q.thc=THC;q.J=3.14159265*q.c*AMP*AMP/(2*sqrt(AMP*AMP-THC*THC));
  double ph=6.283185307*U();if(C.n==2)ph=i?-C.d0:0;if(C.n==1)ph=0;q.th=AMP*cos(ph);q.w=-AMP*w0*sin(ph);P+=q.m*q.r*cos(q.th)*q.w;s.p.push_back(q);}
 if(!s.fixed)s.v=-P/s.M;return s;}
int main(int c,char**a){string D=a[1];Cfg L[]={{"a",24,800,0,.002,0,1,0,110,0,.5},{"f",24,800,1,.002,0,1,0,12,0,.5},{"f10",24,800,1,.002,0,1,600,612,0,.5},{"s",1,60,0,0,0,1,20,45,0,.5},{"p",2,300,0,0,0,1,0,60,.9,.5},{"o",24,800,0,.002,.25,1,30,60,0,.5}};
 for(auto&C:L){Sys s=make(C);double h=1./4800;FILE*f=fopen((D+"/"+C.name+".bin").c_str(),"wb");long k=0;double cy=0,sy=0;int m=0;double xm=0,x0=1e9,x1=-1e9;
  while(s.t<C.T1){if(k%20==0&&s.t>=C.T0-1e-9){vector<float>o{(float)(s.x*1e3)};for(auto&q:s.p)o.push_back(q.th);for(auto&q:s.p){double w0=sqrt(q.m*g*q.r/q.I);o.push_back(acos(1-(1-cos(q.th))-q.w*q.w/(2*w0*w0)));}for(auto&q:s.p){double w0=sqrt(q.m*g*q.r/q.I);o.push_back(atan2(-q.w/w0,2*sin(q.th/2)));}fwrite(o.data(),4,o.size(),f);}
   if(k%4800==0&&(C.n!=24||k%24000==0)&&s.t>=C.T0){double A=0,B=0,z=9,Z=0;for(auto&q:s.p){double w0=sqrt(q.m*g*q.r/q.I),p=atan2(-q.w/w0,2*sin(q.th/2)),am=acos(1-(1-cos(q.th))-q.w*q.w/(2*w0*w0));A+=cos(p);B+=sin(p);z=min(z,am);Z=max(Z,am);}printf("%s t%5.1f R %.3f swing %.1f..%.1f board travel in last sec %.2f mm\n",C.name,s.t,hypot(A,B)/C.n,z*57.3,Z*57.3,x1-x0);}
   if(k%4800==0)x0=1e9,x1=-1e9;x0=min(x0,s.x*1e3);x1=max(x1,s.x*1e3);
   s.step(h);k++;}
  fclose(f);ofstream j(D+"/"+C.name+".json");j<<"[";for(int i=0;i<C.n;i++){j<<(i?",[":"[");bool z=0;for(double t:s.ticks[i])if(t>=C.T0){j<<(z?",":"")<<t-C.T0;z=1;}j<<"]";}j<<"]";}}
