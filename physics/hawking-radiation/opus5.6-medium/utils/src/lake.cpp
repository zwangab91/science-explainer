// Lake / tanks renderer. Units: hole edge radius = 1.
#include <cmath>
#include <cstring>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <algorithm>
typedef float f; using std::min; using std::max;
struct V{f x,y,z;}; static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};} static inline V operator*(V a,f k){return{a.x*k,a.y*k,a.z*k};}
static inline f dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline V nrm(V a){return a*(1/std::sqrt(dot(a,a)+1e-20f));} static inline V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static const uint8_t*SK;static int SW,SH;static f LIN[256];
static const f*TN;static int TNn;        // tile: (slope x, slope y, height) 
static const f*NO;static int NOn;        // static foam noise tile
struct P{int W,H,NR,NT; f cx,cy,cz,tx,ty,tz,fov,t; f open,amb,ambE,rg,rb,ring,sky,foam,haze,dusk,far; int nl; f skrot,flow,rip,rh,seed;};
static inline f smooth(f a,f b,f x){f t=(x-a)/(b-a);t=t<0?0:t>1?1:t;return t*t*(3-2*t);}
// linear-light mip pyramid of the sky, so rough reflections blur stars smoothly
static std::vector<std::vector<f>> MP;static std::vector<int> MW,MH;
static void mips(){MP.clear();MW.clear();MH.clear();const int w=SW/2,h=SH/2;std::vector<f>m((size_t)w*h*3);for(int y=0;y<h;y++)for(int x=0;x<w;x++)for(int k=0;k<3;k++)m[((size_t)y*w+x)*3+k]=.25f*(LIN[SK[((size_t)2*y*SW+2*x)*3+k]]+LIN[SK[((size_t)2*y*SW+2*x+1)*3+k]]+LIN[SK[((size_t)(2*y+1)*SW+2*x)*3+k]]+LIN[SK[((size_t)(2*y+1)*SW+2*x+1)*3+k]]);
  MP.push_back(m);MW.push_back(w);MH.push_back(h);for(int l=1;l<7;l++){int W=MW[l-1],w2=W/2,h2=MH[l-1]/2;std::vector<f>q((size_t)w2*h2*3);const auto&s=MP[l-1];for(int y=0;y<h2;y++)for(int x=0;x<w2;x++)for(int k=0;k<3;k++)q[((size_t)y*w2+x)*3+k]=.25f*(s[((size_t)2*y*W+2*x)*3+k]+s[((size_t)2*y*W+2*x+1)*3+k]+s[((size_t)(2*y+1)*W+2*x)*3+k]+s[((size_t)(2*y+1)*W+2*x+1)*3+k]);MP.push_back(q);MW.push_back(w2);MH.push_back(h2);}}
static void mip1(int l,f u,f v,f w,f*c){f s=1.f/(2<<l);f x=(u+.5f)*s-.5f,y=(v+.5f)*s-.5f;int W=MW[l],H=MH[l],xi=(int)std::floor(x),yi=(int)std::floor(y);f fx=x-xi,fy=y-yi;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);for(int j=0;j<2;j++)for(int i=0;i<2;i++){int X=((xi+i)%W+W)%W,Y=min(H-1,max(0,yi+j));f g=w*(i?fx:1-fx)*(j?fy:1-fy);const f*t=&MP[l][((size_t)Y*W+X)*3];for(int k=0;k<3;k++)c[k]+=g*t[k];}}
static void skmip(f u,f v,f b,f*c){f l=std::log2(max(b,2.f))-1;l=min(l,5.99f);int i=(int)l;f q=l-i;mip1(i,u,v,1-q,c);mip1(i+1,u,v,q,c);}
extern "C" void lk_init(const uint8_t*s,int w,int h,const f*n,int nn){SK=s;SW=w;SH=h;NO=n;NOn=nn;for(int i=0;i<256;i++)LIN[i]=std::pow(i/255.f,2.2f);mips();}
static f RID[2048];static bool rid=false;
static void ridge(){unsigned s=7;auto r=[&]{s=s*1664525u+1013904223u;return ((s>>8)&0xffff)/65535.f;};
  for(int i=0;i<2048;i++)RID[i]=0; for(int o=0;o<8;o++){int n=6<<o;std::vector<f>v(n);for(auto&q:v)q=r();f a=.030f*std::pow(.60f,o);for(int i=0;i<2048;i++){f x=i*n/2048.f;int k=x;f t=x-k;t=t*t*(3-2*t);RID[i]+=a*(v[k%n]*(1-t)+v[(k+1)%n]*t);}} rid=true;}
static V env(V d,const P&p,f blur){ // sky radiance
  f lon=std::atan2(d.y,d.x);f el=std::asin(max(-1.f,min(1.f,d.z)));
  f q=(lon/6.2831853f+1)*2048;int qi=(int)q;f rq=q-qi;f rh=RID[qi&2047]*(1-rq)+RID[(qi+1)&2047]*rq;
  // tilt galaxy
  f a=p.skrot,ca=std::cos(a),sa=std::sin(a);V g={d.x,d.y*ca-d.z*sa,d.y*sa+d.z*ca};f b=1.05f,cb=std::cos(b),sb=std::sin(b);g={g.x*cb-g.z*sb,g.y,g.x*sb+g.z*cb};
  f u=(.5f-std::atan2(g.y,g.x)/6.2831853f)*SW-.5f,v=(.5f-std::asin(max(-1.f,min(1.f,g.z)))/3.14159265f)*SH-.5f;
  f c[3]={0,0,0};
  int st=blur>1?(int)min(blur,24.f):0; if(st<1){int ui=(int)std::floor(u),vi=(int)std::floor(v);f fu=u-ui,fv=v-vi;for(int j=0;j<2;j++)for(int i=0;i<2;i++){int X=((ui+i)%SW+SW)%SW,Y=min(SH-1,max(0,vi+j));f w=(i?fu:1-fu)*(j?fv:1-fv);const uint8_t*s=SK+3*((size_t)Y*SW+X);for(int k=0;k<3;k++)c[k]+=w*LIN[s[k]];}}
  else skmip(u,v,min(blur,24.f)*1.6f,c);
  f h=std::exp(-max(el,0.f)*7.f),h2=std::exp(-max(el,0.f)*2.2f);f ex=smooth(0.f,.25f,el)*.85f+.15f;
  f w=.5f+.5f*std::cos(lon-1.9f);
  V o={c[0]*2.0f*p.sky*ex+p.dusk*(.020f*h*(.3f+w)+.0025f*h2),c[1]*2.0f*p.sky*ex+p.dusk*(.026f*h*(.5f+.5f*w)+.006f*h2),c[2]*2.2f*p.sky*ex+p.dusk*(.045f*h+.016f*h2)};
  f m=smooth(rh-.0015f-blur*.0006f,rh+.0015f+blur*.0006f,el);V mt={.0012f*p.dusk,.0022f*p.dusk,.0042f*p.dusk};return o*m+mt*(1-m);}
static const f EPS=.02f;static f Q0,Q1;
static inline f r2q(f r){f d=r-1;return d>0?std::log(1+d/EPS):-std::log(1-d/EPS);}
static const f*HT,*EG;static std::vector<f>HR,HTH;static int NR,NT;
extern "C" void lk_range(f a,f b){Q0=r2q(a);Q1=r2q(b);}
static inline f samp(const f*T,f q,f th){f y=(q-Q0)/(Q1-Q0)*(NR-1);if(y<0)y=0;if(y>NR-1.001f)y=NR-1.001f;f x=(th/6.2831853f+1)*NT;int yi=y,xi=x;f fy=y-yi,fx=x-xi;int x0=xi%NT,x1=(xi+1)%NT;return (T[yi*NT+x0]*(1-fx)+T[yi*NT+x1]*fx)*(1-fy)+(T[(yi+1)*NT+x0]*(1-fx)+T[(yi+1)*NT+x1]*fx)*fy;}
static inline void tile(const f*T,int n,int nc,f x,f y,f*o){x-=std::floor(x);y-=std::floor(y);x*=n;y*=n;int xi=x,yi=y;f fx=x-xi,fy=y-yi;int x0=xi%n,x1=(xi+1)%n,y0=yi%n,y1=(yi+1)%n;for(int k=0;k<nc;k++)o[k]=(T[(y0*n+x0)*nc+k]*(1-fx)+T[(y0*n+x1)*nc+k]*fx)*(1-fy)+(T[(y1*n+x0)*nc+k]*(1-fx)+T[(y1*n+x1)*nc+k]*fx)*fy;}
static inline f base(f r,f op,f rh){r/=rh;return -.42f*op*rh/(r*r+1e-3f);} 
extern "C" void lake(const P*pp,const f*H_,const f*EG_,const f*tn,int tnn,const f*lan,f*out){
  const P&p=*pp;if(!rid)ridge();NR=p.NR;NT=p.NT;HT=H_;EG=EG_;TN=tn;TNn=tnn;
  V C={p.cx,p.cy,p.cz},F=nrm(V{p.tx,p.ty,p.tz}-C),R=nrm(cross(F,{0,0,1})),U=cross(R,F);f k=std::tan(p.fov/2)*2/p.W;
  bool rip=p.rip>0;
  for(int y=0;y<p.H;y++)for(int x=0;x<p.W;x++){f a=(x+.5f-p.W*.5f)*k,b=(p.H*.5f-y-.5f)*k;V d=nrm(F+R*a+U*b);f*o=out+4*((size_t)y*p.W+x);V col;
    if(d.z>-1e-4f){col=env(d,p,0);}else{
      f t=max(0.f,(.02f-C.z)/d.z);f rr;V q=C+d*t;bool hit=true;f tp=t;
      if(p.open>0){for(int i=0;i<70;i++){q=C+d*t;rr=std::sqrt(q.x*q.x+q.y*q.y);f e=q.z-base(rr,p.open,p.rh);if(e<.0015f*(1+t*.02f))break;tp=t;f r1=max(rr/p.rh,.2f);f sl=.84f*p.open/(r1*r1*r1);f st=e/std::sqrt(1+sl*sl)*.92f;/*approach may steepen*/st=min(st,.12f+.35f*rr);t+=max(st,.0012f);if(q.z<-7){break;}}}
      else{t=-C.z/d.z;q=C+d*t;}
      rr=std::sqrt(q.x*q.x+q.y*q.y);f th=std::atan2(q.y,q.x);f fp=t*k/max(.02f,-d.z); // footprint
      f r1=max(rr/p.rh,.05f);f sl=.84f*p.open/(r1*r1*r1);f ct=q.x/max(rr,1e-4f),stt=q.y/max(rr,1e-4f);
      f sx=sl*ct,sy=sl*stt;f eg=0,eb=0,hh=0;
      if(rip&&rr<p.far){f rq=r1;if(p.rh<.999f)rq=r1*std::pow(p.rh,smooth(1.f,16.f,r1));f qq=r2q(rq);f h0=samp(HT,qq,th);f dr=.012f*(1+.25f*std::fabs(rq-1)*10)*.5f+fp*.5f;f hp=samp(HT,r2q(rq+dr),th),hm=samp(HT,r2q(max(.12f,rq-dr)),th);f dth=.006f+fp*.5f/max(rr,.1f);f hq=samp(HT,qq,th+dth),hn=samp(HT,qq,th-dth);
        f gr=(hp-hm)/(2*dr),gt=(hq-hn)/(2*dth*max(rr,.1f));sx+=(gr*ct-gt*stt)*p.rip;sy+=(gr*stt+gt*ct)*p.rip;hh=h0;eg=samp(EG,qq,th);}
      // advected frame for ambient ripples & foam (free-fall flow r^{3/2} law)
      f fo=0,ax=0,ay=0,ah=0;{f per=6;for(int j=0;j<2;j++){f ph=p.t/per+.5f*j;f age=(ph-std::floor(ph))*per;f w=1-std::fabs(2*age/per-1);f r0=p.flow>0?std::pow(std::pow(r1,1.5f)+1.5f*age*p.flow,2.f/3)*p.rh:rr;f px=r0*ct+17.3f*std::floor(ph)+j*5.1f,py=r0*stt+9.1f*std::floor(ph);
          if(p.flow<=0){if(j)break;w=1;px=q.x;py=q.y;}
          f v[3];f at1=1/(1+(fp/.10f)*(fp/.10f)),at2=1/(1+(fp/.03f)*(fp/.03f));
          tile(TN,TNn,3,px/7.3f,py/7.3f,v);ax+=w*v[0]*at1;ay+=w*v[1]*at1;ah+=w*v[2]*at1;tile(TN,TNn,3,py/2.1f+.3f,px/2.1f,v);ax+=.55f*w*v[1]*at2;ay+=.55f*w*v[0]*at2;ah+=.4f*w*v[2]*at2;
          if(p.foam>0){f n1,n2;tile(NO,NOn,1,px/7.f,py/7.f,&n1);tile(NO,NOn,1,px/1.7f+.4f,py/1.7f,&n2);f n3;tile(NO,NOn,1,py/.8f,px/.8f,&n3);f g=n1*.42f+n2*.30f+n3*.28f*(1/(1+fp*fp*400));fo+=w*g;}}}
      sx+=ax*p.amb;sy+=ay*p.amb;
      V N=nrm({-sx,-sy,1});f cs=-dot(d,N);if(cs<0){cs=0.02f;}V rf=d+N*(2*cs);if(rf.z<.004f)rf.z=.004f+.3f*std::fabs(rf.z);rf=nrm(rf);
      f Fr=.03f+.97f*std::pow(1-cs,5.f);V e=env(rf,p,1+fp*30+t*.10f);
      f deepz=q.z;f sh=std::exp(1.15f*(deepz+.42f*p.open*p.rh)/p.rh);if(sh>1)sh=1;f in=1-smooth(.62f,1.02f,r1)*1.f;f dk=1;if(p.open>0)dk=sh*(1-.55f*in*p.open);
      V deep={.0016f,.0075f,.0125f};deep=deep*(.6f+p.dusk*.8f);
      col=e*(Fr*1.5f*dk)+deep*((1-Fr)*dk*(1+4*max(0.f,ah*p.amb)));
      // luminous field
      f be=p.ambE*std::pow(max(0.f,ah),1.6f)*dk;col=col+V{.10f,.42f,.75f}*be;
      {f md=.74f+.26f*min(2.0f,std::pow(max(0.f,.6f+.5f*ah),2.f));eg*=md;}if(eg>0)col=col+V{1.0f,.62f,.24f}*(eg*p.rg);else if(eg<0)col=col+V{.13f,.36f,1.0f}*(-eg*p.rb*max(dk,.25f));
      if(p.foam>0){f w=std::pow(smooth(.50f,.92f,fo),1.6f)*p.foam*(.25f+.75f/(1+rr*rr*.05f))*dk;col=col+V{.05f,.085f,.11f}*w;}
      if(p.ring>0){f dd=(rr-p.rh)/max(.013f*p.rh,fp*.8f);col=col+V{1.0f,.80f,.55f}*(p.ring*std::exp(-dd*dd)*min(1.f,.013f*p.rh/max(fp*.8f,1e-5f)*1.3f));}
      for(int i=0;i<p.nl;i++){const f*l=lan+5*i;f dx=q.x-l[0],dy=q.y-l[1],dz=q.z-l[2]-.12f;f dd=dx*dx+dy*dy+dz*dz;V hv=nrm(V{-dx,-dy,-dz}-d);f sp=std::pow(max(0.f,dot(hv,N)),90.f);col=col+V{1.f,.50f,.16f}*(l[3]*(.0035f/(dd+.02f)+.05f*sp/(dd+.05f)));}
      f hz=1-std::exp(-t*p.haze);P p0=p;p0.sky=0;V hc=env({d.x,d.y,.035f},p0,8);col=col*(1-hz)+hc*hz;}
    o[0]=col.x;o[1]=col.y;o[2]=col.z;o[3]=1;}
  for(int i=0;i<p.nl;i++){const f*l=lan+5*i;V q=V{l[0],l[1],l[2]+.10f*l[4]}-C;f z=dot(q,F);if(z<.2f)continue;f X=dot(q,R)/z/k+p.W*.5f,Y=p.H*.5f-dot(q,U)/z/k;f s=.055f*l[4]/z/k;if(s<.7f)s=.7f;int B=(int)(s*4)+2;
    for(int yy=max(0,(int)Y-B);yy<min(p.H,(int)Y+B);yy++)for(int xx=max(0,(int)X-B);xx<min(p.W,(int)X+B);xx++){f u=(xx+.5f-X)/s,v=(yy+.5f-Y)/(s*1.25f);f e=1/(1+std::exp((std::max(std::fabs(u)*(1+.12f*v),std::fabs(v))-1)*min(14.f,s*2)));f g=(.75f+.45f*v-.25f*u*u)*e*l[3];f h=.05f*std::exp(-(u*u+v*v)*.25f)*l[3];f*o=out+4*((size_t)yy*p.W+xx);o[0]=o[0]*(1-e*min(1.f,l[3]))+2.6f*g+h;o[1]=o[1]*(1-e*min(1.f,l[3]))+1.25f*g+.45f*h;o[2]=o[2]*(1-e*min(1.f,l[3]))+.40f*g+.12f*h;}}
}
// ---- water-tank observatory under the sky: hexagonally packed steel cylinders with domed lids
static f sdt(V q,int&id){f sx=9.7f,sy=8.4f;f best=6;int j0=(int)std::floor(q.y/sy+.5f);for(int j=j0-1;j<=j0+1;j++){f off=(j&1)?sx*.5f:0;int i0=(int)std::floor((q.x-off)/sx+.5f);for(int i=i0-1;i<=i0+1;i++){if(i<-11||i>11||j<0||j>13)continue;f dx=q.x-off-i*sx,dy=q.y-j*sy;f r=std::sqrt(dx*dx+dy*dy);f top=4.4f+.9f*(1-min(1.f,r*r/13.3f));f a=r-3.65f,b=(q.z-top)*.9f;f dd=min(max(a,b),0.f)+std::sqrt(max(a,0.f)*max(a,0.f)+max(b,0.f)*max(b,0.f));if(dd<best){best=dd;id=(j*64+i+32);}}}return best;}
extern "C" void tanks(const P*pp,const f*fl,f*out){const P&p=*pp;P p0=p;p0.sky=0;if(!rid)ridge();V C={p.cx,p.cy,p.cz},F=nrm(V{p.tx,p.ty,p.tz}-C),R=nrm(cross(F,{0,0,1})),U=cross(R,F);f k=std::tan(p.fov/2)*2/p.W;
  for(int y=0;y<p.H;y++)for(int x=0;x<p.W;x++){V acc={0,0,0};for(int s=0;s<2;s++){f a=(x+.25f+.5f*s-p.W*.5f)*k,b=(p.H*.5f-y-.25f-.5f*s)*k;V d=nrm(F+R*a+U*b);V col;f t=.1f;int id=0;bool hit=false;f tg=d.z<0?-C.z/d.z:1e9f;
    if(d.z<.15f)for(int i=0;i<110&&t<min(tg,260.f);i++){f e=sdt(C+d*t,id);if(e<.004f+t*k*.5f){hit=true;break;}t+=e;}
    if(!hit&&tg>1e8f){col=env(d,p,0);}
    else{V q,N;f alb;if(hit){q=C+d*t;int z;f h=.02f;N=nrm({sdt(q+V{h,0,0},z)-sdt(q-V{h,0,0},z),sdt(q+V{0,h,0},z)-sdt(q-V{0,h,0},z),sdt(q+V{0,0,h},z)-sdt(q-V{0,0,h},z)});alb=N.z>.5f?.17f:.30f;if(N.z<.5f){f rib=std::sin(q.z*2*3.1416f/.6f);N.z+=.12f*rib;N=nrm(N);}}
      else{t=tg;q=C+d*t;N={0,0,1};alb=.10f;f n;tile(NO,NOn,1,q.x/11,q.y/11,&n);f n2;tile(NO,NOn,1,q.x/2.3f,q.y/2.3f,&n2);alb*=.4f+.8f*n+.5f*n2;}
      f oc=1;{int z;f e1=sdt(q+N*.6f,z),e2=sdt(q+N*2.f,z);oc=min(1.f,.25f+.45f*min(1.f,e1/.6f)+.3f*min(1.f,e2/2.f));}
      V amb=V{.010f,.015f,.026f}*(1.1f+.9f*N.z);f moon=max(0.f,dot(N,nrm({-.75f,-.35f,.5f})));if(moon>0){f tt=.15f;f shd=1;int z;V L=nrm({-.75f,-.35f,.5f});for(int i=0;i<24&&tt<30;i++){f e=sdt(q+N*.03f+L*tt,z);if(e<.01f){shd=0;break;}shd=min(shd,9*e/tt);tt+=max(e,.05f);}moon*=shd;}
      col=(amb*oc+V{.050f,.064f,.088f}*moon)*(alb*2.0f);
      if(hit&&N.z<.6f){V rf=d-N*(2*dot(d,N));rf.z=std::fabs(rf.z)+.02f;V e=env(nrm(rf),p,10);col=col+e*(.25f*oc);}
      if(hit&&fl)col=col+V{.15f,.45f,1.f}*fl[id%1024]*(N.z>.5f?1.f:.12f);
      f hz=1-std::exp(-t*p.haze);col=col*(1-hz)+env({d.x,d.y,.05f},p0,8)*hz;}
    acc=acc+col*.5f;}f*o=out+4*((size_t)y*p.W+x);o[0]=acc.x;o[1]=acc.y;o[2]=acc.z;o[3]=1;}}
