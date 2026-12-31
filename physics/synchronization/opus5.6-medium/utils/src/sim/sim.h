// N metronomes on a rolling board. Exact equations (no small-angle or phase approximation).
//  I th'' = -m g r sin(th) - c th' - m r x'' cos(th) + kicks ;  (M+..) x'' = -sum m r (th'' cos - th'^2 sin) - cb x' - friction
//  th = angle of the hidden heavy end from straight down (positive = to the right). The rod seen above the pivot leans the other way.
#include <cstdio>
#include <cmath>
#include <vector>
#include <random>
#include <cstdlib>
using namespace std;
const double g=9.81;
struct Met{double m,r,I,c,J,thc;double th,w;};
struct Sys{vector<Met>p;double M,cb,mu;bool fixed;double x,v,t;
 vector<vector<double>>ticks;
 void acc(const vector<double>&th,const vector<double>&w,double v,vector<double>&a,double&ax){
  double A=M,B=-cb*v-(mu>0?mu*M*g*tanh(v/1e-4):0);
  for(size_t i=0;i<p.size();i++){auto&q=p[i];double c=cos(th[i]),s=sin(th[i]),mr=q.m*q.r;double f=(-mr*g*s-q.c*w[i])/q.I;
   A-=mr*mr*c*c/q.I;B-=mr*(f*c-w[i]*w[i]*s);}
  ax=fixed?0:B/A;
  for(size_t i=0;i<p.size();i++){auto&q=p[i];double mr=q.m*q.r;a[i]=(-mr*g*sin(th[i])-q.c*w[i]-mr*ax*cos(th[i]))/q.I;}}
 double lastax=0;
 void step(double h){size_t n=p.size();vector<double>th(n),w(n),k1(n),k2(n),k3(n),k4(n),w1(n),w2(n),w3(n),w4(n),T(n),W(n);double X1,X2,X3,X4,v1,v2,v3,v4;
  for(size_t i=0;i<n;i++)th[i]=p[i].th,w[i]=p[i].w;
  acc(th,w,v,k1,X1);w1=w;v1=v;for(size_t i=0;i<n;i++)T[i]=th[i]+h/2*w1[i],W[i]=w[i]+h/2*k1[i];
  v2=v+h/2*X1;w2=W;acc(T,W,v2,k2,X2);for(size_t i=0;i<n;i++)T[i]=th[i]+h/2*w2[i],W[i]=w[i]+h/2*k2[i];
  v3=v+h/2*X2;w3=W;acc(T,W,v3,k3,X3);for(size_t i=0;i<n;i++)T[i]=th[i]+h*w3[i],W[i]=w[i]+h*k3[i];
  v4=v+h*X3;w4=W;acc(T,W,v4,k4,X4);
  lastax=X1;if(!fixed){x+=h/6*(v1+2*v2+2*v3+v4);v+=h/6*(X1+2*X2+2*X3+X4);}
  for(size_t i=0;i<n;i++){double o=p[i].th;p[i].th+=h/6*(w1[i]+2*w2[i]+2*w3[i]+w4[i]);p[i].w+=h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]);
   double c=p[i].thc,nw=p[i].th;double k=0;if(o<c&&nw>=c)k=1;if(o>-c&&nw<=-c)k=-1;
   if(k){p[i].w+=k*p[i].J/p[i].I;ticks[i].push_back(t+h);
    if(!fixed){double A=M;for(auto&q:p)A-=pow(q.m*q.r*cos(q.th),2)/q.I;double dv=-p[i].m*p[i].r*cos(nw)*k*p[i].J/p[i].I/A;v+=dv;for(auto&q:p)q.w-=q.m*q.r*cos(q.th)*dv/q.I;/* internal kick: total momentum is unchanged */}}}
  t+=h;}
};
