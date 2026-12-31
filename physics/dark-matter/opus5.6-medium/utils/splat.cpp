// depth-sorted particle painter. in: float32 (n,8): sx,sy,depth,r_px,R,G,B,ext  -> adds into rgb float image (h,w,3) back to front
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdint>
using namespace std;
extern "C" void splat(const float*p,int n,float*img,int W,int H,int sorted){
 vector<int>o(n);for(int i=0;i<n;i++)o[i]=i;if(sorted)sort(o.begin(),o.end(),[&](int a,int b){return p[a*8+2]>p[b*8+2];});
 static float K[1025];static bool init=false;if(!init){for(int i=0;i<=1024;i++){float q=i/1024.f;K[i]=(exp(-4.5f*q)-exp(-4.5f))/(1-exp(-4.5f));}init=true;}
 for(int a:o){const float*q=p+a*8;float x=q[0],y=q[1],r=q[3],e=q[7];if(!(x>-r&&x<W+r&&y>-r&&y<H+r)||q[2]<=0)continue;
  if(r<1.6f&&e==0){ // point: bilinear, energy = colour
   float fx=x-.5f,fy=y-.5f;int i=floorf(fx),j=floorf(fy);float s=fx-i,t=fy-j;for(int v=0;v<2;v++)for(int u=0;u<2;u++){int I=i+u,J=j+v;if(I<0||J<0||I>=W||J>=H)continue;float w=(u?s:1-s)*(v?t:1-t);float*c=img+(J*W+I)*3;c[0]+=w*q[4];c[1]+=w*q[5];c[2]+=w*q[6];}continue;}
  int x0=max(0,(int)floorf(x-r)),x1=min(W-1,(int)ceilf(x+r)),y0=max(0,(int)floorf(y-r)),y1=min(H-1,(int)ceilf(y+r));float ir=1024/(r*r);
  for(int j=y0;j<=y1;j++){float dy=j+.5f-y,dy2=dy*dy;float*c=img+(j*W+x0)*3;for(int i=x0;i<=x1;i++,c+=3){float dx=i+.5f-x,d=(dx*dx+dy2)*ir;if(d>=1024)continue;float w=K[(int)d];
   if(e>0){float k=1-w*e;c[0]*=1-w*e*.62f;c[1]*=1-w*e*.82f;c[2]*=k;}c[0]+=w*q[4];c[1]+=w*q[5];c[2]+=w*q[6];}}
 }}
