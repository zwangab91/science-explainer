// 1) md: 2-D Lennard-Jones liquid between rough walls, starts drifting, energy conserved. 2) pack: jammed 3-D packing for the film picture
#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdlib>
#include <cstring>
#include <algorithm>
using namespace std;double U(){return rand()/(double)RAND_MAX;}double G(){return sqrt(-2*log(U()+1e-12))*cos(6.283185*U());}
int main(int c,char**v){srand(3);
 if(!strcmp(v[1],"md")){double L=64,H=30,rc=2.5;vector<double>x,y,vx,vy,fx,fy;int nw=0;
  // walls: bumpy rows of fixed atoms
  for(int s=0;s<2;s++)for(int r=0;r<3;r++)for(int i=0;i<64;i++){double b=1.5*pow(max(0.,sin(i*6.283185/16+ (s?2.:0.))),2.);double yy=-.6-r*.95+b;x.push_back(i+.5*(r&1));y.push_back(s?H-yy:yy);nw++;}
  for(int tries=0,n=0;n<1480&&tries<4000000;tries++){double a=U()*L,b=.2+U()*(H-.4);bool ok=true;double dm=n<900?.93:.86;for(size_t j=0;j<x.size()&&ok;j++){double dx=a-x[j];dx-=L*round(dx/L);double dy=b-y[j];if(dx*dx+dy*dy<dm*dm)ok=false;}if(ok){x.push_back(a);y.push_back(b);n++;}}
  int N=x.size();fprintf(stderr,"N %d mobile %d\n",N,N-nw);vx.assign(N,0);vy=vx;fx=vx;fy=vx;double pe;
  auto force=[&](){fill(fx.begin(),fx.end(),0);fill(fy.begin(),fy.end(),0);pe=0;int cx=25,cy=14;double y0=-4,hy=(H+8)/cy;vector<vector<int>>C(cx*cy);auto ci=[&](int i){int a=(int)floor(x[i]/L*cx)%cx;if(a<0)a+=cx;int b=min(cy-1,max(0,(int)((y[i]-y0)/hy)));return b*cx+a;};for(int i=0;i<N;i++)C[ci(i)].push_back(i);
   double sc=4*(pow(rc,-12)-pow(rc,-6));for(int b=0;b<cy;b++)for(int a=0;a<cx;a++)for(int db=0;db<2;db++)for(int da=-1;da<2;da++){if(db==0&&da<0)continue;int e=b+db;if(e>=cy)continue;int q=(a+da+cx)%cx;auto&A=C[b*cx+a];auto&B=C[e*cx+q];bool same=&A==&B;for(size_t i=0;i<A.size();i++)for(size_t j=same?i+1:0;j<B.size();j++){int m=A[i],n=B[j];if(m<nw&&n<nw)continue;double dx=x[m]-x[n];dx-=L*round(dx/L);double dy=y[m]-y[n],r2=dx*dx+dy*dy;if(r2>rc*rc)continue;double i2=1/max(r2,.55),i6=i2*i2*i2,f=48*i2*i6*(i6-.5);pe+=4*i6*(i6-1)-sc;fx[m]+=f*dx;fy[m]+=f*dy;fx[n]-=f*dx;fy[n]-=f*dy;}}};
  force();double dt=.004,T=.75;for(int s=0;s<9000;s++){for(int i=nw;i<N;i++){vx[i]+=.5*dt*fx[i];vy[i]+=.5*dt*fy[i];x[i]+=dt*vx[i];y[i]+=dt*vy[i];}force();for(int i=nw;i<N;i++){vx[i]+=.5*dt*fx[i];vy[i]+=.5*dt*fy[i];}if(s%50==0){for(int i=nw;i<N;i++){vx[i]=G()*sqrt(T);vy[i]=G()*sqrt(T);}}}
  double V0=2.6;for(int i=nw;i<N;i++)vx[i]+=V0;FILE*f=fopen("cache/md.bin","wb");int M=N-nw,F=360,h[4]={N,nw,F,0};fwrite(h,4,4,f);
  int per=atoi(v[2]);for(int k=0;k<F;k++){vector<float>o;double mx=0,ke=0;for(int i=0;i<N;i++){o.push_back(x[i]);o.push_back(y[i]);o.push_back(vx[i]);o.push_back(vy[i]);mx+=vx[i];ke+=.5*(vx[i]*vx[i]+vy[i]*vy[i]);}fwrite(o.data(),4,o.size(),f);mx/=M;if(k%30==0)fprintf(stderr,"%d drift %.3f heat %.3f total %.3f\n",k,mx,ke/M-.5*mx*mx,(ke+pe)/M);
   for(int s=0;s<per;s++){for(int i=nw;i<N;i++){vx[i]+=.5*dt*fx[i];vy[i]+=.5*dt*fy[i];x[i]+=dt*vx[i];y[i]+=dt*vy[i];}force();for(int i=nw;i<N;i++){vx[i]+=.5*dt*fx[i];vy[i]+=.5*dt*fy[i];}}}
  fclose(f);
 }else{ // pack: units nm, helium diameter-ish .36 ; box X(thickness)=30, Y=30 periodic, Z=5
  double LX=30,LY=30,LZ=4.6,d=.375;double rho=21.8; /* He II atoms per nm^3 = 145/6.646e-27*1e-27 */int N=rho*LX*LY*LZ;vector<float>x(N),y(N),z(N);for(int i=0;i<N;i++){x[i]=U()*LX;y[i]=U()*LY;z[i]=U()*LZ;}fprintf(stderr,"pack %d\n",N);int nx=LX/d,ny=LY/d,nz=LZ/d;
  for(int it=0;it<90;it++){vector<int>hd(nx*ny*nz,-1),nxt(N);auto id=[&](int a,int b,int q){return (min(max(a,0),nx-1)*ny+(b+ny)%ny)*nz+min(max(q,0),nz-1);};for(int i=0;i<N;i++){int k=id(x[i]/LX*nx,y[i]/LY*ny,z[i]/LZ*nz);nxt[i]=hd[k];hd[k]=i;}
   vector<float>ax(N,0),ay(N,0),az(N,0);double ov=0;for(int i=0;i<N;i++){int a=x[i]/LX*nx,b=y[i]/LY*ny,q=z[i]/LZ*nz;for(int p=-1;p<2;p++)for(int r=-1;r<2;r++)for(int s=-1;s<2;s++){if(a+p<0||a+p>=nx||q+s<0||q+s>=nz)continue;for(int j=hd[id(a+p,b+r,q+s)];j>=0;j=nxt[j]){if(j==i)continue;float dx=x[i]-x[j],dy=y[i]-y[j],dz=z[i]-z[j];dy-=LY*roundf(dy/LY);float r2=dx*dx+dy*dy+dz*dz;if(r2<d*d&&r2>1e-9){float l=sqrtf(r2),k=.45f*(d-l)/l*.5f*1.2f;ax[i]+=dx*k;ay[i]+=dy*k;az[i]+=dz*k;ov+=d-l;}}}}
   for(int i=0;i<N;i++){x[i]=min(max(x[i]+ax[i],0.f),(float)LX);y[i]=fmod(y[i]+ay[i]+LY,LY);z[i]=min(max(z[i]+az[i],0.f),(float)LZ);}if(it%30==29)fprintf(stderr,"%d %.4f\n",it,ov/N);}
  FILE*f=fopen("cache/pack.bin","wb");fwrite(&N,4,1,f);fwrite(x.data(),4,N,f);fwrite(y.data(),4,N,f);fwrite(z.data(),4,N,f);fclose(f);}
}
