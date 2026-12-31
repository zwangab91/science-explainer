// Roads of light that split in two at every step.  stdin: per frame "seed n v lit sub dv" ; raw frames out
// n = forks grown so far (tips are lights), v = forks already taken by the traveller, dv = forks passed during the exposure
#include "hdr.h"
#include <random>
const double RT=.635,A0=.62;const int NL=273;int turn[400];
struct Fr{double x,y,a,s;};            // place, heading, size
Fr step(Fr f,int t){double L=f.s;Fr g;double b=f.a+t*A0*.5;g.x=f.x+cos(b)*L;g.y=f.y+sin(b)*L;g.a=f.a+t*A0;g.s=f.s*RT;return g;}
Fr back(Fr g,int t){double s=g.s/RT,a=g.a-t*A0,b=a+t*A0*.5;return{g.x-cos(b)*s,g.y-sin(b)*s,a,s};}
int W,H;VF*I;double f;V3 cp,fw,rt,up;double n_,v_,wt;
inline bool pr(double x,double y,double&X,double&Y,double&z){V3 d=V3{x,y,0}-cp;z=dot(d,fw);if(z<.02)return false;X=W*.5+f*dot(d,rt)/z;Y=H*.5-f*dot(d,up)/z;return true;}
void dab(double x,double y,double s,float r,float g,float b){s=std::max(s,.55);int k=ceil(s*3);if(x<-k||y<-k||x>W+k||y>H+k)return;float N=1;for(int yy=std::max(0,(int)y-k);yy<=std::min(H-1,(int)y+k);yy++)for(int xx=std::max(0,(int)x-k);xx<=std::min(W-1,(int)x+k);xx++){float w=N*expf(-.5*((xx+.5-x)*(xx+.5-x)+(yy+.5-y)*(yy+.5-y))/(s*s));float*o=&(*I)[(yy*W+xx)*3];o[0]+=r*w;o[1]+=g*w;o[2]+=b*w;}}
void road(Fr a,int t,double g,float r,float gg,float b,double wd){ // gentle curve from fork to fork
 double L=a.s,b1=a.a+t*A0*.5;double x1=a.x+cos(b1)*L,y1=a.y+sin(b1)*L;double cx=a.x+cos(a.a)*L*.5,cy=a.y+sin(a.a)*L*.5;double px=0,py=0;bool h=false;double acc=1e9;int m=48;for(int i=0;i<=m;i++){double u=g*i/m,q=1-u;double x=q*q*a.x+2*u*q*cx+u*u*x1,y=q*q*a.y+2*u*q*cy+u*u*y1,X,Y,z;if(!pr(x,y,X,Y,z)){h=false;continue;}double s=std::max(.6*W/1920,std::min(9.*W/1920,wd*L*f/z));float fd=std::min(1.,wd*L*f/z/(.6*W/1920));fd=std::max(fd,.18f);
  if(h){double l=hypot(X-px,Y-py);int k=std::min(400,(int)ceil(l/(s*.9)));for(int j=1;j<=k;j++)dab(px+(X-px)*j/k,py+(Y-py)*j/k,s,r*fd*wt,gg*fd*wt,b*fd*wt);}px=X;py=Y;h=true;}}
void sub(Fr a,int lev,double alive,int depth,bool onp,int maxl){ // everything beyond the fork at 'a'
 double X,Y,z;bool ok=pr(a.x,a.y,X,Y,z);double px=ok?a.s*f/z:1e9;double k=1000./1920*W;
 if(ok&&px<k*3&&(X<-px*3||Y<-px*3||X>W+px*3||Y>H+px*3))return;if(!ok&&depth>7)return;
 bool leaf=lev>=n_||lev>=maxl;
 if(onp&&lev==NL&&ok){double s=std::min(26.*W/1920,.10*px);float b=1.1*wt;dab(X,Y,s,b*2.2f,b*1.35f,b*.55f);dab(X,Y,s*3.2,b*.35f,b*.18f,b*.06f);return;}
 if(leaf||px<2.2*W/1920||depth>26){ if(!ok)return; // a place at the end of the road
  double s=std::max(1.0*W/1920,std::min(9.*W/1920,.055*px));float b=(leaf?1.5f:.85f)*wt*std::min(1.,.25+px/(5.*W/1920));dab(X,Y,s,b*(alive*1.f+(1-alive)*.012f),b*(alive*.60f+(1-alive)*.022f),b*(alive*.22f+(1-alive)*.055f));return;}
 double g=std::min(1.,n_-lev);for(int t=-1;t<=1;t+=2){bool p=onp&&lev<NL&&t==turn[lev];double al=alive;if(onp&&!p)al=alive*(1-sst(lev+.25,lev+.75,v_));float c=.30*al;
  if(p&&v_>lev){double q=std::min(1.,v_-lev);road(a,t,g,.26,.16,.07,.014);road(a,t,q,.17,.105,.046,.013);}else road(a,t,g,c*1.f+.006*(1-al),c*.62f+.013*(1-al),c*.28f+.034*(1-al),.014);
  if(g>=1)sub(step(a,t),lev+1,al,depth+1,p,maxl);else{double b=a.a+t*A0*.5,X,Y,z;double u=g,q=1-u,L=a.s;double x1=a.x+cos(b)*L,y1=a.y+sin(b)*L,cx=a.x+cos(a.a)*L*.5,cy=a.y+sin(a.a)*L*.5;if(pr(q*q*a.x+2*u*q*cx+u*u*x1,q*q*a.y+2*u*q*cy+u*u*y1,X,Y,z))dab(X,Y,std::max(1.*W/1920,std::min(9.*W/1920,.05*L*f/z)),1.5*al*wt,.9*al*wt,.33*al*wt);}}}
int main(int c,char**a){W=atoi(a[1]);H=W*9/16;f=W/2/tan(22*M_PI/180);std::mt19937 r(5);int run=0;for(int i=0;i<400;i++){turn[i]=(r()&1)?1:-1;if(i>1&&turn[i]==turn[i-1]&&turn[i]==turn[i-2])turn[i]=-turn[i];}
 long seed;double n,v,cam,dv,end;int ns;while(scanf("%ld %lf %lf %lf %lf %d %lf",&seed,&n,&v,&cam,&dv,&ns,&end)==7){
  VF T(W*H*3,0.f);std::vector<VF>B(ns);
#pragma omp parallel for schedule(dynamic,1)
  for(int k=0;k<ns;k++){}
  // sub-exposures one after another inside threads: every thread needs its own globals, so run in processes instead
  for(int k=0;k<ns;k++){B[k].assign(W*H*3,0.f);I=&B[k];double o=ns>1?dv*((k+.5)/ns-.5):0;v_=std::min((double)NL,std::max(0.,v+o));n_=std::max(n,v_<20?n:1e9);if(n>=20)n_=std::max(n_,v_+30);double q=std::min((double)NL,cam+o);wt=1;
   int k0=std::max(0,(int)floor(q));k0=std::min(k0,NL);Fr F0{0,0,M_PI/2,1};
   // smooth camera: B-spline over the neighbouring forks on the path, all in the frame of fork k0
   double X=0,Y=0,A=0,wS=0;Fr fr[13];fr[6]=F0;for(int j=1;j<=6;j++){int l=k0+j-1;fr[6+j]=l<NL?step(fr[5+j],turn[l]):Fr{fr[5+j].x,fr[5+j].y,fr[5+j].a,fr[5+j].s*RT};}for(int j=1;j<=6;j++){int l=k0-j;if(l>=0)fr[6-j]=back(fr[7-j],turn[l]);else{Fr g=fr[7-j];fr[6-j]=Fr{g.x-cos(g.a)*g.s/RT*.0,g.y-sin(g.a)*g.s/RT*.0,g.a,g.s/RT};}}
   for(int j=0;j<13;j++){double d=fabs(q-(k0+j-6))/1.35;double w=d<1?2/3.-d*d+d*d*d/2:d<2?pow(2-d,3)/6:0;X+=w*fr[j].x;Y+=w*fr[j].y;A+=w*fr[j].a;wS+=w;}X/=wS;Y/=wS;A/=wS;{int e=6+NL-k0;if(end>0&&e<13){X+=(fr[e].x-X)*end;Y+=(fr[e].y-Y)*end;}}double S=pow(RT,q-k0);
   V3 dir{cos(A),sin(A),0};double nearr=1-.55*end;cp=V3{X,Y,0}-dir*(1.55*S*nearr)+V3{0,0,1.75*S*nearr};V3 look=V3{X,Y,0}+dir*(1.0*S*(1-end));fw=norm(look-cp);rt=norm(cross(fw,{0,0,1}));up=cross(rt,fw);
   // start a few forks back so that roads already passed stay in view
   int b=std::min(k0,5);Fr g=F0;for(int j=1;j<=b;j++)g=back(g,turn[k0-j]);
   if(k0-b==0){Fr h{g.x-cos(g.a)*g.s*1.2,g.y-sin(g.a)*g.s*1.2,g.a,g.s*1.2};double px,py,z,qx,qy;for(int i=0;i<60;i++){double u=i/60.;if(pr(h.x+(g.x-h.x)*u,h.y+(g.y-h.y)*u,px,py,z)){}}
     bool hh=false;double lx=0,ly=0;for(int i=0;i<=200;i++){double u=i/200.;if(pr(h.x+(g.x-h.x)*u,h.y+(g.y-h.y)*u,px,py,z)){double s=.013*g.s*f/z;if(hh){double l=hypot(px-lx,py-ly);int m=ceil(l/s);for(int e=1;e<=m;e++)dab(lx+(px-lx)*e/m,ly+(py-ly)*e/m,s,.43*wt,.265*wt,.116*wt);}lx=px;ly=py;hh=true;}}}
   sub(g,k0-b,1,0,true,NL);}
  for(int k=0;k<ns;k++)
#pragma omp parallel for
   for(int i=0;i<W*H*3;i++)T[i]+=std::min(3.f,B[k][i])/ns*(ns>1?1.15f:1);
#pragma omp parallel for
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float g=.5f+.5f*(1-float(y)/H);T[(y*W+x)*3]+=.0035f*g;T[(y*W+x)*3+1]+=.0055f*g;T[(y*W+x)*3+2]+=.012f*g;}
  glow(T,W,H,.45f,.40f);put(T,W,H,1.05,seed);}
}
