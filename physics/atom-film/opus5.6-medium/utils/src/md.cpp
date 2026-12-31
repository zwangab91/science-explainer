// rigid SPC/E water MD, 512 molecules, NVE after equilibration; writes positions in nm
#include <bits/stdc++.h>
using namespace std; typedef double D;
int main(){const int M=512,N=M*3;D L=2.486,rc=0.9,al=2.0;const D ke=138.935458;D qO=-.8476,qH=.4238,sg=.3166,ep=.650;
 D mO=15.999,mH=1.008,dOH=.1,dHH=.16330;vector<D>x(N*3),v(N*3),f(N*3),x0(N*3);mt19937 g(5);normal_distribution<D>n(0,1);
 D q[3]={qO,qH,qH},m[3]={mO,mH,mH};
 for(int i=0;i<M;i++){D c[3]={(i%8+.5)*L/8,(i/8%8+.5)*L/8,(i/64+.5)*L/8};D a[3],b[3];D s=0;for(auto&z:a){z=n(g);s+=z*z;}for(auto&z:a)z/=sqrt(s);
  s=0;for(auto&z:b)z=n(g);for(int k=0;k<3;k++)s+=a[k]*b[k];for(int k=0;k<3;k++)b[k]-=s*a[k];s=0;for(auto z:b)s+=z*z;for(auto&z:b)z/=sqrt(s);
  D h=54.735*M_PI/180;for(int k=0;k<3;k++){x[i*9+k]=c[k];x[i*9+3+k]=c[k]+dOH*(cos(h)*a[k]+sin(h)*b[k]);x[i*9+6+k]=c[k]+dOH*(cos(h)*a[k]-sin(h)*b[k]);}}
 D kT=.0083145*300;for(int i=0;i<N;i++)for(int k=0;k<3;k++)v[i*3+k]=n(g)*sqrt(kT/m[i%3]);
 auto force=[&](){fill(f.begin(),f.end(),0);D erc=erfc(al*rc)/(rc*rc)+2*al/sqrt(M_PI)*exp(-al*al*rc*rc)/rc;
  #pragma omp parallel
  {vector<D>F(N*3,0);
  #pragma omp for schedule(dynamic,8)
  for(int i=0;i<M;i++)for(int j=i+1;j<M;j++){D s[3],r2=0;for(int k=0;k<3;k++){D d=x[i*9+k]-x[j*9+k];s[k]=-L*nearbyint(d/L);d+=s[k];r2+=d*d;}
   if(r2>1.15*1.15)continue; if(r2<rc*rc){D i2=sg*sg/r2,i6=i2*i2*i2;D ff=24*ep*(2*i6*i6-i6)/r2;for(int k=0;k<3;k++){D d=x[i*9+k]-x[j*9+k]+s[k];F[i*9+k]+=ff*d;F[j*9+k]-=ff*d;}}
   for(int a=0;a<3;a++)for(int b=0;b<3;b++){D d[3],r2=0;for(int k=0;k<3;k++){d[k]=x[i*9+a*3+k]-x[j*9+b*3+k]+s[k];r2+=d[k]*d[k];}if(r2>rc*rc)continue;D r=sqrt(r2);
    D ff=ke*q[a]*q[b]*(erfc(al*r)/r2+2*al/sqrt(M_PI)*exp(-al*al*r2)/r-erc)/r;for(int k=0;k<3;k++){F[i*9+a*3+k]+=ff*d[k];F[j*9+b*3+k]-=ff*d[k];}}}
  #pragma omp critical
  for(int i=0;i<N*3;i++)f[i]+=F[i];}};
 int P[3][2]={{0,1},{0,2},{1,2}};D dd[3]={dOH,dOH,dHH};D dt=.001;
 auto shake=[&](bool vel){for(int i=0;i<M;i++)for(int it=0;it<60;it++){D e=0;for(int c=0;c<3;c++){int a=i*9+P[c][0]*3,b=i*9+P[c][1]*3;D ia=1/m[P[c][0]],ib=1/m[P[c][1]];D r[3],r0[3],s=0,p=0;
   for(int k=0;k<3;k++){r[k]=x[a+k]-x[b+k];r0[k]=x0[a+k]-x0[b+k];s+=r[k]*r[k];p+=r[k]*r0[k];}
   if(!vel){D df=s-dd[c]*dd[c];e=max(e,fabs(df));D l=df/(2*(ia+ib)*p);for(int k=0;k<3;k++){x[a+k]-=l*ia*r0[k];x[b+k]+=l*ib*r0[k];}}
   else{D rv=0;for(int k=0;k<3;k++)rv+=r[k]*(v[a+k]-v[b+k]);e=max(e,fabs(rv)*.001);D l=rv/(s*(ia+ib));for(int k=0;k<3;k++){v[a+k]-=l*ia*r[k];v[b+k]+=l*ib*r[k];}}}
   if(e<1e-8)break;}};
 x0=x;shake(true);force();FILE*o=fopen("out/md.bin","wb");int eq=8000,fr=0;
 for(int st=0;st<eq+5*760;st++){for(int i=0;i<N*3;i++)v[i]+=.5*dt*f[i]/m[i/3%3];x0=x;for(int i=0;i<N*3;i++)x[i]+=dt*v[i];auto xu=x;shake(false);for(int i=0;i<N*3;i++)v[i]+=(x[i]-xu[i])/dt;
  force();for(int i=0;i<N*3;i++)v[i]+=.5*dt*f[i]/m[i/3%3];x0=x;shake(true);
  D K=0;for(int i=0;i<N*3;i++)K+=.5*m[i/3%3]*v[i]*v[i];D T=2*K/(6*M*.0083145);if(st<eq){D s=sqrt(1+.02*(300/T-1));if(st<1500)s=sqrt(300/T);for(auto&z:v)z*=s;}
  if(st%1000==0)fprintf(stderr,"%d T=%.0f\n",st,T);
  if(st>=eq&&(st-eq)%5==0){vector<float>w(x.begin(),x.end());fwrite(w.data(),4,w.size(),o);fr++;}}
 fprintf(stderr,"frames %d\n",fr);}
