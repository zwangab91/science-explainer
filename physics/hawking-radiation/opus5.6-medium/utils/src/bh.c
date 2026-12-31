// Exact Schwarzschild ray tracer (G=c=M=1). Observer: rain (free fall from rest at infinity) or static.
#include <math.h>
#include <stdlib.h>
#include <string.h>
#define PI 3.14159265358979323846
#define BC 5.196152422706632
typedef struct {
  int W,H,ss; double r,lat,lon; int rain;      // observer position (disc plane z=0)
  double pitch,yaw,roll,fov;                   // pitch from inward axis; roll about view axis
  double t, expo, disc, sky, star, discT; double tw; int dbg;
} P;
static float *TEX=0; static int TW,TH; static float *TEXL=0; static int LW,LH;
static float *DN; enum{DW=2048,DH=1024};
static double *ST; static int NS;              // stars: x y z flux T
static float BBT[2048][3];                     // log T table 200..2e7
void set_tex(float*a,int w,int h,float*b,int lw,int lh){TEX=a;TW=w;TH=h;TEXL=b;LW=lw;LH=lh;}
void set_stars(double*s,int n){ST=s;NS=n;}
void set_disc(float*d){DN=d;}
void set_bb(float*b){memcpy(BBT,b,sizeof BBT);}
static inline void bb(double T,float*o){double x=(log(T)-log(200.))/(log(2e7)-log(200.))*2047;
  if(x<0){double k=exp(6*(x)/50);for(int i=0;i<3;i++)o[i]=BBT[0][i]*k;return;} if(x>2046)x=2046;int i=x;float f=x-i;
  for(int c=0;c<3;c++)o[c]=BBT[i][c]*(1-f)+BBT[i+1][c]*f;}
static double a0,a1,c0,c1;                     // E/w=a0+a1*dr ; rdot=c0+c1*dr  (dr = look-direction radial part)
static void setup(const P*p,double*psic){double f=1-2/p->r,b=sqrt(2/p->r);
  if(p->rain){a0=1;a1=b;c0=b;c1=1;
    // b(psi)=r sin/(1-b cos)=BC : pick the correct branch
    double lo,hi,m; double pk=b<1?acos(b):0; if(p->r>3){lo=0;hi=pk;}else{lo=PI;hi=pk;}
    for(int i=0;i<80;i++){m=.5*(lo+hi);double v=p->r*sin(m)/(1-b*cos(m)); if(v<BC&&v>0)lo=m;else hi=m;}*psic=.5*(lo+hi);
    if(fabs(p->r-3)<1e-3)*psic=acos(b);
  }else{double s=sqrt(f);a0=s;a1=0;c0=0;c1=s;double q=BC*s/p->r;if(q>1)q=1;*psic=p->r>3?asin(q):PI-asin(q);}}
#define NT 6000
#define NX 640
#define XM (3.3*PI)
static float *U=0,*DT=0; static double *PHI; static double thmin,thc,Amap,Dm;
static const double SA=9.0;
static inline double s2psi(double s){return thc+(PI-thc)*sinh(SA*s)/sinh(SA);}
static inline double psi2s(double p){return asinh((p-thc)/(PI-thc)*sinh(SA))/SA;}
static void table(const P*p){ if(!U){U=malloc(sizeof(float)*NT*NX);DT=malloc(sizeof(float)*NT*NX);PHI=malloc(sizeof(double)*NT);}
  setup(p,&thc);double dx=XM/(NX-1);
  for(int i=0;i<NT;i++){double s=(i+.5)/NT,psi=s2psi(s);if(psi>PI-1e-7)psi=PI-1e-7;
    double dr=-cos(psi),sn=sin(psi);double u=1/p->r,v=-(c0+c1*dr)*u/sn,x=0;int k=0;float*q=U+(size_t)i*NX;PHI[i]=1e9;
    q[k++]=u;double u00=u;int dead=0;
    while(k<NX){double h=dx;double hh=.06*u00/(fabs(v)+1e-12);if(hh<h&&u>-.5*u00)h=hh;if(h<1e-9)h=1e-9;
      if(dead){q[k]=q[k-1];k++;continue;}
      double k1=v,l1=-u+3*u*u,k2=v+.5*h*l1,uu=u+.5*h*k1,l2=-uu+3*uu*uu,k3=v+.5*h*l2;uu=u+.5*h*k2;double l3=-uu+3*uu*uu,k4=v+h*l3;uu=u+h*k3;double l4=-uu+3*uu*uu;
      double un=u+h/6*(k1+2*k2+2*k3+k4),vn=v+h/6*(l1+2*l2+2*l3+l4),xn=x+h;
      if(un<=0&&PHI[i]>1e8)PHI[i]=x+h*u/(u-un);
      while(k<NX&&k*dx<=xn){double f=(k*dx-x)/h;q[k++]=u+(un-u)*f;}
      u=un;v=vn;x=xn;if(u<-.3||u>50)dead=1;}
  }}
static inline float hsh(int x,int y){unsigned n=x*374761393u+y*668265263u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffffff)/16777216.f;}
static inline float dsamp(double r,double ph){ // disc noise tex: log r × phi
  double y=(log(r/5.5)/log(40/5.5))*(DH-1);if(y<0)y=0;if(y>DH-1.001)y=DH-1.001;double x=ph/(2*PI);x=(x-floor(x))*DW;
  int xi=x,yi=y;float fx=x-xi,fy=y-yi;xi%=DW;int x2=(xi+1)%DW;
  return (DN[yi*DW+xi]*(1-fx)+DN[yi*DW+x2]*fx)*(1-fy)+(DN[(yi+1)*DW+xi]*(1-fx)+DN[(yi+1)*DW+x2]*fx)*fy;}
static double RO=26;
void set_ro(double x){RO=x;}
static void texs(const float*T,int w,int h,const double*d,float*o){
  double lon=atan2(d[1],d[0]),z=d[2]>1?1:d[2]<-1?-1:d[2],lat=asin(z);double x=(.5-lon/(2*PI))*w-.5,y=(.5-lat/PI)*h-.5;
  if(y<0)y=0;if(y>h-1.001)y=h-1.001;x=x<0?x+w:x;int xi=x,yi=y;float fx=x-xi,fy=y-yi;xi%=w;int x2=(xi+1)%w;
  for(int c=0;c<3;c++)o[c]=(T[(yi*w+xi)*3+c]*(1-fx)+T[(yi*w+x2)*3+c]*fx)*(1-fy)+(T[((yi+1)*w+xi)*3+c]*(1-fx)+T[((yi+1)*w+x2)*3+c]*fx)*fy;}
static double B0[3],E1[3],E2[3],SR[9]; // radial out, two tangents ; sky rotation
void set_skyrot(double*m){memcpy(SR,m,sizeof SR);}
static double Cf[3],Cr[3],Cu[3];
static void cam(const P*p){double cl=cos(p->lat),sl=sin(p->lat),co=cos(p->lon),so=sin(p->lon);
  B0[0]=cl*co;B0[1]=cl*so;B0[2]=sl;E1[0]=-so;E1[1]=co;E1[2]=0;E2[0]=-sl*co;E2[1]=-sl*so;E2[2]=cl; //E2=up(north)
  // camera basis in (rad,E1,E2): forward starts inward, pitch toward E2(up), yaw about up
  double f[3]={-cos(p->pitch),0,sin(p->pitch)},u[3]={sin(p->pitch),0,cos(p->pitch)},r[3];
  double cy=cos(p->yaw),sy=sin(p->yaw);r[0]=f[1]*u[2]-f[2]*u[1];r[1]=f[2]*u[0]-f[0]*u[2];r[2]=f[0]*u[1]-f[1]*u[0];
  double ff[3],rr[3];for(int i=0;i<3;i++){ff[i]=f[i]*cy+r[i]*sy;rr[i]=r[i]*cy-f[i]*sy;}
  double cR=cos(p->roll),sR=sin(p->roll);for(int i=0;i<3;i++){Cf[i]=ff[i];Cr[i]=rr[i]*cR+u[i]*sR;Cu[i]=u[i]*cR-rr[i]*sR;}}
#define NS2 1400
static float *DT2=0;
// GP time elapsed along a ray: dT/dchi=w/(b u^2), w=(E+beta p^r)/(1-beta^2) with E=1, p^r=b u'
static void timerow(const float*u,float*o,double b){double dx=XM/(NX-1),s=0,h0=0,g0=0,r0=0,p0=0;int done=0;o[0]=0;for(int k=0;k<NX;k++){double x=u[k];
    int rising=k<NX-1&&u[k+1]>x; if(x<=1e-4||done||(rising&&x>.45)){done=1;o[k]=k?o[k-1]:0;continue;}
    double be2=2*x,be=sqrt(be2),A=b*b*x*x,q=1-A*(1-be2);double p=sqrt(q>0?q:0);
    double w=!rising?(1+be2*A)/(1+be*p):(1+be*p)/fabs(1-be2),r=1/x;double g=w/(b*x*x),h=p>1e-3?w/p:1e9;
    if(k)s+=(p>.35&&p0>.35)?.5*(h+h0)*fabs(r-r0):.5*(g+g0)*dx;o[k]=s;g0=g;h0=h;r0=r;p0=p;}}
static float *U2=0;
static void table2(const P*p){if(!U2){U2=malloc(sizeof(float)*NS2*NX);DT2=malloc(sizeof(float)*NS2*NX);}double dx=XM/(NX-1);
  for(int i=0;i<NS2;i++){double s=(i+.5)/NS2,psi=thc*(1-sinh(7*s)/sinh(7));float*q=U2+(size_t)i*NX;
    double dr=-cos(psi),sn=sin(psi)+1e-9,u=1/p->r,v=-(c0+c1*dr)*u/sn;double hs=dx,lim=.02*u/fabs(v);int sub=1;if(lim<hs){sub=(int)(hs/lim)+1;if(sub>40)sub=40;}hs/=sub;int k=0;q[k++]=u;
    while(k<NX){for(int j=0;j<sub;j++){double um=u+.5*hs*v,vm=v+.5*hs*(-u+3*u*u);u+=hs*vm;v+=hs*(-um+3*um*um);}q[k++]=u;if(u>.4)break;}
    while(k<NX)q[k++]=.5;timerow(q,DT2+(size_t)i*NX,p->r*sin(psi)/(a0+a1*dr)+1e-9);}}
static float LR[4][4097];static int LRi=0;
static double PT(double r){ // Page & Thorne 1974 flux for a=0, integrated numerically; returns T/Tmax
  double I=0;int n=200;double h=(r-6)/n;for(int i=0;i<n;i++){double x=6+(i+.5)*h,q=sqrt(1-3/x),E=(1-2/x)/q,L=sqrt(x)/q,O=pow(x,-1.5);double e=1e-4*x,x1=x+e,x2=x-e;double Lp=(sqrt(x1)/sqrt(1-3/x1)-sqrt(x2)/sqrt(1-3/x2))/(2*e);I+=(E-O*L)*Lp*h;}
  double q=sqrt(1-3/r),E=(1-2/r)/q,L=sqrt(r)/q,O=pow(r,-1.5);double F=1.5*O/r/((E-O*L)*(E-O*L))*I/r;static double M=0;if(M==0){M=1e-30;double b=0;for(double x=6.05;x<20;x+=.05){double v=PT(x);if(v>b)b=v;}M=b;}
  return pow(F>0?F:0,.25)/(M>1e-20?M:1);}
static void lrinit(void){for(int i=0;i<=4096;i++){double r=6+(RO-6)*i/4096.;LR[0][i]=pow(r,-1.5);LR[1][i]=(1-exp(-(r-5.98)/.35))*(1-1/(1+exp(-(r-.72*RO)/(.09*RO))));
  LR[2][i]=PT(r);LR[3][i]=sqrt(1-3/r);}LRi=1;}
static inline float lr(int k,double r){double x=(r-6)/(RO-6)*4096;if(x<0)x=0;if(x>4095.99)x=4095.99;int i=x;float f=x-i;return LR[k][i]*(1-f)+LR[k][i+1]*f;}
static double*PR=0;static int PRN=0;
static void shade(const P*p,const double*d,float*o){ // d in (rad,E1,E2), unit
  o[0]=o[1]=o[2]=o[3]=0;double psi=acos(-d[0]>1?1:-d[0]<-1?-1:-d[0]);double s=psi2s(psi)*NT-.5;
  int vis=psi>thc;double E=a0+a1*d[0];double h=sqrt(d[1]*d[1]+d[2]*d[2])+1e-12;
  double er[3],ec[3];for(int i=0;i<3;i++){er[i]=B0[i];ec[i]=(d[1]*E1[i]+d[2]*E2[i])/h;}
  float T=1; int neg=0;
  // table covers psi>thc with s>=0; inside shadow (outside r>3M) rays can still cross the disc only if disc between: integrate directly
  float tmp[NX];const float*q0,*q1,*t0,*t1;float fs=0;double phi;
  if(!vis){ if(p->r<6||!p->disc)return; // rays into the hole: may hit near side of disc
    double s2=asinh((1-psi/thc)*sinh(7))/7*NS2-.5;if(s2<0)s2=0;if(s2>NS2-1.001)s2=NS2-1.001;int i=s2;fs=s2-i;q0=U2+(size_t)i*NX;q1=q0+NX;t0=DT2+(size_t)i*NX;t1=t0+NX;phi=1e9;
  }else{ if(s<0)s=0;if(s>NT-1.001)s=NT-1.001;int i=s;fs=s-i;q0=U+(size_t)i*NX;q1=q0+NX;t0=DT+(size_t)i*NX;t1=t0+NX;
    phi=PHI[i]>1e8||PHI[i+1]>1e8?(PHI[i+1]<1e8?PHI[i+1]:1e9):PHI[i]*(1-fs)+PHI[i+1]*fs; }
  if(p->disc>0){ // plane z=0: er.z cosx + ec.z sinx =0
    double x0=atan2(-er[2],ec[2]);while(x0<=0)x0+=PI;while(x0>PI)x0-=PI;double dx=XM/(NX-1);
    for(int n=0;n<3&&T>.01;n++){double x=x0+n*PI;double k=x/dx;if(k>NX-2||x>phi)break;int ki=k;float fk=k-ki;
      double ua=q0[ki]*(1-fs)+q1[ki]*fs,ub=q0[ki+1]*(1-fs)+q1[ki+1]*fs,u=ua+(ub-ua)*fk;if(u<=1/RO)continue; if(u>1/6.)continue;
      double r=1/u,du=(ub-ua)/dx,cx=cos(x),sx=sin(x);double pt[3],tg[3];double drx=-du/(u*u);
      for(int i=0;i<3;i++){pt[i]=er[i]*cx+ec[i]*sx;double e=-er[i]*sx+ec[i]*cx;tg[i]=drx*pt[i]+r*e;}
      double cosi=fabs(tg[2])/sqrt(drx*drx+r*r);double ph=atan2(pt[1],pt[0]);
      double om=lr(0,r);double td=(t0[ki]*(1-fs)+t1[ki]*fs)*(1-fk)+(t0[ki+1]*(1-fs)+t1[ki+1]*fs)*fk;if(PR){if(PRN<3){PR[4+4*PRN]=r;PR[5+4*PRN]=td;PR[6+4*PRN]=pt[1];PR[7+4*PRN]=0;}}
      // two-phase texture advection keeps shear from winding up
      double per=1200,ta=(p->t-td)/per;double f1=ta-floor(ta),f2=ta+.5-floor(ta+.5);double w1=1-fabs(2*f1-1),w2=1-w1;
      double n1=dsamp(r,ph-om*(f1-.5)*per),n2=dsamp(r,ph+2.1-om*(f2-.5)*per);double nz=(w1*n1+w2*n2);nz=.5+(nz-.5)/sqrt(w1*w1+w2*w2);
      double prof=lr(1,r);
      double dens=prof*pow(nz<0?0:nz,1.9)*4.6;double tau=dens*.9/(cosi+.13);double al=1-exp(-tau);
      // photon Lz about disc axis: traced backwards, so L reverses
      double L=h*p->r; double nzL=er[0]*ec[1]-er[1]*ec[0]; double Lz=-L*nzL; double wem=(E-om*Lz)/lr(3,r);
      double g=1/wem; if(PR){if(PRN<3)PR[7+4*PRN]=g;PRN++;} if(g<=0)continue;
      double Tm=p->discT*lr(2,r)*(.88+.24*nz);float c[3];bb(Tm*g,c);
      double k2=p->disc*(.35+1.1*nz);{double l=.25*c[0]+.6*c[1]+.15*c[2];for(int i=0;i<3;i++){c[i]=l+(c[i]-l)*1.35;if(c[i]<0)c[i]=0;}}for(int i=0;i<3;i++)o[i]+=T*al*c[i]*k2;T*=1-al;}
  }
  if(PR){PR[0]=vis&&E>0;PR[1]=phi;PR[2]=1/E;PR[3]=PRN;}
  o[3]=0;
  if(vis&&phi<1e8&&E>0){double x=phi,v[3],w[3];for(int i=0;i<3;i++)v[i]=er[i]*cos(x)+ec[i]*sin(x);
    for(int i=0;i<3;i++)w[i]=SR[i*3]*v[0]+SR[i*3+1]*v[1]+SR[i*3+2]*v[2];
    float c[3];if(phi>1.6*PI)texs(TEXL,LW,LH,w,c);else texs(TEX,TW,TH,w,c);double g=1/E;float b1[3],b2[3];bb(5200*g,b1);bb(5200,b2);
    for(int i=0;i<3;i++)o[i]+=T*c[i]*p->sky*b1[i]/b2[i];o[3]=T;}
}
static void dir(const P*p,double x,double y,double*d){double k=tan(p->fov/2)*2/p->W;double a=(x-p->W*.5)*k,b=(p->H*.5-y)*k;double n=1/sqrt(1+a*a+b*b);
  for(int i=0;i<3;i++)d[i]=(Cf[i]+a*Cr[i]+b*Cu[i])*n;}
void render(const P*p,float*out){ // out: H*W*4 linear RGB + sky transparency
  if(!LRi)lrinit();cam(p);table(p);if(p->disc>0)for(int i=0;i<NT;i++){double psi=s2psi((i+.5)/NT);if(psi>PI-1e-7)psi=PI-1e-7;double E=a0-a1*cos(psi);if(E>1e-9)timerow(U+(size_t)i*NX,DT+(size_t)i*NX,p->r*sin(psi)/E+1e-9);else memset(DT+(size_t)i*NX,0,NX*4);}if(p->disc>0&&p->r>=6)table2(p);int W=p->W,H=p->H;
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){double d[3];dir(p,x+.5,y+.5,d);shade(p,d,out+4*((size_t)y*W+x));}
  if(p->ss>1){ // adaptive supersampling where contrast is high
    float*c=malloc(sizeof(float)*4*W*H);memcpy(c,out,sizeof(float)*4*W*H);int n=p->ss;
    for(int y=0;y<H;y++)for(int x=0;x<W;x++){float*q=c+4*((size_t)y*W+x);float mn=1e9,mx=-1,am=9,aM=-1;
      for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){int X=x+i,Y=y+j;if(X<0||Y<0||X>=W||Y>=H)continue;float*z=c+4*((size_t)Y*W+X);float l=z[0]+z[1]+z[2];if(l<mn)mn=l;if(l>mx)mx=l;if(z[3]<am)am=z[3];if(z[3]>aM)aM=z[3];}
      if((mx-mn)*p->expo<.11*(.6+mn*p->expo)&&aM-am<.3)continue;double a[4]={0};
      for(int j=0;j<n;j++)for(int i=0;i<n;i++){double d[3];float o[4];dir(p,x+(i+.5)/n,y+(j+.5)/n,d);shade(p,d,o);
        double w=1/(1+.15*p->expo*(o[0]+o[1]+o[2]));a[3]+=o[3]/(double)(n*n);for(int k=0;k<3;k++)a[k]+=o[k]/(double)(n*n);(void)w;}
      for(int k=0;k<4;k++)out[4*((size_t)y*W+x)+k]=a[k];}
    free(c);}
  if(p->star>0){double k=1/(tan(p->fov/2)*2/W);double pix=1/(k*k); // solid angle per pixel approx
    for(int i=0;i<NS;i++){double*s=ST+5*i;double v[3];for(int j=0;j<3;j++)v[j]=SR[j]*s[0]+SR[3+j]*s[1]+SR[6+j]*s[2];
      double cr=v[0]*B0[0]+v[1]*B0[1]+v[2]*B0[2],e1=v[0]*E1[0]+v[1]*E1[1]+v[2]*E1[2],e2=v[0]*E2[0]+v[1]*E2[1]+v[2]*E2[2];
      double hh=sqrt(e1*e1+e2*e2)+1e-12,al=atan2(hh,cr);
      for(int m=0;m<3;m++){double tg=m==0?al:m==1?2*PI-al:2*PI+al;int lo=0,hi=NT-1;if(tg>PHI[0]||tg<PHI[NT-1])continue; // PHI decreasing in index
        while(hi-lo>1){int q=(lo+hi)/2;if(PHI[q]>tg)lo=q;else hi=q;}
        double f=(PHI[lo]-tg)/(PHI[lo]-PHI[hi]+1e-15);double sg=((lo+f)+.5)/NT,ps=s2psi(sg);double dps=(s2psi((hi+.5)/NT)-s2psi((lo+.5)/NT))/(PHI[lo]-PHI[hi]+1e-15);
        double sp=sin(ps),sgn=m==1?-1:1;double d[3]={-cos(ps),sgn*sp*e1/hh,sgn*sp*e2/hh};
        double z=d[0]*Cf[0]+d[1]*Cf[1]+d[2]*Cf[2];if(z<.05)continue;double X=(d[0]*Cr[0]+d[1]*Cr[1]+d[2]*Cr[2])/z*k+W*.5,Y=H*.5-(d[0]*Cu[0]+d[1]*Cu[1]+d[2]*Cu[2])/z*k;
        if(X<2||Y<2||X>W-3||Y>H-3)continue;double E=a0+a1*d[0];if(E<=0)continue;
        double mag=fabs(sp*dps/(sin(al)+1e-6));if(mag>60)mag=60;float c[3];bb(s[4]/E,c);
        float A=out[4*((size_t)((int)Y)*W+(int)X)+3];if(A<.02)continue;double sig=.62*W/1920.;if(sig<.55)sig=.55;
        double F=s[3]*mag*p->star*A/(2*PI*sig*sig)*(W/1920.)*(W/1920.);int R=(int)(3*sig)+1;
        for(int jy=-R;jy<=R;jy++)for(int jx=-R;jx<=R;jx++){int px=(int)X+jx,py=(int)Y+jy;if(px<0||py<0||px>=W||py>=H)continue;double ex=px+.5-X,ey=py+.5-Y;double w=F*exp(-(ex*ex+ey*ey)/(2*sig*sig));
          float*o=out+4*((size_t)py*W+px);for(int c2=0;c2<3;c2++)o[c2]+=w*c[c2];}
      }}}
}
void critical(const P*p,double*o){setup(p,o);}
// geodesic for diagrams: from (r0) with b, inward/outward sign; returns n points of (r,phi)
int geo(double b,double r0,int in,double*o,int nmax,double h){double u=1/r0,q=1/(b*b)-u*u+2*u*u*u;if(q<0)return 0;double v=(in?1:-1)*sqrt(q);int n=0;double x=0;
  while(n<nmax&&u>1e-3&&u<.5){o[2*n]=1/u;o[2*n+1]=x;n++;double um=u+.5*h*v,vm=v+.5*h*(-u+3*u*u);u+=h*vm;v+=h*(-um+3*um*um);x+=h;}return n;}

void probe(const P*p,const double*d,double*o){float c[4];PR=o;PRN=0;for(int i=0;i<16;i++)o[i]=0;double T=0;(void)T;shade(p,d,c);PR=0;}
