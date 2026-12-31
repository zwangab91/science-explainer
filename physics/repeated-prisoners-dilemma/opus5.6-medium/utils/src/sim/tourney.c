// Reruns Axelrod's second tournament with the original 1980 programs (TourExec, compiled Fortran).
// tourney <A.so> <B.so> <first seed> <runs> <per-run csv> <mean-matrix bin>
#define _GNU_SOURCE
#include <dlfcn.h>
#include <link.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef int(*F)(int*,int*,int*,int*,float*,int*);
typedef struct{void*h;char*lo;size_t n;char*snap;F f[64];}Lib;
static const char*want;static Lib*cur;
static int cb(struct dl_phdr_info*i,size_t s,void*d){if(strcmp(i->dlpi_name,want))return 0;for(int k=0;k<i->dlpi_phnum;k++){const ElfW(Phdr)*p=&i->dlpi_phdr[k];if(p->p_type==PT_LOAD&&(p->p_flags&PF_W)){cur->lo=(char*)i->dlpi_addr+p->p_vaddr;cur->n=p->p_memsz;}
 }for(int k=0;k<i->dlpi_phnum;k++){const ElfW(Phdr)*p=&i->dlpi_phdr[k];if(p->p_type==PT_GNU_RELRO){char*e=(char*)i->dlpi_addr+p->p_vaddr+p->p_memsz;e=(char*)(((uintptr_t)e)&~4095ul);if(e>cur->lo){cur->n-=e-cur->lo;cur->lo=e;}}}return 1;}
static void ld(Lib*l,const char*p){l->h=dlopen(p,RTLD_NOW|RTLD_LOCAL);if(!l->h){puts(dlerror());exit(1);}want=p;cur=l;dl_iterate_phdr(cb,0);for(int i=0;i<63;i++){char n[16];sprintf(n,"k%dr_",i+31);l->f[i]=(F)dlsym(l->h,n);if(!l->f[i]){puts(n);exit(1);}}l->snap=malloc(l->n);memcpy(l->snap,l->lo,l->n);}
static uint64_t s;static float rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return (float)((s>>40)/16777216.0);}
static int P[2][2]={{3,0},{5,1}};
int main(int c,char**v){Lib A,B;ld(&A,v[1]);ld(&B,v[2]);int s0=atoi(v[3]),R=atoi(v[4]);FILE*o=fopen(v[5],"w");
 int L[5]={63,77,151,156,308};static double M[63][63],Cx[63][63];int tot=0;for(int i=0;i<5;i++)tot+=L[i];
 int maxlead=-99;
 for(int r=0;r<R;r++){s=0x9E3779B97F4A7C15ull*(s0+r+1);for(int i=0;i<20;i++)rnd();static double S[63][63];memset(S,0,sizeof S);
  for(int g=0;g<5;g++)for(int i=0;i<63;i++)for(int j=i;j<63;j++){
   memcpy(A.lo,A.snap,A.n);memcpy(B.lo,B.snap,B.n);int a=0,b=0,sa=0,sb=0,ca=0,cb_=0;
   for(int m=1;m<=L[g];m++){int m1=m,m2=m,a0=a,b0=b,a1=a,b1=b,x=sa,y=sb,x1=sa,y1=sb;float r1=rnd(),r2=rnd();
    int na=A.f[i](&b0,&m1,&x,&y,&r1,&a0)!=0,nb=B.f[j](&a1,&m2,&y1,&x1,&r2,&b1)!=0;a=na;b=nb;sa+=P[a][b];sb+=P[b][a];ca+=!a;cb_+=!b;}
   if(i==61&&sa-sb>maxlead)maxlead=sa-sb; if(j==61&&sb-sa>maxlead)maxlead=sb-sa;
   S[i][j]+=sa;Cx[i][j]+=ca;if(i!=j){S[j][i]+=sb;Cx[j][i]+=cb_;}}
  for(int i=0;i<63;i++){double t=0;for(int j=0;j<63;j++){t+=S[i][j];M[i][j]+=S[i][j];}fprintf(o,"%.5f%c",t/63/tot,i<62?',':'\n');}}
 fclose(o);FILE*q=fopen(v[6],"wb");for(int i=0;i<63;i++)for(int j=0;j<63;j++){M[i][j]/=(double)R*tot;}
 for(int i=0;i<63;i++)for(int j=0;j<63;j++)Cx[i][j]/=(double)R*tot;fwrite(M,sizeof M,1,q);fwrite(Cx,sizeof Cx,1,q);fclose(q);
 printf("largest lead tit for tat ever had at the end of a game: %d\n",maxlead);}
