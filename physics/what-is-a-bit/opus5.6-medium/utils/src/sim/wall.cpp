// A wall of 320x180 lamps, each only on or off.  stdin per frame: seed cx cy width tilt (text line) then 57600 bytes of brightness 0..255
#include "hdr.h"
int main(int c,char**a){int W=atoi(a[1]),H=W*9/16;const int N=320,M=180;std::vector<uint8_t>L(N*M);long seed;double cx,cy,wd,ti,yaw;char ln[200];double f=W/2/tan(20*M_PI/180);
 while(fgets(ln,200,stdin)&&sscanf(ln,"%ld %lf %lf %lf %lf %lf",&seed,&cx,&cy,&wd,&ti,&yaw)==6){if(fread(L.data(),1,L.size(),stdin)!=L.size())return 1;double D=wd/2/tan(20*M_PI/180);V3 tg{cx,cy,0},dir=norm({sin(yaw),sin(ti),1});V3 cp=tg+dir*D,fw=dir*-1,rt=norm(cross(fw,{0,1,0})),up=cross(rt,fw);VF I(W*H*3);
#pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float r=0,g=0,b=0;const int S=wd>90?3:2;for(int j=0;j<S;j++)for(int i=0;i<S;i++){V3 d=fw+rt*((x+(i+.5)/S-W*.5)/f)+up*(-(y+(j+.5)/S-H*.5)/f);double t=-cp.z/d.z;double X=cp.x+d.x*t+N/2.,Y=M/2.-(cp.y+d.y*t);
    // light spilling from the neighbours onto the panel
    int xi=floor(X),yi=floor(Y);float bk=1-.72*sst(40,300,wd);float R=.0045f*bk,G=.006f*bk,B=.010f*bk;if(X<-.5||Y<-.5||X>N+.5||Y>M+.5){r+=.0012f;g+=.002f;b+=.004f;continue;}
    for(int q=-1;q<=1;q++)for(int p=-1;p<=1;p++){int u=xi+p,v=yi+q;if(u<0||v<0||u>=N||v>=M)continue;float l=L[v*N+u]/255.f;double dx=X-u-.5,dy=Y-v-.5,d2=dx*dx+dy*dy;float h=.055f*l*exp(-d2*3.2);R+=h;G+=h*.52f;B+=h*.18f;
     if(d2<.36*.36&&!p&&!q){double e=sqrt(d2)/.36,z=sqrt(1-e*e);double sp=exp(-((dx+.12)*(dx+.12)+(dy+.13)*(dy+.13))*260);R=bk*(.010f+.012f*z+.10f*sp)+l*(1.25f*z*z+.45f);G=bk*(.012f+.014f*z+.10f*sp)+l*(.86f*z*z+.17f);B=bk*(.018f+.02f*z+.12f*sp)+l*(.42f*z*z*z+.03f);if(e>.93){R*=.5f;G*=.5f;B*=.5f;}}}
    r+=R;g+=G;b+=B;}
   float*o=&I[(y*W+x)*3];float k=1.f/(S*S);double gn=1+.75*sst(40,300,wd);o[0]=r*k*gn;o[1]=g*k*gn;o[2]=b*k*gn;}
  glow(I,W,H,.30f,.30f);put(I,W,H,1.0,seed);}}
