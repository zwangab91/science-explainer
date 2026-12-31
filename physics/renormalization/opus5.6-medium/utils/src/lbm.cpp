// D2Q9 two-relaxation-time Navier-Stokes solver, half-way bounce back. lbm out D U Re periods(t*U/D) framesPerUnit
#include <bits/stdc++.h>
using namespace std;int main(int c,char**v){int D=atoi(v[2]);double U=atof(v[3]),Re=atof(v[4]),T=atof(v[5]),fp=atof(v[6]);int W=14*D,H=7*D;double nu=U*D/Re,tp=3*nu+.5,tm=.5+ .25/(tp-.5);if(tm>8)tm=8;double wp=1/tp,wm=1/tm;
 int ex[9]={0,1,0,-1,0,1,-1,-1,1},ey[9]={0,0,1,0,-1,1,1,-1,-1},op[9]={0,3,4,1,2,7,8,5,6};double w[9]={4/9.,1/9.,1/9.,1/9.,1/9.,1/36.,1/36.,1/36.,1/36.};
 size_t N=W*H;vector<float>f(9*N),g(9*N);vector<char>S(N,0);double X0=3.5*D,Y0=H/2.;for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(hypot(x-X0,y-Y0)<D/2.)S[y*W+x]=1;
 auto fe=[&](int k,double r,double u,double q){double a=3*(ex[k]*u+ey[k]*q);return w[k]*r*(1+a+a*a/2-1.5*(u*u+q*q));};
 mt19937 R(1);for(int y=0;y<H;y++)for(int x=0;x<W;x++)for(int k=0;k<9;k++)f[(y*W+x)*9+k]=fe(k,1,U,U*.02*sin(6.28*y/H)*exp(-pow((x-X0-D)/D,2)));
 int ev=max(1,int(D/U/fp+.5));int n=T*D/U;FILE*o=fopen(v[1],"wb");int b=max(1,D/24);int nx=W/b,ny=H/b;int hd[4]={nx,ny,D,ev};fwrite(hd,4,4,o);vector<float>q(nx*ny*3);
 for(int t=1;t<=n;t++){
#pragma omp parallel for
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){size_t i=y*W+x;float*F=&f[i*9];if(S[i])continue;double h[9],r=0,a=0,b_=0;for(int k=0;k<9;k++){int X=(x-ex[k]+W)%W,Y=(y-ey[k]+H)%H;size_t j=Y*W+X;h[k]=S[j]?f[i*9+op[k]]:f[j*9+k];}
   if(x<4){r=1;a=U;b_=0;for(int k=0;k<9;k++)h[k]=fe(k,1,U,0);}else{for(int k=0;k<9;k++){r+=h[k];a+=h[k]*ex[k];b_+=h[k]*ey[k];}a/=r;b_/=r;}
   double e[9];for(int k=0;k<9;k++)e[k]=fe(k,r,a,b_);if(Re>300){double xx=0,xy=0,yy=0;for(int k=0;k<9;k++){double q=h[k]-e[k];xx+=q*ex[k]*ex[k];xy+=q*ex[k]*ey[k];yy+=q*ey[k]*ey[k];}for(int k=0;k<9;k++)g[i*9+k]=e[k]+(1-wp)*4.5*w[k]*((ex[k]*ex[k]-1/3.)*xx+(ey[k]*ey[k]-1/3.)*yy+2*ex[k]*ey[k]*xy);continue;}for(int k=0;k<9;k++){double fp_=.5*(h[k]+h[op[k]]),fm=.5*(h[k]-h[op[k]]),ep=.5*(e[k]+e[op[k]]),em=.5*(e[k]-e[op[k]]);g[i*9+k]=h[k]-wp*(fp_-ep)-wm*(fm-em);}}
  swap(f,g);
  if(t%ev==0){fill(q.begin(),q.end(),0);for(int y=0;y<ny*b;y++)for(int x=0;x<nx*b;x++){size_t i=y*W+x;double r=0,a=0,d=0;if(S[i]){r=1;}else for(int k=0;k<9;k++){r+=f[i*9+k];a+=f[i*9+k]*ex[k];d+=f[i*9+k]*ey[k];}float*z=&q[(y/b*nx+x/b)*3];z[0]+=r/b/b;z[1]+=a/r/b/b;z[2]+=d/r/b/b;}fwrite(q.data(),4,q.size(),o);}}
}
