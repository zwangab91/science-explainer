// Two photoreal plates: a doughnut on the Moon, and a field of radio dishes. usage: sdf scene t0 t1 fps W H spp out.rgb
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;typedef float F;
struct V{F x,y,z;V(F a=0,F b=0,F c=0):x(a),y(b),z(c){}V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};}V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};}V operator*(F k)const{return{x*k,y*k,z*k};}V operator*(V b)const{return{x*b.x,y*b.y,z*b.z};}};
static inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}static inline F len(V a){return sqrtf(dot(a,a));}static inline V nrm(V a){return a*(1/len(a));}
static inline F cl(F x,F a=0,F b=1){return x<a?a:x>b?b:x;}static inline F ss(F a,F b,F x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}static inline F mix(F a,F b,F t){return a+(b-a)*t;}static inline V mix(V a,V b,F t){return a+(b-a)*t;}
static inline unsigned hs(unsigned x){x=(x^61)^(x>>16);x*=9;x^=x>>4;x*=0x27d4eb2d;return x^(x>>15);}static inline F h2(int x,int y,int s=0){return (hs(x*73856093u^y*19349663u^s*83492791u)&0xffffff)/16777216.f;}
static F vn(F x,F y,int s){int i=floorf(x),j=floorf(y);F a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return mix(mix(h2(i,j,s),h2(i+1,j,s),a),mix(h2(i,j+1,s),h2(i+1,j+1,s),a),b)*2-1;}
static F fbm(F x,F y,int o,int s){F a=.5,r=0;for(int i=0;i<o;i++){r+=a*vn(x,y,s+i);F t=x*1.6f-y*1.2f;y=x*1.2f+y*1.6f;x=t+3.1f;a*=.5f;}return r;}
static F crat(F x,F y,F sc,F dens,int s){x/=sc;y/=sc;int i=floorf(x),j=floorf(y);F h=0;for(int b=-1;b<=1;b++)for(int a=-1;a<=1;a++){int I=i+a,J=j+b;if(h2(I,J,s)>dens)continue;F cx=I+h2(I,J,s+1),cy=J+h2(I,J,s+2),r=.12f+.3f*h2(I,J,s+3)*h2(I,J,s+4);F d=sqrtf((x-cx)*(x-cx)+(y-cy)*(y-cy))/r;if(d<1.9f){F q=d<1?(d*d*1.0f-1)*.32f+.10f:.10f*(1-ss(1,1.9f,d))*1.f;h+=q*r;}}return h*sc;}
static int SC;static F T;
static F gnd0(F x,F y,int det){ if(SC==0){F d=sqrtf(x*x+y*y);F k=ss(.05f,.5f,d);F h=crat(x,y,.55f,.6f,10)*.8f*k+crat(x+9,y,2.6f,.55f,20)*.9f*ss(.4f,2.5f,d)+crat(x+50,y+30,17,.5f,30)*ss(6,20,d)+fbm(x*.02f,y*.02f,3,5)*9*ss(20,200,d);
    if(det)h+=fbm(x*9,y*9,det,40)*.0085f+(d<4?fbm(x*70,y*70,3,60)*.0011f:0)+crat(x,y,.09f,.4f,70)*.42f*ss(.045f,.09f,d);return h;}
  F d=sqrtf(x*x+y*y);return fbm(x*.05f,y*.05f,det?6:3,3)*.8f+ss(150,900,d)*(fbm(x*.0022f+4,y*.0022f,det?7:4,9)*260+90)*ss(-.2f,.6f,.5f);}
#define GN 1536
#define GL 7
static vector<float> GR[GL];static F GX[GL];
static void bake(){char fn[64];for(int l=0;l<GL;l++){GX[l]=(SC?18.f:.30f)*powf(SC?3.2f:3.4f,l);GR[l].resize(GN*GN);sprintf(fn,"cache/g%d_%d.bin",SC,l);FILE*f=fopen(fn,"rb");if(f&&fread(GR[l].data(),4,GN*GN,f)==GN*GN){fclose(f);continue;}
  for(int j=0;j<GN;j++)for(int i=0;i<GN;i++)GR[l][j*GN+i]=gnd0(((i+.5f)/GN*2-1)*GX[l],((j+.5f)/GN*2-1)*GX[l],SC?6:l<3?5:3);f=fopen(fn,"wb");fwrite(GR[l].data(),4,GN*GN,f);fclose(f);}}
static inline F g1(int l,F x,F y){F u=(x/GX[l]*.5f+.5f)*GN-.5f,v=(y/GX[l]*.5f+.5f)*GN-.5f;u=cl(u,0,GN-1.01f);v=cl(v,0,GN-1.01f);int i=u,j=v;F a=u-i,b=v-j;const float*p=&GR[l][j*GN+i];return (p[0]*(1-a)+p[1]*a)*(1-b)+(p[GN]*(1-a)+p[GN+1]*a)*b;}
static inline F gnd(F x,F y,int=0){F d=max(fabsf(x),fabsf(y));int l=0;while(l<GL-1&&d>GX[l]*.95f)l++;F k=l<GL-1?ss(.7f,.95f,d/GX[l]):0;F h=g1(l,x,y);return k>0?mix(h,g1(l+1,x,y),k):h;}
static inline F tex_(F x,F y){F d=max(fabsf(x),fabsf(y));int l=0;while(l<GL-1&&d>GX[l]*.95f)l++;return GX[l]*2/GN;}
static const F Rr=.029f,rr_=.0155f; static F gz0;
struct H{F t;int m;};
static F dough(V p,int&m){p.z-=gz0+rr_*.93f;F q=sqrtf(p.x*p.x+p.y*p.y);F a=atan2f(p.y,p.x);F r=rr_*(1+.02f*sinf(a*3+1)+.015f*sinf(a*5));F dx=q-Rr,dz=p.z*1.08f;F l=sqrtf(dx*dx+dz*dz);F d=l-r;m=1;
  F edge=.0005f+.0026f*sinf(a*7)+.0016f*sinf(a*12+2)+.001f*sinf(a*19);F ic=l-r-.0013f*ss(edge-.0012f,edge+.0016f,p.z);if(p.z>edge-.0012f&&ic<d){d=ic;if(p.z>edge)m=2;}
  if(p.z>.004f&&d<.004f){ // sprinkles on (angle, tube angle) cells
    F b=atan2f(dz,dx);F u=a*8.5f,v=b*5.f;int i=floorf(u),j=floorf(v);for(int e=-1;e<=1;e++)for(int f=-1;f<=1;f++){int I=i+e,J=j+f;int I2=((I%53)+53)%53;if(h2(I2,J,5)>.62f)continue;F ca=(I+.2f+.6f*h2(I2,J,6))/8.5f,cb=(J+.2f+.6f*h2(I2,J,7))/5.f;if(cb<.45f||cb>2.7f)continue;F R2=Rr+(r+.0016f)*cosf(cb);V c(R2*cosf(ca),R2*sinf(ca),(r+.0016f)*sinf(cb)/1.08f);F th=6.28f*h2(I2,J,8);V ta(-sinf(ca),cosf(ca),0),tb(-sinf(cb)*cosf(ca),-sinf(cb)*sinf(ca),cosf(cb));V ax=ta*cosf(th)+tb*sinf(th);V w=p-c;F s=cl(dot(w,ax),-.0021f,.0021f);F k=len(w-ax*s)-.00072f;if(k<d){d=k;m=10+(hs(I2*31+J)%5);}}}
  return d;}
static F EL,AZ; // dish pointing
static F box(V p,V b){V q(fabsf(p.x)-b.x,fabsf(p.y)-b.y,fabsf(p.z)-b.z);return len(V(max(q.x,0.f),max(q.y,0.f),max(q.z,0.f)))+min(max(q.x,max(q.y,q.z)),0.f);}
static F cap(V p,V a,V b,F r){V pa=p-a,ba=b-a;return len(pa-ba*cl(dot(pa,ba)/dot(ba,ba)))-r;}
static const V DP[7]={{0,0,0},{-17,24,0},{21,30,0},{-46,55,0},{48,62,0},{4,78,0},{-20,120,0}};
static F dishsdf(V p,int&m){ // 12 m dish, z up, base on ground
  F c=cosf(AZ),s=sinf(AZ);V q(c*p.x+s*p.y,-s*p.x+c*p.y,p.z);m=20;F rb=sqrtf(q.x*q.x+q.y*q.y);
  F d=max(rb-(2.1f-.12f*q.z),fabsf(q.z-1.6f)-1.6f);d=max(d,-q.z-1);F y=min(box(V(fabsf(q.x)-2.3f,q.y+.3f,q.z-4.9f),V(.35f,1.1f,1.9f)),box(V(q.x,q.y+.3f,q.z-3.4f),V(2.6f,1.3f,.35f)));d=min(d,y-.05f);
  V w=q-V(0,0,6.2f);F ce=cosf(EL),se=sinf(EL);V e(w.x,-w.y*se+w.z*ce,w.y*ce+w.z*se); // e.z along pointing (+y horizon, up)
  F r=sqrtf(e.x*e.x+e.y*e.y);F par=r*r/19.f+.9f;F sh=max(fabsf(e.z-par)*.72f-.05f,r-6.f);if(sh<d){d=sh;m=e.z>par?21:20;}
  F bk=max(max(par-.1f-e.z-1.1f*(1-r/6.3f),e.z-par),r-5.7f)*.7f;if(bk<d){d=bk;m=22;}
  d=min(d,box(e-V(0,0,.0f),V(1.7f,1.2f,.8f))-.05f);F sr=max(fabsf(e.z-5.55f)-.12f,r-.42f);if(sr<d){d=sr;m=20;}
  F a=fabsf(e.x),b=fabsf(e.y);F lg=cap(V(a,b,e.z),V(2.9f,2.9f,1.75f),V(.25f,.25f,5.55f),.055f);if(lg<d){d=lg;m=20;}
  return d;}
static F map(V p,int&m){m=0;if(SC==0){F b=len(p-V(0,0,gz0+.015f))-.055f;if(b>.02f)return b;return dough(p,m);}
  F d=1e9;for(int i=0;i<7;i++){F g=gnd(DP[i].x,DP[i].y,0);V q=p-DP[i]-V(0,0,g-.3f);F b=len(q-V(0,0,5.5f))-9.2f;if(b>1){if(b<d)d=b;continue;}int k;F e=dishsdf(q,k);if(e<d){d=e;m=k;}}return d;}
static H trace(V o,V d,F tm){F t=SC?.05f:.002f;H h={-1,-1};for(int i=0;i<900&&t<tm;i++){V p=o+d*t;F lim=SC?400.f:30.f;F hg=p.z-gnd(p.x,p.y,t<lim?(SC?2:3):0);int m;F ds=map(p,m);F gg=hg*.55f;F s=min(gg,ds*.9f);F e=(SC?.0008f:.00025f)*t+(SC?.002f:.00002f);if(s<e){h.t=t;h.m=ds*.9f<gg?m:0;return h;}t+=max(s,e*.6f);if(i==899&&hg<.02f*t){h.t=t;h.m=0;return h;}if(d.z>0&&p.z>(SC?(t>60?520:16.f):(t>3?12.f:1.5f)))break;}return h;}
static F shad(V p,V l,F tm,F k){F t=SC?.05f:.0004f,r=1;for(int i=0;i<70&&t<tm;i++){V q=p+l*t;int m;F h=min((q.z-gnd(q.x,q.y,SC?0:2))*.7f,map(q,m));if(h<t*.0002f)return 0;if(l.z*t>(SC?14.f:.6f))break;r=min(r,k*h/t);t+=max(h*.8f,SC?.05f:t*.03f+.0003f);}return cl(r);}
static V normal(V p,int m,F t){if(m==0){F e=max((SC?.0015f:.0009f)*t,tex_(p.x,p.y)*.8f);int o=SC?6:5;F a=gnd(p.x+e,p.y,o),b=gnd(p.x-e,p.y,o),c=gnd(p.x,p.y+e,o),d=gnd(p.x,p.y-e,o);return nrm(V((b-a)/(2*e),(d-c)/(2*e),1));}F e=SC?.004f:.00006f;int k;V n;n.x=map(p+V(e,0,0),k)-map(p-V(e,0,0),k);n.y=map(p+V(0,e,0),k)-map(p-V(0,e,0),k);n.z=map(p+V(0,0,e),k)-map(p-V(0,0,e),k);return nrm(n);}
static F ao(V p,V n){F o=0,s=1,e=SC?.35f:.0035f;for(int i=1;i<5;i++){V q=p+n*(e*i);int m;F d=min(map(q,m),q.z-gnd(q.x,q.y,0)+(SC?0:.002f));o+=(e*i-d)*s;s*=.6f;}return cl(1-o/(e*2.6f));}
static vector<unsigned char> TX,NT_;static int TW,TH,NW,NH;
static V tex(const vector<unsigned char>&t,int W,int Hh,F u,F v){u=(u-floorf(u))*W-.5f;v=cl(v)*Hh-.5f;int i=floorf(u),j=floorf(v);F a=u-i,b=v-j;V r;for(int q=0;q<2;q++)for(int p=0;p<2;p++){int x=((i+p)%W+W)%W,y=min(max(j+q,0),Hh-1);const unsigned char*c=&t[3*(size_t)(y*W+x)];F w=(p?a:1-a)*(q?b:1-b);r=r+V(powf(c[0]/255.f,2.2f),powf(c[1]/255.f,2.2f),powf(c[2]/255.f,2.2f))*w;}return r;}
static vector<unsigned char> load(const char*f,int w,int h){vector<unsigned char> v((size_t)w*h*3);FILE*p=fopen(f,"rb");if(fread(v.data(),1,v.size(),p)!=v.size())exit(2);fclose(p);return v;}
static V SUN,EDIR;
static V sky(V d){if(SC==0){F ce=dot(d,EDIR),ar=.0166f;F sn=sqrtf(max(0.f,1-ce*ce));if(ce>0&&sn<ar){V x=nrm(cross(V(0,0,1),EDIR)),y=cross(EDIR,x);F u=dot(d,x)/ar,v=dot(d,y)/ar;F w=sqrtf(max(0.f,1-u*u-v*v));V n=x*u+y*v-EDIR*w;F lt=max(0.f,dot(n,SUN));V l(u,v,w);F la=asinf(cl(v*cosf(.35f)+w*sinf(.35f),-1,1)),lo=atan2f(u,w*cosf(.35f)-v*sinf(.35f));V c=tex(TX,TW,TH,.5f+(lo+.6f)/6.2832f,.5f-la/3.14159f);F rim=powf(1-w,3);return (c*1.5f+V(.10f,.22f,.5f)*(.25f+rim))*(lt*1.6f);}
      F g=expf(-max(0.f,sn-ar)*420);return ce>0?V(.02f,.05f,.12f)*g*.7f:V();}
  F th=.7f+T*.0025f;V a=nrm(V(.25f,-.35f,1));V x=nrm(cross(a,V(1,0,0))),y=cross(a,x);F p=dot(d,x),q=dot(d,y),z=dot(d,a);F lo=atan2f(q,p)+th,la=asinf(cl(z,-1,1));V c=tex(NT_,NW,NH,lo/6.2832f,.5f-la/3.14159f);F hz=expf(-max(d.z,0.f)*7);return c*1.1f*(1-.6f*hz)+V(.020f,.030f,.055f)*(.35f+1.6f*hz)+V(.05f,.028f,.014f)*expf(-max(d.z,0.f)*22);}
static V shade(V o,V d){H h=trace(o,d,SC?4000.f:3000.f);if(h.t<0)return sky(d);V p=o+d*h.t,n=normal(p,h.m,h.t);if(dot(n,d)>0&&h.m)n=n*-1.f;F nl=max(0.f,dot(n,SUN));
  if(SC==0){F s=nl>0?shad(p+n*(h.m?.0002f:.0004f+.0002f*h.t),SUN,h.m||len(p)<1?1.5f:60,h.m?16:14):0;F A=h.m||len(V(p.x,p.y,0))<.2f?ao(p,n):1;V c;
    if(h.m==0){F a=.13f+.03f*fbm(p.x*3,p.y*3,4,90);F md=max(0.f,dot(n,SUN*-1.f+V()));(void)md;F v=max(.05f,-dot(n,d));F ls=nl/(nl+v)*1.5f;c=V(1,.965f,.92f)*(a*(ls*s*2.5f+.05f*A));return c;}
    V al,hv=nrm(SUN-d);F sp=0,wrap=.25f;if(h.m==1){F k=fbm(p.x*300+9,p.z*300+p.y*200,4,3);F band=expf(-powf((p.z-gz0-rr_*.95f)/.0035f,2));al=mix(V(.50f,.23f,.07f),V(.80f,.52f,.24f),band*.8f)*(1+.35f*k);sp=.05f*powf(max(0.f,dot(n,hv)),18);}
    else if(h.m==2){al=V(.88f,.17f,.31f);sp=.55f*powf(max(0.f,dot(n,hv)),110)+.10f*powf(max(0.f,dot(n,hv)),14);}else{static V sc[5]={{.95f,.85f,.2f},{.2f,.65f,.95f},{.95f,.95f,.95f},{.3f,.8f,.4f},{.95f,.45f,.15f}};al=sc[h.m-10];sp=.3f*powf(max(0.f,dot(n,hv)),60);}
    F w=cl((dot(n,SUN)+wrap)/(1+wrap));F b=.5f-.5f*n.z;return al*((nl*s*.8f+w*s*.25f)*1.9f+(.10f+.30f*b)*A*.8f)+V(1,1,1)*(sp*s*2.2f);}
  F A=ao(p,n);F s=nl>0?shad(p+n*.03f,SUN,300,14):0;V al=h.m==0?V(.30f,.21f,.15f)*(1+.5f*fbm(p.x*.6f,p.y*.6f,4,7)):h.m==21?V(.82f,.83f,.85f):h.m==22?V(.42f,.43f,.46f):V(.75f,.75f,.77f);
  V c=al*(V(.80f,.88f,1.1f)*(nl*s*.34f)+V(.030f,.042f,.075f)*(A*(.6f+.4f*n.z))+V(.10f,.055f,.028f)*(A*.35f*max(0.f,n.y*.6f+.2f)));
  if(h.m>=20){V r=d-n*(2*dot(d,n));c=c+sky(r)*(.12f*A)+V(1,1,1)*(.10f*s*powf(max(0.f,dot(n,nrm(SUN-d))),30));}
  F fg=1-expf(-h.t*.00075f);return mix(c,V(.026f,.031f,.050f),fg);}
int main(int c,char**v){SC=atoi(v[1]);F t0=atof(v[2]),t1=atof(v[3]),fps=atof(v[4]);int W=atoi(v[5]),Hh=atoi(v[6]),S=atoi(v[7]);TW=atoi(v[9]);TH=atoi(v[10]);NW=atoi(v[11]);NH=atoi(v[12]);TX=load("cache/earth-blue-marble.rgb",TW,TH);NT_=load("cache/night-sky.rgb",NW,NH);
  bake();FILE*f=fopen(v[8],"wb");vector<F> o(W*Hh*3);int n=lroundf((t1-t0)*fps);
  for(int k=0;k<n;k++){T=t0+k/fps;V C,tg;F fov;
    if(SC==0){gz0=gnd(0,0,5);SUN=nrm(V(-.80f,-.28f,.42f));EDIR=nrm(V(.13f,1,.235f));F u=cl(T/5.4f);u=u*u*(3-2*u);F q=exp(mix(logf(.17f),logf(1.05f),u));C=V(-.35f*q,-q,.42f*q*mix(1,.62f,u)+gz0+.015f);C.z=max(C.z,gnd(C.x,C.y,3)+.03f);tg=mix(V(.012f,.02f,gz0+.014f),V(.10f,1.,.40f),ss(.15f,1,u)*.62f);fov=36;}
    else{SUN=nrm(V(-.55f,-.6f,.62f));EL=mix(.62f,.98f,ss(.3f,5.6f,T));AZ=mix(.55f,.25f,ss(.3f,5.6f,T));C=V(-13+T*.55f,-27,gnd(-13,-27,0)+2.6f+T*.12f);tg=V(1.f+T*.3f,20,12.5f);fov=52;}
    V w=nrm(tg-C),r=nrm(cross(w,V(0,0,1))),u=cross(r,w);F z=1/tanf(fov*.0087266f);
    for(int y=0;y<Hh;y++)for(int x=0;x<W;x++){V a;for(int s=0;s<S;s++){F jx=(s+.5f)/S,jy=h2(s,x*7+y*13,k)*.0f+fmodf(s*.618f+.31f,1.f);F X=(2*(x+jx)-W)/Hh,Y=(Hh-2*(y+jy))/Hh;V e=shade(C,nrm(r*X+u*Y+w*z));e=V(min(e.x,6.f),min(e.y,6.f),min(e.z,6.f));a=a+e;}F*q=&o[3*(y*W+x)];q[0]=a.x/S;q[1]=a.y/S;q[2]=a.z/S;}
    vector<unsigned short> b(o.size());for(size_t i=0;i<o.size();i++)b[i]=(unsigned short)(sqrtf(cl(o[i]/6))*65535);fwrite(b.data(),2,b.size(),f);}
  fclose(f);}
