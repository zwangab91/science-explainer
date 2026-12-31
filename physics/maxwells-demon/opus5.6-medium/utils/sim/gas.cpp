// Flat gas of hard discs in two rooms. mode 0: watched door (demon). mode 1: hinged one-way flap with its own mass, hit by the molecules.
#include <bits/stdc++.h>
using namespace std;typedef double D;
const int PR=24;const D W=16,H=8,R=.19,PT=.12,HO=1.15; // half partition thickness, half hole height
struct B{D x,y,u,v;};D e_(const B&q){return q.u*q.u+q.v*q.v;}
int main(int c,char**a){D TO=1e9;if(c>6)TO=atof(a[6]);int mode=atoi(a[1]),n=atoi(a[2]);D T=atof(a[3]);int seed=atoi(a[4]);mt19937 g(seed);uniform_real_distribution<D>U(0,1);normal_distribution<D>G;
 const D S0=3.2; // rms speed per component at 20 C
 vector<B>b(n);for(int i=0;i<n;i++){bool ok=0;while(!ok){D s=i<n/2?-1:1;b[i]={s*(PT+R+.25+U(g)*(W/2-PT-2*R-.4)),-H/2+R+U(g)*(H-2*R),0,0};ok=1;for(int j=0;j<i;j++)if(hypot(b[i].x-b[j].x,b[i].y-b[j].y)<2*R+.02)ok=0;}b[i].u=G(g)*S0;b[i].v=G(g)*S0;}
 for(int h=0;h<2;h++){D e=0;int m=0;for(int i=h*n/2;i<(h+1)*n/2;i++){e+=b[i].u*b[i].u+b[i].v*b[i].v;m++;}D k=sqrt(2*S0*S0*m/e);for(int i=h*n/2;i<(h+1)*n/2;i++)b[i].u*=k,b[i].v*=k;}
 D th=2*S0*S0*.8; // fast if v^2 above this
 D KS=2*S0*S0;D L=2*HO-.04,M=mode==1?3.0:0,I=M*L*L/3,al=0,om=0;D dt=1./3840,E0=0;int fr=0;D door=0;bool want=0;long opens=0;
 auto E=[&]{D e=0;for(auto&q:b)e+=.5*(q.u*q.u+q.v*q.v);if(mode==1)e+=.5*I*om*om+KS*al;return e;};E0=E();
 FILE*f=fopen(a[5],"wb");long N=T/dt;D sumL=0,sumO=0,sumE=0;long cnt=0;int cr=0,cl=0;vector<int>side(n);for(int i=0;i<n;i++)side[i]=b[i].x>0;
 for(long s=0;s<=N;s++){
  if(s%64==0){ // 60 frames per sim second: door/flap, then x,y,v
   float d[2]={(float)(mode==1?al:door),(float)want};fwrite(d,4,2,f);for(auto&q:b){float z[3]={(float)q.x,(float)q.y,(float)hypot(q.u,q.v)};fwrite(z,4,3,f);}fr++;}
  if(!mode){ // the demon: open for a wanted molecule if no unwanted one would get in
   want=0;bool bad=0,in=0;for(auto&q:b){D d=fabs(q.x);if(d<PT+R&&fabs(q.y)<HO){in=1;continue;}bool tow=q.x*q.u<0;if(!tow||d>4)continue;D t=(d-PT-R)/fabs(q.u);if(t>.42)continue;D y=q.y+q.v*t,y2=q.y+q.v*(d+PT+R)/fabs(q.u);bool hit=fabs(y)<HO-R&&fabs(y2)<HO-R;if(!hit){if(fabs(y)<HO)if(fabs(q.u)>0)bad|=(e_(q)>th)==(q.x>0)?1:0;continue;}D e=q.u*q.u+q.v*q.v;bool good=q.x<0?e>th:e<th;if(good){if(t<.10&&2*(PT+R)/fabs(q.u)<.38)want=1;}else bad=1;}
   if(bad)want=0;if(in)want=1;if(s*dt>TO)want=1;D sp=dt/.07;door=min(1.,max(0.,door+(want?sp:-sp)));
  }
  bool open=mode==1||door>.5;
  for(auto&q:b){q.x+=q.u*dt;q.y+=q.v*dt;
   if(q.x<-W/2+R&&q.u<0)q.u=-q.u;if(q.x>W/2-R&&q.u>0)q.u=-q.u;if(q.y<-H/2+R&&q.v<0)q.v=-q.v;if(q.y>H/2-R&&q.v>0)q.v=-q.v;
   D d=fabs(q.x);if(d<PT+R){ if(fabs(q.y)>=HO||!open){ if(q.x*q.u<0&&(fabs(q.y)>=HO||d>PT))q.u=-q.u;}
     else { if(fabs(q.y)>HO-R&&d<PT&&q.y*q.v>0)q.v=-q.v; else if(d>=PT){for(int k=-1;k<=1;k+=2){D cx=q.x>0?PT:-PT,cy=k*HO,dx=q.x-cx,dy=q.y-cy,r=hypot(dx,dy);if(r<R){D vn=(q.u*dx+q.v*dy)/r;if(vn<0){q.u-=2*vn*dx/r;q.v-=2*vn*dy/r;}}}}}}
  }
  if(mode==1){ // flap hinged at top (x=PT, y=HO), angle al from closed, swings to the right only, stops at 80 degrees
   {om-=.5*KS/I*dt;al+=om*dt;om-=.5*KS/I*dt;}if(al<0){al=-al;if(om<0)om=-om;}D mx=1.4;if(al>mx){al=2*mx-al;if(om>0)om=-om;}
   D hx=PT,hy=HO-.02,tx=sin(al),ty=-cos(al);
   for(auto&q:b){D dx=q.x-hx,dy=q.y-hy;if(dx*dx+dy*dy>7)continue;D s1=dx*tx+dy*ty;s1=min(L,max(0.,s1));D nx=dx-s1*tx,ny=dy-s1*ty,r=hypot(nx,ny);if(r>R+.02||r==0)continue;nx/=r;ny/=r;
     // velocity of flap at contact: om * s1 * (cos al, sin al)
     D vx=om*s1*cos(al),vy=om*s1*sin(al),vn=(q.u-vx)*nx+(q.v-vy)*ny;if(vn>=0)continue;D ar=s1*(cos(al)*nx+sin(al)*ny);D J=-2*vn/(1+ar*ar/I);q.u+=J*nx;q.v+=J*ny;om-=J*ar/I;}
  }
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){D dx=b[i].x-b[j].x;if(fabs(dx)>2*R)continue;D dy=b[i].y-b[j].y,r2=dx*dx+dy*dy;if(r2>4*R*R)continue;D vn=(b[i].u-b[j].u)*dx+(b[i].v-b[j].v)*dy;if(vn>=0)continue;D k=vn/r2;b[i].u-=k*dx;b[i].v-=k*dy;b[j].u+=k*dx;b[j].v+=k*dy;}
  if(s>N/5&&s%16==0){int m=0;for(auto&q:b)m+=q.x<0;sumL+=m;sumE+=.5*I*om*om;cnt++;sumO+=al>.3;}
  for(int i=0;i<n;i++){D x=b[i].x;if(!side[i]&&x>.5){side[i]=1;cr++;}if(side[i]&&x<-.5){side[i]=0;cl++;}}
  if(s%(N/PR)==0){D e[2]={0,0};int m[2]={0,0};for(auto&q:b){int h=q.x>0;e[h]+=q.u*q.u+q.v*q.v;m[h]++;}printf("t %.0f  L %d %.0fC  R %d %.0fC  dE %.1e  cross > %d < %d\n",s*dt,m[0],293.15*e[0]/m[0]/2/S0/S0-273.15,m[1],293.15*e[1]/m[1]/2/S0/S0-273.15,E()/E0-1,cr,cl);}
 }
 printf("mean left %.2f of %d, flap energy/(kT/2) %.2f, open frac %.2f, frames %d\n",sumL/cnt,n,sumE/cnt/(.5*S0*S0),sumO/cnt,fr);}
