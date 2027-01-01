// Pure SU(3) gauge theory (gluons, no quarks) on a 4-D grid: Wilson action, pseudo-heatbath + over-relaxation,
// then the gradient flow, then energy density and topological charge density at every grid point.
#include <complex>
#include <cstdio>
#include <cmath>
#include <vector>
#include <random>
#include <omp.h>
using namespace std; typedef complex<double> C; 
struct M{C a[3][3];};
static inline C mc(C x,C y){return C(x.real()*y.real()-x.imag()*y.imag(),x.real()*y.imag()+x.imag()*y.real());}
static inline M mul(const M&x,const M&y){M r;for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.a[i][j]=mc(x.a[i][0],y.a[0][j])+mc(x.a[i][1],y.a[1][j])+mc(x.a[i][2],y.a[2][j]);return r;}
static inline M dg(const M&x){M r;for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.a[i][j]=conj(x.a[j][i]);return r;}
static inline M add(const M&x,const M&y,double s=1){M r;for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.a[i][j]=x.a[i][j]+s*y.a[i][j];return r;}
static M one(){M r;for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.a[i][j]=i==j;return r;} static M zero(){M r;for(auto&v:r.a)for(auto&w:v)w=0;return r;}
static double retr(const M&x){return real(x.a[0][0]+x.a[1][1]+x.a[2][2]);}
int L=24,T=24;int V;vector<M>U;vector<int>nb;
#define UU(x,m) U[4*(x)+(m)]
#define UP(x,m) nb[8*(x)+(m)]
#define DN(x,m) nb[8*(x)+4+(m)]
int id(int x,int y,int z,int t){return x+L*(y+L*(z+L*t));}
M staple(int x,int m){M s=zero();for(int n=0;n<4;n++)if(n!=m){ // sum so that action = Re tr U*staple
  s=add(s,mul(mul(UU(UP(x,m),n),dg(UU(UP(x,n),m))),dg(UU(x,n))));int d=DN(x,n);s=add(s,mul(mul(dg(UU(UP(d,m),n)),dg(UU(d,m))),UU(d,n)));}return s;}
void unit(M&u){for(int i=0;i<2;i++){for(int k=0;k<i;k++){C p=0;for(int j=0;j<3;j++)p+=conj(u.a[k][j])*u.a[i][j];for(int j=0;j<3;j++)u.a[i][j]-=p*u.a[k][j];}double n=0;for(int j=0;j<3;j++)n+=norm(u.a[i][j]);n=1/sqrt(n);for(int j=0;j<3;j++)u.a[i][j]*=n;}
 u.a[2][0]=conj(u.a[0][1]*u.a[1][2]-u.a[0][2]*u.a[1][1]);u.a[2][1]=conj(u.a[0][2]*u.a[1][0]-u.a[0][0]*u.a[1][2]);u.a[2][2]=conj(u.a[0][0]*u.a[1][1]-u.a[0][1]*u.a[1][0]);}
void su2(M&u,const M&st,double beta,mt19937_64&g,bool over){static const int P[3][2]={{0,1},{0,2},{1,2}};uniform_real_distribution<double>R(1e-300,1);
 for(auto&p:P){int i=p[0],j=p[1];M w=mul(u,st);double a0=real(w.a[i][i]+w.a[j][j]),a3=imag(w.a[i][i]-w.a[j][j]),a1=imag(w.a[i][j]+w.a[j][i]),a2=real(w.a[i][j]-w.a[j][i]);double k=sqrt(a0*a0+a1*a1+a2*a2+a3*a3)/2;double n=1/(2*k);a0*=n;a1*=n;a2*=n;a3*=n;double x0,x1,x2,x3;
  if(over){x0=a0*a0-a1*a1-a2*a2-a3*a3;x1=-2*a0*a1;x2=-2*a0*a2;x3=-2*a0*a3;}
  else{double al=2*beta/3*k;double d;do{double r1=-log(R(g))/al,r2=-log(R(g))/al,c=cos(2*M_PI*R(g));d=r2+r1*c*c;double q=R(g);if(q*q<=1-d/2)break;}while(1);double b0=1-d,s=sqrt(max(0.,1-b0*b0)),c=2*R(g)-1,f=2*M_PI*R(g),q=sqrt(1-c*c);double b1=s*q*cos(f),b2=s*q*sin(f),b3=s*c;
   // new = b * a^dagger
   x0=b0*a0+b1*a1+b2*a2+b3*a3;x1=-b0*a1+b1*a0+b2*a3-b3*a2;x2=-b0*a2+b2*a0+b3*a1-b1*a3;x3=-b0*a3+b3*a0+b1*a2-b2*a1;
   }
  C e00(x0,x3),e01(x2,x1),e10(-x2,x1),e11(x0,-x3);for(int c=0;c<3;c++){C t=e00*u.a[i][c]+e01*u.a[j][c],v=e10*u.a[i][c]+e11*u.a[j][c];u.a[i][c]=t;u.a[j][c]=v;}}}
double plaq(){double s=0;
#pragma omp parallel for reduction(+:s)
 for(int x=0;x<V;x++)for(int m=0;m<4;m++)for(int n=0;n<m;n++)s+=retr(mul(mul(UU(x,m),UU(UP(x,m),n)),dg(mul(UU(x,n),UU(UP(x,n),m)))))/3;return s/V/6;}
M ta(const M&w){M r;for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.a[i][j]=.5*(w.a[i][j]-conj(w.a[j][i]));C t=(r.a[0][0]+r.a[1][1]+r.a[2][2])/3.;for(int i=0;i<3;i++)r.a[i][i]-=t;return r;}
M ex(const M&z){M r=one(),p=one();for(int k=1;k<12;k++){p=mul(p,z);for(auto&v:p.a)for(auto&w:v)w/=k;r=add(r,p);}return r;}
void flow(double e){static vector<M>Z;Z.assign(4*V,zero());double A[3]={0,-17./36,-1},B[3]={.25,8./9,.75};vector<M>K(4*V);
 // W1=exp(1/4 Z0)W0; W2=exp(8/9 Z1-17/36 Z0)W1; V=exp(3/4 Z2-8/9 Z1+17/36 Z0)W2
 for(int s=0;s<3;s++){
#pragma omp parallel for
  for(int x=0;x<V;x++)for(int m=0;m<4;m++){M w=ta(mul(UU(x,m),staple(x,m)));K[4*x+m]=add(zero(),w,-e);}
#pragma omp parallel for
  for(int q=0;q<4*V;q++){Z[q]=add(add(zero(),K[q],B[s]),Z[q],s==0?0:-1.);}
#pragma omp parallel for
  for(int q=0;q<4*V;q++){U[q]=mul(ex(Z[q]),U[q]);unit(U[q]);}}}
M clov(int x,int m,int n){int a=UP(x,m),b=UP(x,n),c=DN(x,m),d=DN(x,n);M s=mul(mul(UU(x,m),UU(a,n)),dg(mul(UU(x,n),UU(b,m))));
 int cb=UP(c,n);s=add(s,mul(mul(UU(x,n),dg(UU(cb,m))),mul(dg(UU(c,n)),UU(c,m))));int cd=DN(c,n);s=add(s,mul(mul(dg(UU(c,m)),dg(UU(cd,n))),mul(UU(cd,m),UU(d,n))));int da=UP(d,m);s=add(s,mul(mul(dg(UU(d,n)),UU(d,m)),mul(UU(da,n),dg(UU(x,m)))));
 M r=ta(s);for(auto&v:r.a)for(auto&w:v)w*=.25;return r;}
int main(int c,char**v){double beta=atof(v[1]);L=atoi(v[2]);T=atoi(v[3]);int ns=atoi(v[4]);double tf=atof(v[5]);V=L*L*L*T;U.assign(4*V,one());nb.resize(8*V);
 for(int t=0;t<T;t++)for(int z=0;z<L;z++)for(int y=0;y<L;y++)for(int x=0;x<L;x++){int i=id(x,y,z,t);UP(i,0)=id((x+1)%L,y,z,t);UP(i,1)=id(x,(y+1)%L,z,t);UP(i,2)=id(x,y,(z+1)%L,t);UP(i,3)=id(x,y,z,(t+1)%T);DN(i,0)=id((x+L-1)%L,y,z,t);DN(i,1)=id(x,(y+L-1)%L,z,t);DN(i,2)=id(x,y,(z+L-1)%L,t);DN(i,3)=id(x,y,z,(t+T-1)%T);}
 vector<mt19937_64>G;for(int t=0;t<T;t++)G.emplace_back(2370+t);double pa=0;int np=0; // one random stream per time slice, so the result does not depend on the number of threads
 for(int s=0;s<ns;s++){for(int k=0;k<4;k++)for(int m=0;m<4;m++)for(int par=0;par<2;par++){
#pragma omp parallel for schedule(static)
   for(int t=0;t<T;t++)for(int i=t*L*L*L;i<(t+1)*L*L*L;i++){int q=i%(L*L*L);if((q%L+q/L%L+q/L/L+t)%2!=par)continue;M st=staple(i,m);su2(UU(i,m),st,beta,G[t],k>0);unit(UU(i,m));}}
  double p=plaq();if(s>=ns/2){pa+=p;np++;}if(s%20==0){printf("%d %.5f\n",s,p);fflush(stdout);}}
 printf("mean plaquette %.5f\n",pa/np);
 double e=.02;auto en=[&](double t){double E=0;
#pragma omp parallel for reduction(+:E)
  for(int x=0;x<V;x++)for(int m=0;m<4;m++)for(int n=0;n<m;n++){M f=clov(x,m,n);E-=retr(mul(f,f));}printf("flow t %.2f  t2E %.4f\n",t,t*t*E/V);fflush(stdout);};
 int nf=(int)round(tf/e);for(int i=1;i<=nf;i++){flow(e);if(i%25==0)en(i*e);}
 vector<float>O(2*V);double E=0,Q=0;
#pragma omp parallel for reduction(+:E,Q)
 for(int x=0;x<V;x++){M F[6];int k=0;static const int P[6][2]={{0,1},{0,2},{0,3},{2,3},{3,1},{1,2}};for(;k<6;k++)F[k]=clov(x,P[k][0],P[k][1]);double s=0;for(auto&f:F)s-=retr(mul(f,f));double q=0;for(k=0;k<3;k++)q-=retr(mul(F[k],F[5-k==5?3:5-k==4?4:5]));q/=4*M_PI*M_PI;O[2*x]=s;O[2*x+1]=q;E+=s;Q+=q;}
 printf("t2E %.4f  Q %.3f\n",tf*tf*E/V,Q);FILE*f=fopen(v[6],"wb");fwrite(O.data(),4,2*V,f);fclose(f);
 if(c>7)for(int i=nf+1;i*e<atof(v[7])+1e-9;i++){flow(e);if(i%25==0||i*e>2.7)en(i*e);}}
