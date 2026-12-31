// Draws the world's people as points of light on a globe. Frame settings come from stdin, raw frames go to stdout.
#include "hdr.h"
struct Ras{int w,h;double x0,x1,y0,y1;std::vector<uint8_t>d;Ras(const char*f,int w,int h,double a,double b,double c,double e):w(w),h(h),x0(a),x1(b),y0(c),y1(e),d((size_t)w*h){FILE*g=fopen(f,"rb");if(!g||fread(d.data(),1,d.size(),g)!=d.size())exit(3);fclose(g);}
 bool in(double x,double y)const{return x>x0&&x<x1&&y>y0&&y<y1;}
 float at(double x,double y)const{double u=(x-x0)/(x1-x0)*w-.5,v=(y1-y)/(y1-y0)*h-.5;u=std::clamp(u,0.,w-1.001);v=std::clamp(v,0.,h-1.001);int i=u,j=v;u-=i;v-=j;size_t k=(size_t)j*w+i;int r=i+1<w,s=j+1<h?w:0;return((d[k]*(1-u)+d[k+r]*u)*(1-v)+(d[k+s]*(1-u)+d[k+s+r]*u)*v)/255;}};
template<class T>std::vector<T> load(const char*f){FILE*g=fopen(f,"rb");if(!g)exit(2);fseek(g,0,2);long n=ftell(g);rewind(g);std::vector<T>v(n/sizeof(T));if(fread(v.data(),1,n,g)!=(size_t)n)exit(2);fclose(g);return v;}
const double R=6371,D2=M_PI/180;V3 uv(double lo,double la){lo*=D2;la*=D2;return{cos(la)*cos(lo),cos(la)*sin(lo),sin(la)};}
int main(int c,char**a){int W=atoi(a[1]),H=W*9/16;auto X=load<V3>("sim/xyz.bin");auto P=load<float>("sim/pop.bin");auto Dp=load<uint8_t>("sim/dep.bin");size_t N=P.size();
 double TXY[2]={29.0265,41.0275};
 Ras L0("sim/l0.raw",12288,6144,-180,180,-90,90),L1("sim/l1.raw",8800,4800,18,40,33,45),L2("sim/l2.raw",7200,5200,4,22,35,48),L3("sim/l3.raw",12288,12288,28.90,29.16,40.93,41.12),L4("sim/l4.raw",8192,8192,TXY[0]-.014,TXY[0]+.014,TXY[1]-.0105,TXY[1]+.0105),L5("sim/l5.raw",8192,8192,12.425,12.485,41.880,41.925),L6("sim/l6.raw",12288,12288,12.30,12.62,41.80,42.01),TP("sim/topo.raw",4096,2048,-180,180,-90,90);
 const int B=4096;size_t nb=(N+B-1)/B;std::vector<V3>bc(nb);std::vector<double>br(nb);
#pragma omp parallel for
 for(size_t i=0;i<nb;i++){V3 s{0,0,0};size_t e=std::min(N,(i+1)*B);for(size_t j=i*B;j<e;j++)s=s+X[j];s=s*(1./(e-i*B));double r=0;for(size_t j=i*B;j<e;j++){V3 d=X[j]-s;r=std::max(r,dot(d,d));}bc[i]=s*R;br[i]=sqrt(r)*R;}
 double f=W/2/tan(20*D2);double lo,la,Wd,pit,hd,ex,shx;long seed;
 while(scanf("%ld %lf %lf %lf %lf %lf %lf %lf",&seed,&lo,&la,&Wd,&pit,&hd,&ex,&shx)==8){
  float al[256];for(int i=0;i<256;i++)al[i]=1;for(int i=1;i<=24;i++){double v;if(scanf("%lf",&v)!=1)return 1;al[i==24?255:i]=v;}
  double deadk;int nl;if(scanf("%lf %d",&deadk,&nl)!=2)return 1;struct Ln{int ax;double v,a,b,al;};std::vector<Ln>ln(nl);for(auto&l:ln)if(scanf("%d %lf %lf %lf %lf",&l.ax,&l.v,&l.a,&l.b,&l.al)!=5)return 1;int ns;if(scanf("%d",&ns)!=1)return 1;struct Sp{double lo,la,b,r;};std::vector<Sp>sp(ns);for(auto&s:sp)if(scanf("%lf %lf %lf %lf",&s.lo,&s.la,&s.b,&s.r)!=4)return 1;
  V3 T=uv(lo,la),E=norm(cross({0,0,1},T)),Nn=cross(T,E);V3 fw0=Nn*cos(hd*D2)+E*sin(hd*D2);double D=Wd/2/tan(20*D2);V3 pos=T*R+(T*cos(pit*D2)-fw0*sin(pit*D2))*D;V3 fw=norm(T*R-pos),rt=norm(cross(fw,pit<89?fw0*cos(pit*D2)+T*sin(pit*D2):T)),up=cross(rt,fw);
  double cx=W*(.5+shx),cy=H/2.;auto pr=[&](V3 q,double&x,double&y,double&z){V3 d=q-pos;z=dot(d,fw);if(z<=1e-6)return false;x=cx+f*dot(d,rt)/z;y=cy-f*dot(d,up)/z;return true;};
  int nt=omp_get_max_threads();std::vector<VF>A(nt,VF(W*H*2,0.f));double pl=dot(pos,pos);double pn=sqrt(pl);
  // light of the people: value is people per square km of ground, so brightness does not depend on zoom
#pragma omp parallel for schedule(dynamic,8)
  for(size_t i=0;i<nb;i++){double z;{V3 d=bc[i]-pos;z=dot(d,fw);double r=br[i];if(z<-r)continue;double k=r*1.3+z*.02;if(fabs(dot(d,rt))-k>z*(W/2+fabs(shx)*W)/f||fabs(dot(d,up))-k>z*H/2/f)continue;if(dot(bc[i],pos)/R<R-r*pn/R*1.0-1)continue;}
   float*B0=A[omp_get_thread_num()].data();size_t e=std::min(N,(i+1)*B);
   for(size_t j=i*B;j<e;j++){V3 q=X[j];double cs=dot(q,pos);if(cs<R*1.0005&&Wd>200)continue;V3 d=q*R-pos;double z=dot(d,fw);if(z<=0)continue;double iz=f/z;double x=cx+dot(d,rt)*iz-.5,y=cy-dot(d,up)*iz-.5;if(x<-12||y<-12||x>W+12||y>H+12)continue;
    double sl=1;if(Wd>800){sl=(cs-R)/sqrt(dot(d,d));sl=std::min(1.,sl*4);}   // fade at the limb
    float p=P[j];double spc=p<1.5f?.00055:(Dp[j]&&p<27&&Wd<300?.06:.42);double s=std::max(.62*W/1920+.12,std::min(9.*W/1920,spc*iz));if(Wd<4)s=std::max(s,std::min(1.9,1.0*pow(4/Wd,.35))*W/1920);
    float E=p*iz*iz*sl;float aa=al[Dp[j]];
    if(s<.75){int i0=floor(x),j0=floor(y);float u=x-i0,v=y-j0;for(int m=0;m<2;m++)for(int n=0;n<2;n++){int xx=i0+n,yy=j0+m;if(xx<0||yy<0||xx>=W||yy>=H)continue;float w=(n?u:1-u)*(m?v:1-v)*E;B0[(yy*W+xx)*2]+=w*aa;B0[(yy*W+xx)*2+1]+=w*(1-aa);}}
    else{int r=ceil(s*3.6);int i0=lround(x),j0=lround(y);float g=E/(2*M_PI*s*s),k=-.5/(s*s);for(int yy=std::max(0,j0-r);yy<=std::min(H-1,j0+r);yy++)for(int xx=std::max(0,i0-r);xx<=std::min(W-1,i0+r);xx++){float w=g*expf(k*((xx-x)*(xx-x)+(yy-y)*(yy-y)));B0[(yy*W+xx)*2]+=w*aa;B0[(yy*W+xx)*2+1]+=w*(1-aa);}}}}
  VF I(W*H*3);float eref=std::min(2.2e5,5200*pow(std::max(1.,400/Wd),.82));double flat=1-sst(12,60,Wd);
#pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float e0=0,e1=0;for(int t=0;t<nt;t++){e0+=A[t][(y*W+x)*2];e1+=A[t][(y*W+x)*2+1];}
   V3 d=norm(fw+rt*((x+.5-cx)/f)+up*(-(y+.5-cy)/f));double b=dot(d,pos),q=b*b-(pl-R*R);float c0=0,c1=0,c2=0;
   if(q>0&&b<0){double s=-b-sqrt(q);V3 g=(pos+d*s)*(1/R);double lat=asin(std::clamp(g.z,-1.,1.))/D2,lon=atan2(g.y,g.x)/D2;double px=s/f*1.0;float m=L1.in(lon,lat)&&px<3?L1.at(lon,lat):L2.in(lon,lat)&&px<3?L2.at(lon,lat):L0.at(lon,lat);
    float cty=0;if(flat>0&&L3.in(lon,lat)){float k=L4.in(lon,lat)?L4.at(lon,lat):L3.at(lon,lat);double e=std::min(std::min(lon-28.90,29.16-lon),std::min(lat-40.93,41.12-lat))/.02;float w=flat*std::min(1.,e);m=m*(1-w)+w*std::min(.78f,k*2.f*.78f);cty=w*std::max(0.f,(k-.5f)*2.f);}
    if(flat>0&&L6.in(lon,lat)){float k=L5.in(lon,lat)?L5.at(lon,lat):L6.at(lon,lat);double e=std::min(std::min(lon-12.30,12.62-lon),std::min(lat-41.80,42.01-lat))/.02;float w=flat*std::min(1.,e);m=m*(1-w)+w*std::min(.78f,k*2.f*.78f);cty=w*std::max(0.f,(k-.5f)*2.f);}
    float land=std::min(1.f,m/.78f),bor=std::max(0.f,(m-.79f)/.21f)*land;float h=TP.at(lon,lat),hx=TP.at(lon-.12,lat+.1),sh=1+7*(h-hx);sh=std::clamp(sh,.3f,2.f);sh=1+(sh-1)*(1-flat);h*=1-flat;bor*=1-flat;double mu=-dot(d,g);
    float l=.0095f*land*(.55f+.45f*sh+1.6f*h)*(.45f+.55f*mu);c0=.0022f+l*.9f+.012f*bor;c1=.0038f+l*1.15f+.015f*bor;c2=.0085f+l*1.9f+.024f*bor;c0+=.011f*cty;c1+=.014f*cty;c2+=.021f*cty;float rim=powf(1-std::max(0.,mu),4.f);c0+=.018f*rim;c1+=.045f*rim;c2+=.12f*rim;}
   else{double cl=sqrt(std::max(0.,pl-b*b))/R;if(b<0){float at=exp(-(cl-1)*60)*.9;c0+=.02f*at;c1+=.05f*at;c2+=.14f*at;}
    // faint stars
    double sx=d.x*900,sy=d.y*900,sz=d.z*900;uint32_t k=hsh((int)floor(sx)*73856093u^(int)floor(sy)*19349663u^(int)floor(sz)*83492791u);if(k%2600==0){float v=.05f+.35f*powf(rnd(k),5.f);c0+=v;c1+=v;c2+=v*1.1f;}}
   auto cur=[&](float e){return powf(e/eref,.62f);};float v=cur(e0),w=cur(e1)*deadk;v=std::min(v,6.f);w=std::min(w,3.f);
   I[(y*W+x)*3]=c0+v*1.00f+w*.055f;I[(y*W+x)*3+1]=c1+v*.60f+w*.085f;I[(y*W+x)*3+2]=c2+v*.22f+w*.17f;}
  auto dab=[&](double x,double y,double s,float r,float g,float b){int k=ceil(s*3.2);for(int yy=std::max(0,(int)y-k);yy<=std::min(H-1,(int)y+k);yy++)for(int xx=std::max(0,(int)x-k);xx<=std::min(W-1,(int)x+k);xx++){float w=exp(-.5*((xx+.5-x)*(xx+.5-x)+(yy+.5-y)*(yy+.5-y))/(s*s));float*o=&I[(yy*W+xx)*3];o[0]+=r*w;o[1]+=g*w;o[2]+=b*w;}};
  for(auto&l:ln)if(l.al>0){double s=1.25*W/1920,lx=-1e9,ly=0;int n=6000;double acc=0;bool h0=false;for(int i=0;i<=n;i++){double u=l.a+(l.b-l.a)*i/n;V3 g=l.ax==0?uv(l.v,u):uv(u,l.v);double x,y,z;if(dot(g,pos)<R||!pr(g*(R*1.0003),x,y,z)){h0=false;continue;}if(h0){double L=hypot(x-lx,y-ly);if((x>-50&&x<W+50&&y>-50&&y<H+50)||(lx>-50&&lx<W+50&&ly>-50&&ly<H+50)){int m=std::min(4000,(int)ceil(L/s));acc+=L;if(acc<s*.8&&i<n)continue;acc=0;m=std::max(1,(int)ceil(L/s));for(int k=1;k<=m;k++){double w=double(k)/m;double X_=lx+(x-lx)*w,Y_=ly+(y-ly)*w;if(X_>-9&&X_<W+9&&Y_>-9&&Y_<H+9)dab(X_,Y_,s,.55*l.al*.42,1.05*l.al*.42,1.5*l.al*.42);}}}lx=x;ly=y;h0=true;}}
  for(auto&q:sp)if(q.b>0){double x,y,z;V3 g=uv(q.lo,q.la);if(dot(g,pos)<R)continue;pr(g*R,x,y,z);dab(x,y,q.r*W/1920,q.b,q.b*.66,q.b*.30);}
  glow(I,W,H,.35f,.22f);put(I,W,H,ex,seed);}
}
