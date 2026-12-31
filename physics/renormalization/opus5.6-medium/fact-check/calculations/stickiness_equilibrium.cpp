// own multi-particle collision code, decay of thermal sideways ripples; n=10,kT=.4,dt=1,90 deg
#include <bits/stdc++.h>
using namespace std;
int main(int c,char**v){int L=atoi(v[1]);long T=atol(v[2]);int seed=atoi(v[3]);double A=atof(v[4]);mt19937_64 g(seed);normal_distribution<float>n(0,sqrt(.4));uniform_real_distribution<float>u(0,1);int N=10*L*L;vector<float>x(N),y(N),a(N),b(N);double k=2*M_PI/L;
 int lag=max(1,(int)(.25/(.115*k*k)+.5));vector<array<double,4>>H;vector<float>ca(L*L),cb(L*L);vector<int>cn(L*L),id(N);vector<char>s(L*L);
 for(int i=0;i<N;i++){x[i]=u(g)*L;y[i]=u(g)*L;a[i]=n(g)+A*sin(k*y[i]);b[i]=n(g)+A*sin(k*x[i]);}
 {double ma=0,mb=0;for(int i=0;i<N;i++){ma+=a[i];mb+=b[i];}for(int i=0;i<N;i++){a[i]-=ma/N;b[i]-=mb/N;}}
 for(long t=0;t<T;t++){ if(t%lag==0){array<double,4>q{0,0,0,0};for(int i=0;i<N;i++){double sy=sin(k*y[i]),cy=cos(k*y[i]),sx=sin(k*x[i]),cx=cos(k*x[i]);q[0]+=a[i]*sy;q[1]+=a[i]*cy;q[2]+=b[i]*sx;q[3]+=b[i]*cx;}H.push_back(q);}
  float ox=u(g),oy=u(g);fill(ca.begin(),ca.end(),0);fill(cb.begin(),cb.end(),0);fill(cn.begin(),cn.end(),0);
  for(int i=0;i<N;i++){x[i]+=a[i];y[i]+=b[i];x[i]-=L*floorf(x[i]/L);y[i]-=L*floorf(y[i]/L);int X=(int)(x[i]+ox)%L,Y=(int)(y[i]+oy)%L;int q=Y*L+X;id[i]=q;ca[q]+=a[i];cb[q]+=b[i];cn[q]++;}
  uint64_t r=0;for(int q=0;q<L*L;q++){if(q%64==0)r=g();s[q]=r>>(q%64)&1;if(cn[q]){ca[q]/=cn[q];cb[q]/=cn[q];}}
  for(int i=0;i<N;i++){int q=id[i];float p=a[i]-ca[q],w=b[i]-cb[q];if(s[q]){a[i]=ca[q]-w;b[i]=cb[q]+p;}else{a[i]=ca[q]+w;b[i]=cb[q]-p;}}}
 if(A==0){int K=9;vector<double>C(K);for(int d=0;d<K;d++)for(size_t i=0;i+d<H.size();i++)for(int m=0;m<4;m++)C[d]+=H[i][m]*H[i+d][m]/(H.size()-d);
  printf("L %d lag %d nu(1..5) %.4f nu(1..4) %.4f\n",L,lag,-log(C[5]/C[1])/(k*k*lag*4),-log(C[4]/C[1])/(k*k*lag*3));}
 else for(auto&q:H)printf("%.5f ",(q[0]+q[2])/N),fflush(stdout);
 puts("");}
