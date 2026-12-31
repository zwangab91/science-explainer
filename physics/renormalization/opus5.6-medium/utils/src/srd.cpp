// multi-particle collision dynamics (Malevanets-Kapral), 90 deg, n=10, kT=.4, dt=1
#include <bits/stdc++.h>
using namespace std;typedef uint64_t u64;struct R{u64 s;u64 n(){s^=s<<13;s^=s>>7;s^=s<<17;return s*0x2545F4914F6CDD1DULL;}float f(){return (n()>>40)*(1.f/16777216);}float g(){float a=sqrtf(-2*logf(f()+1e-8f));return a*cosf(6.2831853f*f());}}r{88172645463325252ULL};
struct P{float x,y,u,v;};int W,H;vector<P>p,p2;vector<float>cu,cv;vector<int>cn;vector<int8_t>wall;const float kT=.4f,sT=sqrtf(.4f);float U;double X0,Y0,Rr;bool cyl;
void sortp(){vector<int>c(W*H+1,0);auto id=[&](P&q){return min(H-1,int(q.y))*W+min(W-1,int(q.x));};for(auto&q:p)c[id(q)+1]++;for(int i=0;i<W*H;i++)c[i+1]+=c[i];p2.resize(p.size());for(auto&q:p)p2[c[id(q)]++]=q;swap(p,p2);}
void step(){float sx=r.f(),sy=r.f();fill(cu.begin(),cu.end(),0);fill(cv.begin(),cv.end(),0);fill(cn.begin(),cn.end(),0);int W1=W+1;
 for(auto&q:p){float ox=q.x,oy=q.y;q.x+=q.u;q.y+=q.v;
  if(cyl){float a=q.x-X0,b=q.y-Y0;if(a*a+b*b<Rr*Rr){ // bounce back at mid-step
    q.x=ox;q.y=oy;q.u=-q.u;q.v=-q.v;}}
  if(q.y>=H)q.y-=H;if(q.y<0)q.y+=H;if(q.y>=H)q.y=0;if(q.x>=W)q.x-=W;if(q.x<0)q.x+=W;if(q.x>=W)q.x=0;
  if(cyl&&q.x<6){q.u=U+sT*r.g();q.v=sT*r.g();}
  int c=int(q.y+sy)%H*W+int(q.x+sx)%W;cu[c]+=q.u;cv[c]+=q.v;cn[c]++;}
 for(int c=0;c<W*H;c++){if(cyl&&wall[c]&&cn[c]<10&&cn[c]>0){int k=10-cn[c];float s=sqrtf(k*kT);cu[c]+=s*r.g();cv[c]+=s*r.g();cn[c]=10;}if(cn[c]){cu[c]/=cn[c];cv[c]/=cn[c];}wall[c]=(wall[c]&1)|((r.n()>>50&1)<<1);}
 for(auto&q:p){int c=int(q.y+sy)%H*W+int(q.x+sx)%W;float a=q.u-cu[c],b=q.v-cv[c];float s=(wall[c]&2)?1.f:-1.f;q.u=cu[c]-s*b;q.v=cv[c]+s*a;}}
int main(int c,char**v){string m=v[1];
 if(m=="visc"){W=H=256;cyl=false;cu.resize(W*H);cv=cu;cn.resize(W*H);wall.assign(W*H,0);for(int i=0;i<W*H*10;i++){P q{r.f()*W,r.f()*H,0,sT*r.g()};q.u=.2f*sinf(2*M_PI*q.y/H)+sT*r.g();p.push_back(q);}double k=2*M_PI/H,a0=0;sortp();
  for(int t=0;t<=4500;t++){if(t%750==0){double s=0;for(auto&q:p)s+=q.u*sin(k*q.y);s*=2./p.size();if(t==750)a0=s;if(t>750)printf("t %d amp %.4f nu %.4f\n",t,s,-log(s/a0)/(k*k*(t-750)));}step();if(t%60==0)sortp();}return 0;}
 int D=atoi(v[2]);U=atof(v[3]);int n=atoi(v[4]),ev=atoi(v[5]);W=14*D;H=7*D;cyl=true;X0=3.5*D;Y0=H/2.;Rr=D/2.;cu.resize(W*H);cv=cu;cn.resize(W*H);wall.assign(W*H,0);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){double d=hypot(x-X0,y-Y0);if(d<Rr+1.5)wall[y*W+x]=1;}
 for(size_t i=0;i<(size_t)W*H*10;i++){P q{r.f()*W,r.f()*H,U+sT*r.g(),sT*r.g()};if(hypot(q.x-X0,q.y-Y0)>Rr)p.push_back(q);}sortp();
 int b=3;int nx=W/b,ny=H/b;FILE*f=fopen("sim/srd.bin","wb");int hd[4]={nx,ny,D,ev};fwrite(hd,4,4,f);vector<float>o(nx*ny*3,0);
 if(c>6){ // record window from checkpoint: srd rec D U n ev ck x0 y0 w h
 }
 for(int t=1;t<=n;t++){step();if(t%50==0)sortp();if(t%5==0)for(auto&q:p){int i=q.x/b,j=q.y/b;if(i<nx&&j<ny){float*z=&o[(j*nx+i)*3];z[0]++;z[1]+=q.u;z[2]+=q.v;}}
  if(t%ev==0){for(int i=0;i<nx*ny;i++){float k=o[i*3];if(k>0){o[i*3+1]/=k;o[i*3+2]/=k;}o[i*3]=k/(ev/5)/(b*b);}fwrite(o.data(),4,o.size(),f);fflush(f);fill(o.begin(),o.end(),0);if(t%(ev*20)==0){FILE*g=fopen("sim/srd.tmp","wb");fwrite(p.data(),16,p.size(),g);fclose(g);rename("sim/srd.tmp","sim/srd.ck");}}}
}
