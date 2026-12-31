// decay of an imposed ripple u=A sin(ky), boxes L x L, with/without removing each box's overall drift
#include <bits/stdc++.h>
using namespace std;
int main(int c,char**v){int L=atoi(v[1]),B=atoi(v[2]),fix=atoi(v[3]);double A=atof(v[4]);mt19937_64 g(atoi(v[5]));normal_distribution<float>n(0,sqrt(.4));uniform_real_distribution<float>u(0,1);int N=10*L*L;vector<float>x(N),y(N),a(N),b(N),ca(L*L),cb(L*L);vector<int>cn(L*L),id(N);vector<char>s(L*L);double k=2*M_PI/L;int T1=max(3,int(.15/(.12*k*k))),T2=int(1.25/(.12*k*k));vector<double>P,Q;
 for(int z=0;z<B;z++){double ma=0,mb=0;for(int i=0;i<N;i++){x[i]=u(g)*L;y[i]=u(g)*L;a[i]=n(g)+A*sin(k*y[i]);b[i]=n(g);ma+=a[i];mb+=b[i];}if(fix)for(int i=0;i<N;i++){a[i]-=ma/N;b[i]-=mb/N;}
 for(int t=0;t<=T2;t++){if(t==T1||t==T2){double q=0;for(int i=0;i<N;i++)q+=a[i]*sin(k*y[i]);(t==T1?P:Q).push_back(2*q/N);}
  float ox=u(g),oy=u(g);fill(ca.begin(),ca.end(),0);fill(cb.begin(),cb.end(),0);fill(cn.begin(),cn.end(),0);
  for(int i=0;i<N;i++){x[i]+=a[i];y[i]+=b[i];x[i]-=L*floorf(x[i]/L);y[i]-=L*floorf(y[i]/L);int X=(int)(x[i]+ox)%L,Y=(int)(y[i]+oy)%L;int q=Y*L+X;id[i]=q;ca[q]+=a[i];cb[q]+=b[i];cn[q]++;}
  uint64_t r=0;for(int q=0;q<L*L;q++){if(q%64==0)r=g();s[q]=r>>(q%64)&1;if(cn[q]){ca[q]/=cn[q];cb[q]/=cn[q];}}
  for(int i=0;i<N;i++){int q=id[i];float p=a[i]-ca[q],w=b[i]-cb[q];if(s[q]){a[i]=ca[q]-w;b[i]=cb[q]+p;}else{a[i]=ca[q]+w;b[i]=cb[q]-p;}}}}
 double S=0,R=0;for(int z=0;z<B;z++){S+=P[z];R+=Q[z];}double K=k*k*(T2-T1),nu=-log(R/S)/K,e=0;for(int z=0;z<B;z++){double q=-log((R-Q[z])/(S-P[z]))/K;e+=(q-nu)*(q-nu);}printf("L %d drift removed %d A %.2f boxes %d nu %.4f +- %.4f\n",L,fix,A,B,nu,sqrt(e*(B-1.)/B));}
