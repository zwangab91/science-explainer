// FHP-III lattice gas (7 bits/site, all mass+momentum conserving swaps). modes: run | visc | zoom
#include <bits/stdc++.h>
#include <omp.h>
#include <immintrin.h>
using namespace std; typedef uint8_t u8; typedef uint64_t u64;
int W,H; vector<u8> A,B,S; u8 T[4][128];__m512i TT[4][8]; 
static const double cx[7]={1,.5,-.5,-1,-.5,.5,0}, cy[7]={0,.8660254037844386,.8660254037844386,0,-.8660254037844386,-.8660254037844386,0};
struct R{u64 s;u64 n(){s^=s<<13;s^=s>>7;s^=s<<17;return s*0x2545F4914F6CDD1DULL;}double d(){return (n()>>11)*(1./9007199254740992.);}};
R rg[64];
int build(){ // classes in integer coords
  int px[7]={2,1,-1,-2,-1,1,0},py[7]={0,1,1,0,-1,-1,0};map<array<int,3>,vector<int>>C;int nc=0;
  for(int s=0;s<128;s++){int m=0,x=0,y=0;for(int i=0;i<7;i++)if(s>>i&1){m++;x+=px[i];y+=py[i];}C[{m,x,y}].push_back(s);}
  for(auto&k:C){auto&v=k.second;if(v.size()>1)nc+=v.size();for(size_t a=0;a<v.size();a++)for(int r=0;r<4;r++)T[r][v[a]]=v.size()==1?v[a]:v[(a+1+r%(v.size()-1))%v.size()];}
  for(int r=0;r<4;r++)for(int h=0;h<8;h++)TT[r][h]=_mm512_broadcast_i32x4(_mm_loadu_si128((__m128i*)&T[r][h*16]));return nc;}
inline __m512i lut(const __m512i*t,__m512i v,const __mmask64*mk){__m512i o=_mm512_shuffle_epi8(t[0],v);for(int h=1;h<8;h++)o=_mm512_mask_shuffle_epi8(o,mk[h],t[h],v);return o;}
void feq(double d,double ux,double uy,double*N){double h=log((1-d)/d),q[2]={0,0};
  for(int it=0;it<400;it++){double r=0,x=0,y=0;for(int i=0;i<7;i++){N[i]=1/(1+exp(h+q[0]*cx[i]+q[1]*cy[i]));r+=N[i];x+=N[i]*cx[i];y+=N[i]*cy[i];}
    h+=.5*(r-7*d);q[0]+=.5*(x-7*d*ux);q[1]+=.5*(y-7*d*uy);}}
u8 draw(double*N,R&r){u8 s=0;for(int i=0;i<7;i++)if(r.d()<N[i])s|=1<<i;return s;}
double Nin[7];int ZR=8;
// A holds post-collision states. step: stream A->B, then collide
void step(){
#pragma omp parallel
 {R&r=rg[omp_get_thread_num()];
#pragma omp for schedule(static)
 for(int y=0;y<H;y++){int o=y&1;const u8*c=&A[(size_t)y*W],*u=&A[(size_t)((y+1)%H)*W],*d=&A[(size_t)((y+H-1)%H)*W];u8*b=&B[(size_t)y*W];const u8*s=&S[(size_t)y*W];
  // odd rows shifted +1/2. from below (dirs1,2): row y-1
  auto at=[&](int x){int l=x?x-1:W-1,q=x<W-1?x+1:0;int L=o?x:l,Q=o?q:x; // neighbours at x-1/2 , x+1/2 in adjacent rows
   return (u8)((c[l]&1)|(d[L]&2)|(d[Q]&4)|(c[q]&8)|(u[Q]&16)|(u[L]&32)|(c[x]&64));};
  b[0]=at(0);b[W-1]=at(W-1);
  {const u8*dL=d+(o?0:-1),*dQ=d+(o?1:0),*uL=u+(o?0:-1),*uQ=u+(o?1:0);
  #pragma omp simd
  for(int x=1;x<W-1;x++)b[x]=(c[x-1]&1)|(dL[x]&2)|(dQ[x]&4)|(c[x+1]&8)|(uQ[x]&16)|(uL[x]&32)|(c[x]&64);}
  const __m512i lo=_mm512_set1_epi8(15),b7=_mm512_set1_epi8(7),b56=_mm512_set1_epi8(56),b64=_mm512_set1_epi8(64);
  for(int x=0;x<W;x+=64){int m=W-x;__mmask64 k=m>=64?~0ULL:((1ULL<<m)-1);__m512i v=_mm512_maskz_loadu_epi8(k,b+x),q=_mm512_and_si512(_mm512_srli_epi16(v,4),lo),w=_mm512_and_si512(v,lo);__mmask64 mk[8];for(int h=1;h<8;h++)mk[h]=_mm512_cmpeq_epi8_mask(q,_mm512_set1_epi8(h));
   u64 r0=r.n(),r1=r.n();__m512i A0=lut(TT[0],w,mk),A1=lut(TT[1],w,mk),A2=lut(TT[2],w,mk),A3=lut(TT[3],w,mk);__m512i o=_mm512_mask_blend_epi8(r1,_mm512_mask_blend_epi8(r0,A0,A1),_mm512_mask_blend_epi8(r0,A2,A3));
   __mmask64 so=_mm512_test_epi8_mask(_mm512_maskz_loadu_epi8(k,s+x),lo);if(so){__m512i bb=_mm512_or_si512(_mm512_or_si512(_mm512_and_si512(_mm512_slli_epi16(_mm512_and_si512(v,b7),3),b56),_mm512_and_si512(_mm512_srli_epi16(v,3),b7)),_mm512_and_si512(v,b64));o=_mm512_mask_mov_epi8(o,so,bb);}
   _mm512_mask_storeu_epi8(b+x,k,o);}
  if(ZR)for(int x=0;x<ZR;x++)b[x]=draw(Nin,r);
 }}
 swap(A,B);}
void coarse(int b,vector<float>&o,int x0=0,int y0=0,int nx=0,int ny=0){if(!nx){nx=W/b;ny=H/b;}o.assign(nx*ny*3,0);
#pragma omp parallel for
 for(int j=0;j<ny;j++)for(int i=0;i<nx;i++){int c[7]={0};for(int y=0;y<b;y++){int Y=((y0+j*b+y)%H+H)%H;for(int x=0;x<b;x++){int X=((x0+i*b+x)%W+W)%W;u8 s=A[(size_t)Y*W+X];for(int k=0;k<7;k++)c[k]+=s>>k&1;}}
  double n=0,x=0,y=0;for(int k=0;k<7;k++){n+=c[k];x+=c[k]*cx[k];y+=c[k]*cy[k];}float*q=&o[(j*nx+i)*3];q[0]=n/(b*b);q[1]=n?x/n:0;q[2]=n?y/n:0;}}
int main(int c,char**v){string m=v[1];for(int i=0;i<64;i++)rg[i].s=0x9E3779B97F4A7C15ULL*(i+1)+7;fprintf(stderr,"colliding states %d\n",build());double d=.29;
 if(m=="visc"){W=1024;H=1024;ZR=0;A.resize(W*H);B=A;S.assign(W*H,0);double U=.15,k=2*M_PI/(H*.8660254);for(int y=0;y<H;y++){double N[7];feq(d,U*sin(2*M_PI*y/H),0,N);for(int x=0;x<W;x++)A[y*W+x]=draw(N,rg[0]);}
  double p0=0;for(int t=0;t<=24000;t++){if(t%4000==0){double s=0;for(int y=0;y<H;y++)for(int x=0;x<W;x++){u8 q=A[y*W+x];double p=0;for(int i=0;i<7;i++)if(q>>i&1)p+=cx[i];s+=p*sin(2*M_PI*y/H);}s*=2./(W*(double)H)/(7*d);if(t==4000)p0=s;if(t>4000)printf("t %d amp %.5f nu %.4f\n",t,s,-log(s/p0)/(k*k*(t-4000)));}step();}
  double dd=d*(1-d);printf("theory %.4f g %.4f\n",1/(28*dd*(1-8./7*dd))-.125,7./12*(1-2*d)/(1-d));return 0;}
 int D=atoi(v[2]);double U=atof(v[3]);W=14*D/8*8;H=int(7*D/.8660254)/8*8;A.resize((size_t)W*H);B=A;S.assign(A.size(),0);feq(d,U,0,Nin);
 double X0=3.5*D,Y0=H*.8660254/2;for(int y=0;y<H;y++)for(int x=0;x<W;x++){double a=x+.5*(y&1)-X0,b=y*.8660254-Y0;if(a*a+b*b<D*D/4.)S[(size_t)y*W+x]=1;}
 if(m=="run"){int n=atoi(v[4]),ev=atoi(v[5]);for(auto&q:A)q=draw(Nin,rg[0]);for(size_t i=0;i<A.size();i++)if(S[i])A[i]=0;
  int fr=0,t0=0;FILE*f;int hd[4]={W/8,H/8,D,ev};if(c>6){fr=atoi(v[6]);t0=(fr-1)*ev+1;FILE*g=fopen("sim/fhp.ck","rb");if(fread(A.data(),1,A.size(),g)!=A.size())return 1;fclose(g);f=fopen("sim/fhp.bin","r+b");fseek(f,16+(long)fr*(W/8)*(H/8)*12,SEEK_SET);}else{f=fopen("sim/fhp.bin","wb");fwrite(hd,4,4,f);}vector<float>o;
  for(int t=t0;t<n;t++){step();if(t%ev==0){coarse(8,o);fwrite(o.data(),4,o.size(),f);fflush(f);if(++fr%20==0){FILE*g=fopen("sim/fhp.tmp","wb");fwrite(A.data(),1,A.size(),g);fclose(g);rename("sim/fhp.tmp","sim/fhp.ck");}}}
 }
 if(m=="zoom"){ // zoom ck schedule out : lines "step mode b x0 y0 nx ny" mode0 raw states, 1 coarse
  FILE*g=fopen(v[4],"rb");if(fread(A.data(),1,A.size(),g)!=A.size())return 1;fclose(g);if(c>7){fill(S.begin(),S.end(),0);}
  ifstream f(v[5]);FILE*o=fopen(v[6],"wb");long st;int md,b,x0,y0,nx,ny;long t=0;vector<float>q;while(f>>st>>md>>b>>x0>>y0>>nx>>ny){while(t<st){step();t++;}
   if(md==0){for(int j=0;j<ny;j++)for(int i=0;i<nx;i++)fputc(A[(size_t)(((y0+j)%H+H)%H)*W+((x0+i)%W+W)%W],o);}else{coarse(b,q,x0,y0,nx,ny);fwrite(q.data(),4,q.size(),o);}}fclose(o);}
}
