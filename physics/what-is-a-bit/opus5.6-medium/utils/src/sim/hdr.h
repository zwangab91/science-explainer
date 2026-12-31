// shared: float picture, soft glow, film-like tone curve, raw RGB output
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <cstring>
#include <cstdint>
#include <string>
#include <algorithm>
#include <omp.h>
typedef std::vector<float> VF;
struct V3{double x,y,z;};inline V3 operator+(V3 a,V3 b){return{a.x+b.x,a.y+b.y,a.z+b.z};}inline V3 operator-(V3 a,V3 b){return{a.x-b.x,a.y-b.y,a.z-b.z};}inline V3 operator*(V3 a,double k){return{a.x*k,a.y*k,a.z*k};}
inline double dot(V3 a,V3 b){return a.x*b.x+a.y*b.y+a.z*b.z;}inline V3 cross(V3 a,V3 b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}inline V3 norm(V3 a){return a*(1/sqrt(dot(a,a)));}
inline double sst(double a,double b,double x){x=std::min(1.,std::max(0.,(x-a)/(b-a)));return x*x*(3-2*x);}
inline uint32_t hsh(uint32_t x){x^=x>>16;x*=0x7feb352d;x^=x>>15;x*=0x846ca68b;x^=x>>16;return x;}inline float rnd(uint32_t x){return hsh(x)/4294967296.f;}
static void blur1(VF&a,int w,int h,int r){VF b(w*h*3);
 for(int p=0;p<3;p++){
#pragma omp parallel for
  for(int y=0;y<h;y++)for(int c=0;c<3;c++){double s=0;for(int x=-r;x<=r;x++)s+=a[(y*w+std::clamp(x,0,w-1))*3+c];for(int x=0;x<w;x++){b[(y*w+x)*3+c]=s/(2*r+1);s+=a[(y*w+std::min(w-1,x+r+1))*3+c]-a[(y*w+std::max(0,x-r))*3+c];}}
#pragma omp parallel for
  for(int x=0;x<w;x++)for(int c=0;c<3;c++){double s=0;for(int y=-r;y<=r;y++)s+=b[(std::clamp(y,0,h-1)*w+x)*3+c];for(int y=0;y<h;y++){a[(y*w+x)*3+c]=s/(2*r+1);s+=b[(std::min(h-1,y+r+1)*w+x)*3+c]-b[(std::max(0,y-r)*w+x)*3+c];}}}}
static void glow(VF&I,int W,int H,float k1,float k2){int w=W/4,h=H/4;VF a(w*h*3);
#pragma omp parallel for
 for(int y=0;y<h;y++)for(int x=0;x<w;x++)for(int c=0;c<3;c++){float s=0;for(int j=0;j<4;j++)for(int i=0;i<4;i++)s+=std::min(8.f,I[((y*4+j)*W+x*4+i)*3+c]);a[(y*w+x)*3+c]=s/16;}
 VF b=a;blur1(a,w,h,std::max(1,W/960));blur1(b,w,h,std::max(2,W/110));
#pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float u=std::clamp((x+.5f)/4-.5f,0.f,w-1.001f),v=std::clamp((y+.5f)/4-.5f,0.f,h-1.001f);int i=u,j=v;u-=i;v-=j;for(int c=0;c<3;c++){auto f=[&](VF&q){return (q[(j*w+i)*3+c]*(1-u)+q[(j*w+i+1)*3+c]*u)*(1-v)+(q[((j+1)*w+i)*3+c]*(1-u)+q[((j+1)*w+i+1)*3+c]*u)*v;};I[(y*W+x)*3+c]+=k1*f(a)+k2*f(b);}}}
static void put(VF&I,int W,int H,float ex,uint32_t seed,float vg=.75f){std::vector<uint8_t>o(W*H*3);
#pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float p=(x+.5f)/W-.5f,q=(y+.5f)/H-.5f,v=(1-vg*(p*p+q*q))*ex;float g=(rnd(seed*7919u+y*W+x)-.5f)*2.4f;float c[3];float m=0;for(int k=0;k<3;k++){c[k]=I[(y*W+x)*3+k]*v;m=std::max(m,c[k]);}
  for(int k=0;k<3;k++){float t=c[k]+std::max(m-1.2f,0.f)*.06f;t=std::clamp((t*(2.51f*t+.03f))/(t*(2.43f*t+.59f)+.14f),0.f,1.f);o[(y*W+x)*3+k]=std::clamp(powf(t,1/2.2f)*255+g+.5f,0.f,255.f);}}
 fwrite(o.data(),1,o.size(),stdout);fflush(stdout);}
