// Cluster collision: N-body dark matter + galaxies, axisymmetric hydro for the gas (MUSCL + HLL). Units kpc, Myr, 1e10 Msun.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
#include <array>
using namespace std;typedef float F;
const double G=4.49854e-2;
struct H{double M,r200,c,rs,rc,v0,x0,Rt;double norm;vector<double>P;
 double mfun(double r){double x=r/rs;return log(1+x)-x/(1+x);}
 double Mt(double r){return r<r200?M*mfun(r)/mfun(r200):M;}
 double rhog(double r){double x=(r+0)/rs;double s=sqrt(r*r+rc*rc)/rs;double k=r<r200?1:exp(-(r-r200)/(.15*r200));return norm/(s*(1+s)*(1+s))*k;}
 void init(double fb){norm=1;double m=0;for(int i=0;i<4000;i++){double r=(i+.5)*r200/4000;m+=4*M_PI*r*r*rhog(r)*r200/4000;}norm=fb*M/m;
  P.assign(8001,0);double dr=2.5*r200/8000;for(int i=7999;i>=0;i--){double r=(i+.5)*dr;P[i]=P[i+1]+rhog(r)*G*Mt(r)/(r*r)*dr;}}
 double p(double r){double t=r/(2.5*r200)*8000;int i=min(7999,(int)t);return P[i]+(P[i+1]-P[i])*min(1.,t-i);}
};
const int NZ=1000,NR=300;const double D=6;const double ZL=-3000;
int id(int i,int j){return j*NZ+i;}
int main(){
 H A{1.5e5,2300,3},B{1.5e4,1070,7.2};A.rs=A.r200/A.c;B.rs=B.r200/B.c;A.rc=.12*A.r200*.6;B.rc=.04*B.r200;A.init(.17);B.init(.17);
 // zero-energy orbit at separation s0
 double s0=3000,mt=A.M+B.M,vr=sqrt(2*G*mt/s0);A.v0=vr*B.M/mt;B.v0=-vr*A.M/mt;A.x0=-s0*B.M/mt;B.x0=s0*A.M/mt; // B comes from +z moving to -z
 fprintf(stderr,"vrel %.0f km/s\n",vr*977.8);
 mt19937 g(5);uniform_real_distribution<double>U(0,1);normal_distribution<double>Nn;
 int na=20000,nb=8000,ga=260,gb=70;int N=na+nb+ga+gb;vector<F>x(N),y(N),z(N),u(N),v(N),w(N),m(N);
 for(int i=0;i<N;i++){bool b=(i>=na&&i<na+nb)||i>=na+nb+ga;bool gal=i>=na+nb;H&h=b?B:A;double t=U(g)*h.mfun(h.r200),lo=0,hi=h.r200;if(gal)t*=.8;for(int k=0;k<50;k++){double q=.5*(lo+hi);(h.mfun(q)<t?lo:hi)=q;}
  double r=lo+1;if(gal&&(i==na+nb||i==na+nb+ga))r=2;double c=2*U(g)-1,s=sqrt(1-c*c),ph=2*M_PI*U(g);x[i]=r*s*cos(ph);y[i]=r*s*sin(ph);z[i]=r*c+h.x0;
  double sg=0;double dl=log(2*h.r200/r)/200;for(int k=0;k<200;k++){double q=r*exp((k+.5)*dl);double rho=q<h.r200?1/((q/h.rs)*(1+q/h.rs)*(1+q/h.rs)):0;sg+=rho*G*h.Mt(q)/q*dl;}double r0=1/((r/h.rs)*(1+r/h.rs)*(1+r/h.rs));sg=sqrt(sg/r0);if(gal&&(i==na+nb||i==na+nb+ga))sg*=.05;
  double lim=.95*sqrt(2*G*h.M/h.r200*h.c*1.2);double a,b1,c1;do{a=Nn(g)*sg;b1=Nn(g)*sg;c1=Nn(g)*sg;}while(a*a+b1*b1+c1*c1>lim*lim*1.2);u[i]=a;v[i]=b1;w[i]=c1+h.v0;m[i]=gal?0:G*(b?B.M/nb:A.M/na);}
 vector<F>ax(N),ay(N),az(N);int ND=na+nb;
 auto force=[&](F X,F Y,F Z,F&a,F&b,F&c){F p=0,q=0,r=0;F*px=&x[0],*py=&y[0],*pz=&z[0],*pm=&m[0];
 #pragma omp simd reduction(+:p,q,r)
 for(int j=0;j<ND;j++){F dx=px[j]-X,dy=py[j]-Y,dz=pz[j]-Z,s=1/sqrtf(dx*dx+dy*dy+dz*dz+900.f);s=pm[j]*s*s*s;p+=dx*s;q+=dy*s;r+=dz*s;}a=p;b=q;c=r;};
 auto acc=[&]{
 #pragma omp parallel for schedule(dynamic,200)
 for(int i=0;i<N;i++)force(x[i],y[i],z[i],ax[i],ay[i],az[i]);};
 // gas: rho, rho vz, rho vr, E, rho*tracer
 const double gm=5./3;vector<array<F,5>>Q(NZ*NR),Q0;
 for(int j=0;j<NR;j++)for(int i=0;i<NZ;i++){double Z=ZL+(i+.5)*D,R=(j+.5)*D,ra=hypot(Z-A.x0,R),rb=hypot(Z-B.x0,R),da=A.rhog(ra),db=B.rhog(rb),p=A.p(ra)+B.p(rb),d=da+db+1e-9;p=max(p,d*1e-1*1e-3);double vz=(da*A.v0+db*B.v0)/d;Q[id(i,j)]={(F)d,(F)(d*vz),0,(F)(p/(gm-1)+.5*d*vz*vz),(F)db};}
 const int cz=NZ/8,cr=NR/6;vector<F>gz(cz*cr),gr(cz*cr);
 auto grav=[&]{
 #pragma omp parallel for schedule(dynamic,20)
 for(int k=0;k<cz*cr;k++){F Z=ZL+((k%cz)+.5)*D*8,R=((k/cz)+.5)*D*6,a[3],s1=0,s2=0;for(int p=0;p<4;p++){F c=cos(p*M_PI/2+.4),s=sin(p*M_PI/2+.4);force(R*c,R*s,Z,a[0],a[1],a[2]);s1+=a[2]/4;s2+=(a[0]*c+a[1]*s)/4;}gz[k]=s1;gr[k]=s2;}};
 auto gi=[&](vector<F>&g,double i,double j){i=min(max((i+.5)/8-.5,0.),cz-1.001);j=min(max((j+.5)/6-.5,0.),cr-1.001);int a=i,b=j;double s=i-a,t=j-b;return (g[b*cz+a]*(1-s)+g[b*cz+a+1]*s)*(1-t)+(g[(b+1)*cz+a]*(1-s)+g[(b+1)*cz+a+1]*s)*t;};
 typedef array<F,5>S;auto prim=[&](const S&q){S p;p[0]=max(q[0],1e-10f);p[1]=q[1]/p[0];p[2]=q[2]/p[0];p[3]=max((F)(2./3)*(q[3]-.5f*p[0]*(p[1]*p[1]+p[2]*p[2])),p[0]*1e-5f);p[4]=q[4]/p[0];return p;};
 auto flux=[&](S l,S r,int d){S f;F cl=sqrtf(5.f/3*l[3]/l[0]),cr_=sqrtf(5.f/3*r[3]/r[0]);F sl=min(l[d]-cl,r[d]-cr_),sr=max(l[d]+cl,r[d]+cr_);
  auto UF=[&](S&p,S&U,S&f){F E=1.5f*p[3]+.5f*p[0]*(p[1]*p[1]+p[2]*p[2]);U={p[0],p[0]*p[1],p[0]*p[2],E,p[0]*p[4]};for(int k=0;k<5;k++)f[k]=U[k]*p[d];f[d]+=p[3];f[3]+=p[3]*p[d];};
  S Ul,Ur,fl,fr;UF(l,Ul,fl);UF(r,Ur,fr);if(sl>=0)return fl;if(sr<=0)return fr;
  F sm=(r[3]-l[3]+l[0]*l[d]*(sl-l[d])-r[0]*r[d]*(sr-r[d]))/(l[0]*(sl-l[d])-r[0]*(sr-r[d]));bool L=sm>=0;S&p=L?l:r,&U=L?Ul:Ur,&ff=L?fl:fr;F s=L?sl:sr;F k=p[0]*(s-p[d])/(s-sm);S Us={k,k*p[1],k*p[2],k*(U[3]/p[0]+(sm-p[d])*(sm+p[3]/(p[0]*(s-p[d])))),k*p[4]};Us[d]=k*sm;for(int q=0;q<5;q++)f[q]=ff[q]+s*(Us[q]-U[q]);return f;};
 auto lim=[](F a,F b){return a*b<=0?0.f:2*a*b/(a+b);};
 auto step=[&](double dt){static vector<S>P(NZ*NR),dQ(NZ*NR);
 #pragma omp parallel for
 for(int k=0;k<NZ*NR;k++){P[k]=prim(Q[k]);dQ[k]={0,0,0,0,0};}
 #pragma omp parallel for
 for(int j=0;j<NR;j++){vector<S>fz(NZ+1);for(int i=0;i<=NZ;i++){S l,r;auto at=[&](int a)->S&{return P[id(min(max(a,0),NZ-1),j)];};for(int k=0;k<5;k++){F a=at(i-2)[k],b=at(i-1)[k],c=at(i)[k],d=at(i+1)[k];l[k]=b+.5f*lim(b-a,c-b);r[k]=c-.5f*lim(c-b,d-c);}fz[i]=flux(l,r,1);}
  for(int i=0;i<NZ;i++)for(int k=0;k<5;k++)dQ[id(i,j)][k]-=(fz[i+1][k]-fz[i][k])/D;}
 #pragma omp parallel for
 for(int i=0;i<NZ;i++){vector<S>fr(NR+1);for(int j=0;j<=NR;j++){auto at=[&](int a){S s=P[id(i,a<0?-a-1:min(a,NR-1))];if(a<0)s[2]=-s[2];return s;};S A_=at(j-2),B_=at(j-1),C_=at(j),D_=at(j+1),l,r;for(int k=0;k<5;k++){l[k]=B_[k]+.5f*lim(B_[k]-A_[k],C_[k]-B_[k]);r[k]=C_[k]-.5f*lim(C_[k]-B_[k],D_[k]-C_[k]);}fr[j]=flux(l,r,2);}
  for(int j=0;j<NR;j++){F ri=j*D,ro=(j+1)*D,rc=(j+.5)*D;S&q=dQ[id(i,j)];for(int k=0;k<5;k++)q[k]-=(fr[j+1][k]*ro-fr[j][k]*ri)/(rc*D);S&p=P[id(i,j)];q[2]+=p[3]/rc;F a=gi(gz,i,j),b=gi(gr,i,j);q[1]+=p[0]*a;q[2]+=p[0]*b;q[3]+=p[0]*(p[1]*a+p[2]*b);}}
 #pragma omp parallel for
 for(int k=0;k<NZ*NR;k++)for(int q=0;q<5;q++)Q[k][q]+=dt*dQ[k][q];};
 FILE*fg=fopen("cache/cl_gas.f32","wb"),*fp=fopen("cache/cl_pos.f32","wb"),*fl=fopen("cache/cl_log.txt","w");
 double t=0;acc();grav();const double DT=5;int out=0;
 for(int s=0;s<=340;s++){
  if(s%5==0){vector<F>o(NZ*NR*3);for(int k=0;k<NZ*NR;k++){S p=prim(Q[k]);o[3*k]=p[0];o[3*k+1]=p[3]/p[0];o[3*k+2]=p[4];}fwrite(o.data(),4,o.size(),fg);
   vector<F>q(N*3);for(int i=0;i<N;i++){q[3*i]=x[i];q[3*i+1]=y[i];q[3*i+2]=z[i];}fwrite(q.data(),4,q.size(),fp);
   auto med=[&](int a,int b){vector<F>c;for(int i=a;i<b;i++)if(hypot(x[i],y[i])<250)c.push_back(z[i]);nth_element(c.begin(),c.begin()+c.size()/2,c.end());return c[c.size()/2];};
   fprintf(fl,"%d %.0f %.0f %.0f %.0f %.0f\n",s/5,t,med(0,na),med(na,na+nb),med(na+nb,na+nb+ga),med(na+nb+ga,N));fflush(fl);}
  for(int i=0;i<N;i++){u[i]+=ax[i]*DT/2;v[i]+=ay[i]*DT/2;w[i]+=az[i]*DT/2;x[i]+=u[i]*DT;y[i]+=v[i]*DT;z[i]+=w[i]*DT;}
  double left=DT;while(left>1e-6){double mx=0;
   #pragma omp parallel for reduction(max:mx)
   for(int k=0;k<NZ*NR;k++){S p=prim(Q[k]);mx=max(mx,(double)(max(fabsf(p[1]),fabsf(p[2]))+sqrtf(5.f/3*p[3]/p[0])));}
   double dt=min(left,.4*D/mx);Q0=Q;step(dt);step(dt);
   #pragma omp parallel for
   for(int k=0;k<NZ*NR;k++)for(int q=0;q<5;q++)Q[k][q]=.5f*(Q[k][q]+Q0[k][q]);
   left-=dt;}
  acc();for(int i=0;i<N;i++){u[i]+=ax[i]*DT/2;v[i]+=ay[i]*DT/2;w[i]+=az[i]*DT/2;}grav();t+=DT;}
}
