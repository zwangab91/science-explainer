// Swendsen-Wang, square lattice. ising t(=T/Tc) L sweeps start(0 random,1 up) seed out
#include <bits/stdc++.h>
using namespace std;typedef uint64_t u64;struct R{u64 s;u64 n(){s^=s<<13;s^=s>>7;s^=s<<17;return s*0x2545F4914F6CDD1DULL;}};
int main(int c,char**v){double t=atof(v[1]);int L=atoi(v[2]),n=atoi(v[3]),st=atoi(v[4]);R r{0x9E3779B97F4A7C15ULL*(u64)atoi(v[5])};size_t N=(size_t)L*L;double K=log(1+sqrt(2))/2/t;uint32_t p=(1-exp(-2*K))*4294967295.;vector<uint8_t>s(N);vector<uint32_t>l(N);
 for(auto&q:s)q=st?1:r.n()>>63;auto F=[&](uint32_t a){while(l[a]!=a){l[a]=l[l[a]];a=l[a];}return a;};
 for(int k=0;k<n;k++){for(size_t i=0;i<N;i++)l[i]=i;auto U=[&](uint32_t a,uint32_t b){a=F(a);b=F(b);if(a<b)l[b]=a;else l[a]=b;};
  for(int y=0;y<L;y++)for(int x=0;x<L;x++){uint32_t i=(uint32_t)y*L+x,a=(uint32_t)y*L+(x+1)%L,b=(uint32_t)((y+1)%L)*L+x;u64 z=r.n();if(s[i]==s[a]&&(uint32_t)z<p)U(i,a);if(s[i]==s[b]&&(uint32_t)(z>>32)<p)U(i,b);}
  for(size_t i=0;i<N;i++){uint32_t q=F(i);if(q==i)s[i]=r.n()>>63;else s[i]=s[q];}
  if(k%5==4||(c>7&&k>138)||k==n-1){double e=0,m=0;for(int y=0;y<L;y++)for(int x=0;x<L;x++){int a=2*s[(size_t)y*L+x]-1;m+=a;e-=a*((2*s[(size_t)y*L+(x+1)%L]-1)+(2*s[(size_t)((y+1)%L)*L+x]-1));}printf("%d e %.5f m %.4f\n",k,e/N,m/N);fflush(stdout);if(c>7&&k>=140&&fabs(m/N)<.12)break;}}
 FILE*f=fopen(v[6],"wb");fwrite(s.data(),1,N,f);fclose(f);}
