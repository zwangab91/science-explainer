#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef float f;
static f*A(int n){return aligned_alloc(64,((size_t)n*4+63)/64*64);}
static void down(const f*a,int w,int h,f*o){int W=w/2,H=h/2;for(int y=0;y<H;y++){const f*p=a+2*y*w,*q=p+w;for(int x=0;x<W;x++)o[y*W+x]=.25f*(p[2*x]+p[2*x+1]+q[2*x]+q[2*x+1]);}}
static void blur(f*a,int w,int h){f*t=A(w*h);for(int y=0;y<h;y++){f*p=a+y*w,*o=t+y*w;for(int x=0;x<w;x++){int m=x<2?0:x-2,l=x<1?0:x-1,r=x+1>=w?w-1:x+1,s=x+2>=w?w-1:x+2;o[x]=(p[m]+p[s]+4*(p[l]+p[r])+6*p[x])*.0625f;}}
 for(int y=0;y<h;y++){f*m=t+(y<2?0:y-2)*w,*l=t+(y<1?0:y-1)*w,*c=t+y*w,*r=t+(y+1>=h?h-1:y+1)*w,*s=t+(y+2>=h?h-1:y+2)*w,*o=a+y*w;for(int x=0;x<w;x++)o[x]=(m[x]+s[x]+4*(l[x]+r[x])+6*c[x])*.0625f;}free(t);}
static void upadd(const f*a,int w,int h,f*o,int W,int H,f k,f ko){for(int y=0;y<H;y++){f v=(y+.5f)*h/H-.5f;if(v<0)v=0;if(v>h-1)v=h-1;int i=v;if(i>h-2)i=h-2;f t=v-i;const f*p=a+i*w,*q=p+w;for(int x=0;x<W;x++){f u=(x+.5f)*w/W-.5f;if(u<0)u=0;if(u>w-1)u=w-1;int j=u;if(j>w-2)j=w-2;f s=u-j;o[y*W+x]=o[y*W+x]*ko+k*((p[j]*(1-s)+p[j+1]*s)*(1-t)+(q[j]*(1-s)+q[j+1]*s)*t);}}}
static uint8_t LUT[4097];static int L0=0;
void post(const f*in,int W,int H,f expo,f amt,f fade,unsigned seed,uint8_t*out){
  if(!L0){for(int i=0;i<=4096;i++){double y=i/4096.;LUT[i]=0;}L0=1;}
  f*C[3];size_t N=(size_t)W*H;
  for(int c=0;c<3;c++){f*b=A(N);for(size_t i=0;i<N;i++){f v=in[4*i+c]*expo;b[i]=v>40?40:v;}
    f*L[8];int w[8],h[8];int n=W>1300?7:6;f*s=b;int sw=W,sh=H;for(int l=0;l<n;l++){w[l]=sw/2;h[l]=sh/2;L[l]=A(w[l]*h[l]);down(s,sw,sh,L[l]);blur(L[l],w[l],h[l]);s=L[l];sw=w[l];sh=h[l];}
    for(int l=n-2;l>=0;l--)upadd(L[l+1],w[l+1],h[l+1],L[l],w[l],h[l],.72f,1.f);
    for(size_t i=0;i<N;i++)b[i]=in[4*i+c]*expo*(1-amt);upadd(L[0],w[0],h[0],b,W,H,amt/3.0f,1.f);for(int l=0;l<n;l++)free(L[l]);C[c]=b;}
  unsigned r=seed*2654435761u+12345;
  for(size_t i=0;i<N;i++){f x[3]={C[0][i],C[1][i],C[2][i]};f m=x[0]>x[1]?x[0]:x[1];if(x[2]>m)m=x[2];if(m<0)m=0;
    f t=m*(1+m/36)/(1+m);if(t>1)t=1;f k=(m-1.6f)/26;k=k<0?0:k>1?1:k;k=sqrtf(k)*.8f;f g=t/(m+1e-6f);
    r=r*1664525u+1013904223u;unsigned r2=r>>9;f n=((int)(r2&1023)+(int)((r2>>10)&1023)-1023)*(1.f/1023)*2.2f;
    for(int c=0;c<3;c++){f y=x[c]*g;y+=(t-y)*k;y*=fade;y=y<0?0:y>1?1:y;{f z=y<.0031308f?12.92f*y:1.055f*powf(y,1/2.4f)-.055f;z=z*(1-.55f)+.55f*z*z*(3-2*z);z=z*(1-.10f*(1-z)*(1-z));y=z;}f v=y*255+n*(.35f+.65f*sqrtf(y+.02f))*fade+.5f;out[3*i+c]=v<0?0:v>255?255:v;}}
  for(int c=0;c<3;c++)free(C[c]);}
