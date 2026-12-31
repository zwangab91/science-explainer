#include "core.h"
#include "eye.h"
F LX,LY;int W=1920,H=1080;F PS=1;Img L[NL];
vector<F> MD;const int NM=512,NA=1536;const F BL=2.486f;int NF=0;
const V CY(.16f,.62f,1.f),CO(1.f,.40f,.22f),GO(1.f,.66f,.22f),VI(.50f,.22f,1.f);
struct Pt{V p;V c;F s;};
// ---------- proton
void proton(const Cam&c,V o,F rad,F t,F E,int N){R g(99);for(int i=0;i<N;i++){V p=g.g3()*.42f;F m=g.u();int q=i%3;F a=t*(1.5f+.4f*q)+q*2.1f;V lump=V(cosf(a),sinf(a*1.3f+q),sinf(a*.8f))*.38f;p=roty(rotx(p,t*.9f+m),t*1.3f);bool lm=(i%5)<2;if(lm)p=p*.45f+lump;F r=len(p);
  V col=mix(V(1,.86f,.55f),V(1,.36f,.08f),cl(r*.9f));if(lm)col=mix(col,V(1,.95f,.8f),.5f);c.pt(o+p*rad,rad*.012f,col*(E/N));}}
void spark(const Cam&c,V o,V col,F E){F x,y,z;if(!c.pj(o,x,y,z))return;splat(x,y,1.3f*PS,col*(E*.35f*PS*PS));splat(x,y,7*PS,col*(E*.65f*PS*PS));splat(x,y,38*PS,col*(E*1.1f*PS*PS));}
// ---------- electron cloud: exact |psi|^2, importance sampled. b = 2p amplitude (axis y), ph = relative phase
vector<Pt>*ACC=0;
// Heitler-London-Wang best exponent zeta(R), from src/check.py
F zeta(F R){static const F X[]={.6f,.7f,.8f,1,1.2f,1.4f,1.6f,2,2.5f,3,4,5,7},Y[]={1.4477f,1.4034f,1.3616f,1.2864f,1.2226f,1.1695f,1.1257f,1.0617f,1.0155f,.9952f,.9916f,.9968f,1};if(R<=.6f)return Y[0];for(int i=0;i<12;i++)if(R<X[i+1])return mix(Y[i],Y[i+1],(R-X[i])/(X[i+1]-X[i]));return 1;}
void cloud(const Cam&c,F t,int N,F E,F b,F ph,F bright=1){F a=sqrtf(1-b*b);bool two=b>1e-3f;F cp=cosf(ph);
 for(int i=0;i<N;i++){R h(i*3+1);F T=1.3f+1.6f*h.u(),f=t/T+h.u();int k=floorf(f);f-=k;R g(uint64_t(i)*4099+k*131+7);F life=sinf(M_PI*f);life*=life*2;
  F r;if(two&&(i&1)){r=-(logf(g.u()+1e-12f)+logf(g.u()+1e-12f)+logf(g.u()+1e-12f)+logf(g.u()+1e-12f)+logf(g.u()+1e-12f));}else r=-.5f*logf(g.u()*g.u()*g.u()+1e-20f)*(1.15f);V d=g.dir();
  F q1=expf(-2*r/1.15f)/(M_PI*1.15f*1.15f*1.15f),q2=r*r*expf(-r)/(96*M_PI);F q=two?.5f*(q1+q2):q1;
  F p1=expf(-r)/sqrtf(M_PI),p2=r*expf(-r*.5f)*d.y/(4*sqrtf(2*M_PI));F rho=a*a*p1*p1+b*b*p2*p2+2*a*b*cp*p1*p2;F w=min(rho/q,9.f)*life;if(ACC)ACC->push_back({d*r,V(rho/q,0,0),0});if(w<.004f)continue;{F hu=h.u();w*=hu>.985f?22.f:.68f;}
  V p=d*r;F dr=.03f*(f-.5f)*(1+.3f*r);p=p+cross(d,V(h.g(),h.g(),h.g()))*dr;
  V col=mix(mix(V(.50f,.88f,1.f),V(.12f,.52f,1.f),ss(.15f,1.1f,r)),V(.24f,.18f,1.f),ss(1.2f,3.6f,r));if(two)col=mix(col,mix(V(.75f,.55f,1.f),VI,ss(1,6,r)),b*b*.8f);
  F zz=dot(p-c.p,c.f);if(zz<=0)continue;F zr=max(c.foc,2.2f)/zz;c.pt(p,.006f+.004f*r,col*(w*E/N*min(zr*zr,5.f)));}}
void molecule(const Cam&c,F t,int N,F E,F Rr,F mixc){F Z=zeta(Rr),wz=Z*Rr,nz=sqrtf(Z*Z*Z/M_PI),S=expf(-wz)*(1+wz+wz*wz/3);V A(-Rr/2,0,0),B(Rr/2,0,0);
 for(int i=0;i<N;i++){R h(i*3+1);F T=1.3f+1.6f*h.u(),f=t/T+h.u();int k=floorf(f);f-=k;R g(uint64_t(i)*4099+k*131+7);F life=sinf(M_PI*f);life*=life*2;F r=-.5f*logf(g.u()*g.u()*g.u()+1e-20f)*1.15f;V p=(i&1?A:B)+g.dir()*r;
  F ra=len(p-A),rb=len(p-B);F fa=expf(-Z*ra)*nz,fb_=expf(-Z*rb)*nz;F rho=(fa*fa+fb_*fb_+2*S*fa*fb_)/(1+S*S);F k3=1.15f*1.15f*1.15f;F q=(expf(-2*ra/1.15f)+expf(-2*rb/1.15f))/(M_PI*k3);F w=min(rho/q,9.f)*life;if(ACC)ACC->push_back({p,V(rho/q,0,0),0});{F hu=h.u();w*=hu>.985f?22.f:.68f;}
  F rm=min(ra,rb);V ca=mix(mix(V(.62f,.93f,1.f),CY,ss(.2f,1.3f,rm)),V(.2f,.22f,1.f),ss(1.4f,4.2f,rm)),cb=mix(mix(V(1,.85f,.6f),CO,ss(.2f,1.3f,rm)),V(.9f,.1f,.25f),ss(1.4f,4.2f,rm));
  V one=mix(V(.78f,.52f,1.f),V(.45f,.22f,1.f),ss(.2f,2.0f,rm));V col=mix(i&1?ca:cb,one,mixc);F zz=dot(p-c.p,c.f);if(zz<=0)continue;F zr=c.foc/zz;c.pt(p,.006f+.004f*rm,col*(w*E/N*(1-.40f*mixc)*min(zr*zr,5.f)));}}
// ---------- light packet along x, polarised along y
void packet(const Cam&c,F xc,V col,F amp,F k,F E,F wid=2.6f){if(amp<=0.01f)return;R g(4242);int NT=46,NPp=3600;for(int j=0;j<NT;j++){F y0=g.g()*1.6f,z0=g.g()*1.8f,am=.5f+.5f*g.u();for(int i=0;i<NPp;i++){F u=g.g();F x=xc+u*wid*.72f;F e=expf(-u*u*.45f);F s=sinf(k*(x-xc));V p(x,y0+.48f*e*s*amp,z0+.012f*g.g());c.pt(p,.008f,mix(col,V(1,1,1),.18f*fabsf(s))*(E*am*amp/(NT*NPp)));}}}
void emission(const Cam&c,F tau,F dur,F E){if(tau<=0)return;R g(777);int N=420000;F sp=5.5f;for(int i=0;i<N;i++){V d=g.dir();F u=g.u();F r=sp*(tau-u*dur);if(r<.6f){g.u();continue;}F env=sinf(M_PI*u);F wv=powf(.5f+.5f*cosf(u*dur*9.f),5);F s2=1-d.y*d.y;F w=env*wv*s2*exp(-r*.055f)*(1-ss(14,26,r));V p=d*r+g.g3()*.02f;c.pt(p,.012f,mix(VI,V(.8f,.6f,1),.25f)*(w*E/N));}}
// ---------- water
V RA;F RC,RS;inline V rot(V p){return p*RC+cross(RA,p)*RS+RA*(dot(RA,p)*(1-RC));}
vector<V> wpos(F fi){F m=NF-1.001f;fi=fabsf(fmodf(fi,2*m));if(fi>m)fi=2*m-fi;int a=fi;F u=fi-a;vector<V>o(NA);for(int i=0;i<NA;i++){F*p=&MD[(size_t)a*NA*3+i*3],*q=p+NA*3;o[i]=V(mix(p[0],q[0],u),mix(p[1],q[1],u),mix(p[2],q[2],u));}return o;}
const int M0=219;V wrap(V d){d.x-=BL*nearbyintf(d.x/BL);d.y-=BL*nearbyintf(d.y/BL);d.z-=BL*nearbyintf(d.z/BL);return d;}
V wcen(F fi){V s;for(int k=-30;k<=30;k+=3)s=s+wpos(max(0.f,fi+k))[M0*3+1]*(1/21.f);return s;}
// camera given in nm relative to target H. others: visibility of other molecules, sO,sH scale-in of partner atoms
void water(const Cam&c,F fi,F alpha,F others,F sO,F sH,F you,F t){if(alpha<=.003f)return;auto P=wpos(fi);V C=wcen(fi);{V oh;for(int k=-60;k<=60;k+=6){auto q=wpos(max(0.f,fi+k));oh=oh+norm(q[M0*3+1]-q[M0*3]);}oh=norm(oh);V tg=norm(V(-.35f,.22f,.9f));V ax=cross(oh,tg);F sn=len(ax),cs=dot(oh,tg);ax=norm(ax);RA=ax;RC=cs;RS=sn;}struct A{F x,y,z,r,al;int ty;V n;};vector<A>v;int rep=1;F fog=.45f;
 for(int m=0;m<NM;m++){V o=P[m*3]-C;V sh=wrap(o)-o;for(int a=-rep;a<=rep;a++)for(int b=-rep;b<=rep;b++)for(int d=-rep;d<=rep;d++){bool me=m==M0&&!a&&!b&&!d;F vis=me?1:others;if(vis<=.003f)continue;V s=sh+V(a,b,d)*BL;V po=o+s;if(len(po)>3.2f)continue;
  for(int k=0;k<3;k++){V p=rot(P[m*3+k]-C+s);A q;if(!c.pj(p,q.x,q.y,q.z))continue;F R0=k?.072f:.118f;F sc=me?(k==0?sO:k==2?sH:1):1;if(sc<=.01f)continue;q.r=R0*mix(.5f,1.f,sc)*c.fl/q.z;q.al=vis*sc*alpha;if(!me)q.al*=ss(.88f,.98f,q.z/c.foc)*(1-ss(2.6f,3.2f,len(po)));q.ty=k?1:0;if(me&&k==1)q.ty=2;if(q.al<.004f||q.x+q.r*1.4f<0||q.x-q.r*1.4f>W||q.y+q.r*1.4f<0||q.y-q.r*1.4f>H)continue;v.push_back(q);}}}
 sort(v.begin(),v.end(),[](const A&a,const A&b){return a.z>b.z;});V key=norm(V(-.5f,.7f,.55f));
 for(auto&q:v){F coc=c.ap*PS*fabsf(1-c.foc/q.z)*.8f;F Rr=q.r+coc;F sft=cl(.16f+coc/q.r,.0f,1.f);V base=q.ty==0?V(.95f,.20f,.13f):q.ty==1?V(.66f,.82f,1.05f):V(.25f,.85f,1.2f);F dp=expf(-max(0.f,q.z-c.foc)/fog);
  int x0=max(0,(int)(q.x-Rr)),x1=min(W-1,(int)(q.x+Rr)+1),y0=max(0,(int)(q.y-Rr)),y1=min(H-1,(int)(q.y+Rr)+1);F al0=q.al*min(1.f,q.r*q.r/(Rr*Rr)*1.35f);
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){F dx=(x+.5f-q.x)/Rr,dy=-(y+.5f-q.y)/Rr,b2=dx*dx+dy*dy;if(b2>=1)continue;F nz=sqrtf(1-b2);F a=al0*ss(0,sft*1.1f,1-sqrtf(b2));V n(dx,dy,nz);F df=cl(.16f+.88f*dot(n,key));F fr=powf(1-nz,2.4f);F spc=powf(cl(dot(n,norm(key+V(0,0,1)))),42)*(1-cl(coc/q.r));
   V o=base*(.030f+.78f*df*df)+mix(base,V(.45f,.65f,1.f),.45f)*(fr*.75f)+V(1,1,1)*(spc*.30f);if(q.ty==2)o=o+V(.08f,.42f,.62f)*(you*(.5f+.9f*nz));o=mix(V(.004f,.009f,.028f),o*.85f,dp);V&D=L[0].d[y*W+x];D=D*(1-a)+o*a;}}
 if(you>0){F x,y,z;V p=rot(P[M0*3+1]-C);if(c.pj(p,x,y,z)){F r=.072f*c.fl/z;splat(x,y,r*1.1f,CY*(you*alpha*r*r*1.1f));splat(x,y,r*3,CY*(you*alpha*r*r*.9f));}
  if(you>.5f&&c.foc<2.5f){R g(5);for(int i=0;i<60000;i++){R h(i*7+3);F T=1+h.u(),f=t/T+h.u();int k=floorf(f);f-=k;R u(uint64_t(i)*977+k);F rr=-.5f*.053f*logf(u.u()*u.u()*u.u()+1e-20f);F l=sinf(M_PI*f);c.pt(p+u.dir()*rr,.0006f,V(.5f,.9f,1.f)*(l*l*you*alpha*1.0f*c.fl*c.fl/(z*z)*.0072f/60000*4));}}}}
// ---------- nested zoom levels (positions in level units; scale in cm)
struct Lev{vector<Pt>p;F sc,dIn,dOut,E;};vector<Lev>LV;
void curve(vector<Pt>&o,R&g,V p,F step,int n,F stiff,F bound,V c0,V c1,F sz,F e,F jit){V d=g.dir();V b=mix(c0,c1,g.u());for(int i=0;i<n;i++){d=norm(d+g.g3()*stiff);if(bound>0&&len(p)>bound)d=norm(d-p*(.25f/bound));p=p+d*step;o.push_back({p+g.g3()*jit,b*(e*(.4f+.9f*g.u())),sz});}}
void helix(vector<Pt>&o,V a,V dir,F L0,F e,R&g){dir=norm(dir);V u=norm(cross(dir,V(.3f,.9f,.2f))),w=cross(dir,u);int nb=L0/.34f;for(int i=0;i<nb;i++){F z=(i-nb/2)*.34f;F an=i*.598f;V q[2];for(int s=0;s<2;s++){F A=an+s*2.4f;q[s]=a+dir*z+u*cosf(A)+w*sinf(A);
   for(int k=0;k<150;k++){F f=g.u();F A2=A+.598f*f;V p=a+dir*(z+.34f*f)+u*cosf(A2)+w*sinf(A2);o.push_back({p+g.g3()*.07f,(s?V(1,.42f,.30f):V(.22f,.70f,1.f))*(e*(.5f+g.u())),.03f});}}
  V bc=(i*7%4<2)?V(1,.78f,.35f):V(.45f,1,.75f);for(int k=0;k<110;k++){F f=g.u();o.push_back({mix(q[0],q[1],f)+g.g3()*.05f,bc*(e*.75f*(.5f+g.u())),.025f});}}}
void levels(){R g(31);
 {Lev l;l.sc=1e-4f;l.dIn=.045f;l.dOut=5e-4f;l.E=1.5f; // um cells
  for(int k=0;k<85;k++){V o=k?V(g.g()*62,g.g()*40,g.g()*50-6):V(1.2f,.5f,-1.5f);if(k&&len(o)<24){k--;continue;}V ax=norm(V(1,.35f+.3f*g.g(),.3f*g.g()));V bx=norm(cross(ax,V(.1f,.2f,1))),cx=cross(ax,bx);F la=15+7*g.u(),lb=7+2.5f*g.u();V c=mix(V(.10f,.50f,.62f),V(.45f,.25f,.80f),g.u());
   for(int i=0;i<5200;i++){V d=g.dir();F w=1+.16f*sinf(d.x*7+k)+.1f*sinf(d.y*9+k*3);o=o;V p=o+ax*(d.x*la*w)+bx*(d.y*lb*w)+cx*(d.z*lb*w);l.p.push_back({p,c*.8f,.10f});}
   for(int i=0;i<2600;i++){V d=g.dir();l.p.push_back({o+d*3.9f,V(1,.55f,.22f)*.9f,.07f});}
   for(int i=0;i<1500;i++){V d=g.dir()*(3.8f*cbrtf(g.u()));l.p.push_back({o+d,V(1,.42f,.18f)*.8f,.09f});}
   for(int j=0;j<34;j++){V d=g.dir();F r=.45f+.45f*g.u();V q=o+ax*(d.x*la*r)+bx*(d.y*lb*r)+cx*(d.z*lb*r);if(len(q-o)<4.6f)continue;V e=g.dir();for(int i=0;i<60;i++)l.p.push_back({q+e*((g.u()-.5f)*1.7f)+g.g3()*.16f,V(.35f,.95f,.65f)*.8f,.06f});}}
  LV.push_back(l);}
 {Lev l;l.sc=1e-4f;l.dIn=2.2e-3f;l.dOut=2.5e-5f;l.E=2.0f; // chromatin in nucleus, um
  for(int k=0;k<230;k++){V s=g.dir()*(3.4f*cbrtf(g.u()));s=s+V(1.2f,.5f,-1.5f);vector<Pt>t;curve(t,g,s-V(1.2f,.5f,-1.5f),.022f,1100,.28f,3.5f,V(1,.50f,.16f),V(.80f,.25f,.55f),.016f,.9f,.012f);for(auto&q:t)q.p=q.p+V(1.2f,.5f,-1.5f);l.p.insert(l.p.end(),t.begin(),t.end());}
  LV.push_back(l);}
 {Lev l;l.sc=1e-7f;l.dIn=1.4e-4f;l.dOut=1.6e-6f;l.E=2.4f; // nucleosome strands, nm
  for(int k=0;k<46;k++){V p=g.dir()*(25+260*powf(g.u(),.6f));V d=g.dir();for(int b=0;b<70;b++){d=norm(d+g.g3()*.35f);p=p+d*13;if(len(p)<14)continue;V ax=g.dir(),u=norm(cross(ax,V(.2f,.9f,.1f))),w=cross(ax,u);
    for(int i=0;i<70;i++){F a=g.u()*10.4f;l.p.push_back({p+u*(4.2f*cosf(a))-w*(4.2f*sinf(a))+ax*((a/10.4f-.5f)*4.5f)+g.g3()*.25f,V(1,.62f,.25f),.35f});}
    for(int i=0;i<26;i++)l.p.push_back({p+g.g3()*1.7f,V(.55f,.35f,1.f),.6f});for(int i=0;i<16;i++)l.p.push_back({p-d*(13*g.u())+g.g3()*.7f,V(.35f,.75f,1.f)*.8f,.3f});}}
  LV.push_back(l);}
 {Lev l;l.sc=1e-7f;l.dIn=9e-6f;l.dOut=1.3e-7f;l.E=1.15f; // DNA, nm
  helix(l.p,V(-.2f,-1.0f,-2.3f),V(1,.42f,.12f),60,1,g);for(int k=0;k<9;k++){V o=g.dir()*(9+16*g.u());o.z=-fabsf(o.z)-3;helix(l.p,o,g.dir(),44,.7f,g);}LV.push_back(l);}
}
const V Q0(.355f,-.115f,0);
// lw = log10(view width in cm); returns via buffers. fi MD frame
void zoomW(F lw,F t,F rp,F br,F fi){F vw=powf(10,lw);F eb=ss(-2.05f,-1.45f,lw)*br;if(eb>0){F k=cl(1-(vw-.02f)/(1.9f-.02f));k=1-powf(1-k,1.0f);V c=Q0*k;eye(c,vw,rp,1,eb,t);}
 F a=.10f*sinf(t*.35f)+lw*.22f;V dir(sinf(a),.12f*sinf(t*.3f+lw*.5f),cosf(a));F tn=tanf(20*.0174533f)*W/H;F d=vw*.5f/tn;
 F lwn=(lw+7);// in nm view width
 if(lwn<1.0f){F s=1e-7f;Cam c(dir*(d/s),V());c.ap=9;water(c,fi,ss(1.0f,.35f,lwn)*br,1,1,1,ss(.6f,-.1f,lwn),t);}
 for(auto&l:LV){F A=(1-ss(log10f(l.dIn)-.35f,log10f(l.dIn),log10f(d)))*ss(log10f(l.dOut)-.3f,log10f(l.dOut)+.25f,log10f(d))*br;if(A<=.003f)continue;Cam c(dir*(d/l.sc),V());c.ap=7;F e0=A*l.E;F fl=c.fl/PS;for(auto&q:l.p){F z=dot(q.p-c.p,c.f);if(z<=.05f*c.foc)continue;F s=q.s*fl/z;F e=cl(s*s*2.2f,.02f,9.f)*.33f;F fog=expf(-max(0.f,z/c.foc-1)*.55f);c.pt(q.p,q.s*.7f,q.c*(e*e0*fog),.3f);}}}
// ---------- ocean of light
void ocean(F t,F br,F rise){F ti=t*.9f;auto wave=[&](F x,F z){F s=sinf(x*.42f-ti*.8f+.35f*sinf(z*.07f));return 2.1f*s+.35f*s*fabsf(s)+.10f*sinf(x*1.3f+z*.5f-ti*1.7f)+.05f*sinf(z*1.9f-x*.7f+ti*2);};
 F ax=1.5f;F ay=wave(ax,0);Cam c(V(ax-.5f,3.6f+rise*5.5f,15+rise*9),V(ax+1.0f,.6f,0),44);c.foc=15+rise*9;c.ap=5;R g(11);int N=1500000;for(int i=0;i<N;i++){F z=14-powf(g.u(),1.25f)*95;F sp=16+(14-z)*.95f;F x=ax+(g.u()*2-1)*sp;F y=wave(x,z);F dx=(wave(x+.05f,z)-y)*20;F u=cl((x-ax+27)/54+.02f*sinf(z*.2f));V col;F h=(1-u)*4;V S[5]={V(1,.10f,.06f),V(1,.55f,.06f),V(.15f,1,.25f),V(.08f,.45f,1),V(.42f,.12f,1)};int k=min(3,(int)h);col=mix(S[k],S[k+1],h-k);
  F cr=ss(-.4f,2.5f,y);F b=.10f+1.5f*cr*cr+.35f*cl(-dx*.8f);F grid=.45f+.55f*powf(.5f+.5f*cosf(z*6.2832f*1.1f),6);F dist=(14-z);F e=b*grid*expf(-dist*.022f)*(.4f+dist*.03f);c.pt(V(x,y,z),.012f,mix(col,V(1,1,1),.25f*cr*cr*cr)*(e*br*2.6f));}
 {F z;c.pj(V(ax,ay+.25f,0),LX,LY,z);}spark(c,V(ax,ay+.25f,0),V(.45f,.88f,1.f),br*900);}
// ---------- marble & football fields, metres
void fieldS(F t,F s,F br){F h=powf(10,mix(-1.75f,2.60f,s));Cam c(V(-.42f*h+ .30f*h*s,.22f*h+.35f*h*s,.9f*h),V(165*ss(.75f,1.f,s)*.75f,0,-10*ss(.7f,1,s)),42);c.ap=4;R g(8);F fa=ss(.05f,.35f,s)*br;auto ln=[&](V a,V b,F e){F l=len(b-a);int n=l*26;for(int i=0;i<n;i++){V p=mix(a,b,g.u());p=p+V(g.g()*.05f,0,g.g()*.05f);F z=dot(p-c.p,c.f);if(z<=0)continue;F sz=.06f*c.fl/z/PS;c.pt(p,.05f,V(.85f,1,.9f)*(e*fa*cl(sz*sz*.8f,.10f,3)),.02f);}};
 for(int f=0;f<3;f++){F x0=f*109.7f;for(int k=0;k<=24;k++){if(k==0&&f==0)continue;ln(V(x0+k*4.57f,0,-24.4f),V(x0+k*4.57f,0,24.4f),(k%24==0||k==2||k==22)?1.6f:.55f);}ln(V(x0,0,-24.4f),V(x0+109.7f,0,-24.4f),1.6f);ln(V(x0,0,24.4f),V(x0+109.7f,0,24.4f),1.6f);}
 int N=420000;for(int i=0;i<N;i++){F lr=mix(-2.2f,2.75f,g.u());F r=powf(10,lr),a=g.u()*6.2832f;V p(r*cosf(a),-.005f,r*sinf(a));F q=ns(V(p.x*.2f/ (.02f+r)*20,p.z*.2f/(.02f+r)*20,lr*3));c.pt(p,r*.004f,V(.06f,.30f,.14f)*(fa*(.25f+q)*2.6f*powf(cl(r/(h*1.4f),0,1),1.7f)),.02f);}
 {F rg=ss(.8f,.97f,s)*br;for(int i=0;i<60000;i++){F a=g.u()*6.2832f;F sw=ss(0,.25f,fmodf(a,6.2832f)/6.2832f-0+rg);V p((315+g.g()*1.6f)*cosf(a),0,(315+g.g()*1.6f)*sinf(a));c.pt(p,.3f,V(.35f,.8f,1.f)*(rg*sw*.9f),.02f);}}F hz=ss(.55f,.95f,s)*br;if(hz>0)for(int i=0;i<700000;i++){F r=-.5f*315*logf(g.u()*g.u()*g.u()+1e-20f);V d=g.dir();if(d.y<0)d.y=-d.y;V p=d*r;F sh=1;c.pt(p,.6f,mix(CY,V(.25f,.25f,1),ss(200,700,r))*(hz*1.25f*sh),.1f);}
 proton(c,V(0,0,0),.005f,t,br*(s<.25f?90000:90000)*powf(10,-(s*4.0f)),s<.5f?90000:3000);spark(c,V(),GO,br*(60+260*ss(.2f,.5f,s)));{F z;c.pj(V(),LX,LY,z);}}
// ---------- galaxy
void galaxy(F t,F br,F pull){Cam c(V(0,2.3f+pull,4.6f+2.2f*pull),V(.0f,-.1f,0),42);c.ap=3;R g(21);int N=520000;for(int i=0;i<N;i++){F u=g.u();V p,co;F e=1;if(i%7==0){V q=g.g3()*.28f;q.y*=.6f;p=q;co=V(1,.80f,.55f);e=.9f;}else{F r=.25f+2.6f*powf(u,.75f);int arm=g.n()%2;F sp=.42f*(.35f+.65f*g.u());F a=arm*3.14159f+2.35f*logf(r/.2f)+g.g()*sp*.62f;p=V(r*cosf(a),g.g()*.035f,r*sinf(a));p=p+V(g.g(),0,g.g())*.05f;co=mix(V(.55f,.70f,1),V(.85f,.80f,1),g.u());e=.7f*expf(-r*.35f);if(g.u()<.35f){r=.3f+2.7f*sqrtf(g.u());a=g.u()*6.2832f;p=V(r*cosf(a),g.g()*.05f,r*sinf(a));e*=.45f;co=V(.65f,.68f,.95f);}F cn=fb(V(p.x*3.2f,1,p.z*3.2f),4);e*=.12f+3.6f*powf(cl((cn-.30f)*2.0f),2.0f);F hc=fb(V(p.x*7+9,4,p.z*7),3);if(hc>.62f&&r>.5f){co=V(.50f,.16f,1.f);e*=5.0f;}if(g.u()>.997f)e*=25;e*=1-ss(2.1f,3.0f,r);}p=roty(p,-t*.05f+.4f);c.pt(p,.0016f,co*(e*br*.42f));}
 R s(3);for(int i=0;i<3500;i++){V d=s.dir()*40;F m=powf(s.u(),6);V q=c.p+d;c.pt(q,.001f,mix(V(1,.85f,.7f),V(.6f,.4f,1),s.u())*(br*(.25f+6*m)));}}
void dust(const Cam&c,F t,F br,F sc){R s(61);for(int i=0;i<1600;i++){V p=(V(s.u(),s.u(),s.u())-V(.5f,.5f,.5f))*(34*sc);p=p+V(sinf(t*.1f+i),cosf(t*.08f+i*2),sinf(t*.07f+i*3))*(.3f*sc);c.pt(p,.01f*sc,V(.18f,.32f,.6f)*(br*(.6f+3*powf(s.u(),4))));}}
vector<Pt>IP;void irisPts(){R g(55);for(int i=0;i<620000;i++){F r=sqrtf(mix(.21f*.21f,.60f*.60f,g.u())),a=g.u()*6.2832f;V p(r*cosf(a),r*sinf(a),0);V c=irisCol(p,.0012f,.215f);IP.push_back({p,c,g.u()});}}
void assemble(F t,F s,F br){Cam c(V(0,0,2.6f),V(),0);c.fl=W/1.9f*2.6f;c.foc=2.6f;c.ap=9*(1-s);R g(56);for(auto&q:IP){F dl=g.u()*.45f;F u=ss(dl,dl+.55f,s);int ci=&q-&IP[0];R gc(5000+ci%110);V o((gc.u()-.5f)*3.6f,(gc.u()-.5f)*2.1f,(gc.u()-.7f)*2.2f);o=o+V(sinf(t*.7f+gc.u()*6),cosf(t*.6f+gc.u()*6),0)*.03f;o=o+g.dir()*(-.013f*logf(g.u()*g.u()*g.u()+1e-9f));dl=.45f*gc.u()+.05f*g.u();u=ss(dl,dl+.5f,s);F gs=gc.u();F an=(1-u)*ss(0,.3f,s)*(1.4f+gs*2.0f);V p=mix(o,q.p,u);F ca=cosf(an),sa=sinf(an);p=V(ca*p.x-sa*p.y,sa*p.x+ca*p.y,p.z);V col=mix(mix(CY,VI,gc.u())*.55f,q.c*1.35f,u);c.pt(p,.0009f,col*(br*2.1f));}}
// ---------- odds flashes
void odds(const Cam&c,F t,F t0,F t1){for(int k=0;k<9;k++){F s=t0+(t1-t0)*k/9.f;F a=t-s;if(a<0||a>.75f)continue;R g(900+k*17);F r=-.5f*logf(g.u()*g.u()*g.u());V p=g.dir()*r;spark(c,p,V(.9f,1,1),3000*expf(-a*4.5f)*ss(0,.05f,a));}}
F bondR(F t){F t2=T_m2;F a=mix(30,9,ss(T_m1-.5f,t2,t));if(t>t2)a=mix(9,1.4f,powf(ss(t2-.6f,t2+6.6f,t),1.25f));F h=t-(t2+6.3f);if(h>0)a+=.22f*sinf(h*5.5f)*expf(-h*.7f)*ss(0,.4f,h);F sq=T_m4+.3f;if(t>sq){F u=t-sq;F d;if(u<1.1f)d=-.72f*ss(0,1.1f,u);else d=-.72f*cosf((u-1.1f)*5.2f)*expf(-(u-1.1f)*.42f);a+=d;}return max(a,.6f);}
F EXPO=1;const F Z_A=T_z1+.1f;
F pch(F t){const int n=11;static const F X[n]={Z_A,Z_A+2.2f,T_z3-.1f,T_z3+2.0f,T_z3+3.5f,T_z4+.1f,T_z4+1.1f,T_z4+2.6f,T_z4+4.4f,T_z5+.4f,T_z5+3},Y[n]={.2788f,-.05f,-.70f,-1.6f,-2.5f,-3.75f,-5.55f,-6.15f,-7.10f,-7.55f,-7.72f};if(t<=X[0])return Y[0];int i=0;while(i<n-2&&t>X[i+1])i++;auto dl=[&](int k){return (Y[k+1]-Y[k])/(X[k+1]-X[k]);};auto m=[&](int k){if(k==0)return 0.f;if(k==n-1)return 0.f;F a=dl(k-1),b=dl(k);return a*b<=0?0.f:2*a*b/(a+b);};F h=X[i+1]-X[i],u=(t-X[i])/h;u=cl(u);F u2=u*u,u3=u2*u;return (2*u3-3*u2+1)*Y[i]+(u3-2*u2+u)*h*m(i)+(-2*u3+3*u2)*Y[i+1]+(u3-u2)*h*m(i+1);}
void frame(F t){for(auto&l:L)l.clr();EXPO=1;F rp=.205f+.012f*sinf(t*1.1f)+.006f*sinf(t*2.7f);
 const F Z0=T_z1+.1f,Z1=T_z5-.2f; 
 if(t<Z1+1.6f){ // eye + zoom in
  F bl=1-ss(5.95f,6.07f,t)*(1-ss(6.12f,6.36f,t));F op=ss(.5f,2.3f,t)*bl;F br=ss(.3f,1.2f,t);
  if(t<Z0){F k=t/Z0;eye(V(.0f,-.02f,0),mix(2.15f,1.9f,k),rp+.05f*(1-ss(1.6f,3.2f,t)),op,br,t);}
  else{F lw=pch(t);zoomW(lw,t,rp,1-ss(Z1-.6f,Z1+.5f,t),(t-14)*24);}
  return;}
 if(t<T_c1-.3f){F b=ev(t,T_b2+1.0f,T_b4+3.7f,2.8f,2.6f);if(b>0)ocean(t,b,ss(T_b3,T_b4+2,t));return;}
 if(t<T_n1+13&&t<T_n5-.2f){ // the atom, then the dive
  F ap0=1-ss(T_c1+1.0f,T_c2+1.0f,t);F rv=ss(T_c1+1.0f,T_c1+2.6f,t);F in=ss(T_c4-.6f,T_c4+4.0f,t)*(1-ss(E_c4-1.6f,T_c5+.4f,t));F d=11-2.2f*ss(T_c2,T_c4,t)-5.2f*in;d*=powf(10,1.35f*ap0);rv*=powf(10,-1.0f*ap0);F u=0;F ld=log10f(d);F Rp=1.6e-5f;if(t>T_n1+.6f){u=cl((t-T_n1-.6f)/(T_n4-T_n1-.4f));F s=u*u*(3-2*u)*.45f+u*.55f;ld=mix(ld,-4.18f,s);}d=powf(10,ld);F a=t*.10f;V dir(sinf(a),.18f,cosf(a));dir=norm(dir);V tg=V(.9f,.35f,0)*in;Cam c(dir*d+tg,tg);c.ap=10+8*in;F hz=rv*(1-.45f*in)*mix(1.25f,1.f,ss(-.6f,.7f,ld));F dim=1-.80f*ev(t,T_c5-.2f,E_c5+1.0f,.5f,.7f);
  if(hz>.003f)cloud(c,t,900000,170000*hz*dim*powf(cl(d/9,.25f,2.f),-.25f),0,0);dust(c,t,.6f*rv*ss(.2f,.9f,ld),1);
  if(ld<.9f&&u>0){R g(71);F fd=ss(.9f,.3f,ld);for(int i=0;i<90000;i++){F lr=mix(-5.4f,.4f,g.u());F rr=powf(10,lr);V p=g.dir()*rr;F q=rr/d;if(q>6||q<.02f)continue;F de=min(q*q*q*2.6f,7.f)*(1-ss(3,6,q));c.pt(p,0,mix(CY,V(.35f,.4f,1),g.u())*(fd*de*1.6f),.2f);}}
  F px=Rp*c.fl/d/PS;F ps=ss(T_n1,T_n1+2,t);if(px<3)spark(c,V(),GO,ps*(130+60*cl(px)));else spark(c,V(),GO,130*ss(30,3,px));if(px>1)proton(c,V(),Rp,t,ss(1,8,px)*min(px*px*4.2f,190000.f),130000);
  if(t>T_c3&&t<E_c3+1.4f){ // the wrong picture: planet orbit, dissolving
   F o=ev(t,T_c3+1.1f,E_c3+.9f,.6f,1.0f),ds=ss(E_c3-.3f,E_c3+.9f,t);R g(14);for(int i=0;i<16000;i++){F an=g.u()*6.2832f;V p(2.1f*cosf(an),.55f*sinf(an),2.1f*sinf(an));p=p+g.g3()*(.006f+ds*.7f);c.pt(p,.004f,V(1,.62f,.35f)*(o*1.3f));}F an=t*4.2f;V e(2.1f*cosf(an),.55f*sinf(an),2.1f*sinf(an));spark(c,e,V(1,.7f,.4f),o*(1-ds)*420);}
  if(t>T_c5)odds(c,t,T_c5+.3f,E_c5+.7f);return;}
 if(t<T_n6-.15f){F s=ss(T_n5-.4f,E_n5+.1f,t)*.86f+.14f*cl((t-T_n5+.2f)/(T_n6-T_n5));F b=1-ss(T_n6-.65f,T_n6-.15f,t);b*=ss(T_n5-.35f,T_n5+.0f,t)*.9f+.1f;fieldS(t,s,b);return;}
 if(t<T_p7+.9f){ // weight, then photons
  F fi=ss(T_n6-.15f,T_n6+.9f,t);F fo=1-ss(T_p7-.1f,T_p7+.9f,t);F a=.25f+(t-T_n6)*.03f;F ex=ss(T_p4,T_p4+4,t)*(1-ss(T_p6+3,T_p6+6,t));F d=9+8.5f*ex+ (t<T_p1?-1.f*ev(t,T_n6,T_p1,2,2):0)+3.0f*ss(T_p1-1,T_p1+1,t)*(1-ex*.3f)+14*ss(T_p7-1.5f,T_p7+1,t);Cam c(norm(V(sinf(a),.20f,cosf(a)))*d,V());c.ap=9;
  F bb=0;F up0=T_p4-.05f,up1=T_p4+4.0f,dn0=T_p6+1.0f,dn1=T_p6+4.2f;if(t>up0)bb=sinf(1.5708f*ss(up0,up1,t));if(t>dn0)bb=cosf(1.5708f*ss(dn0,dn1,t));F ph=(t-up0)*7.6f;
  F weigh=ev(t,E_n6-2.4f,T_p1+.4f,.8f,.9f);cloud(c,t,1000000,170000*fi*fo*(1-.80f*weigh)*(1+3.6f*bb*bb)*powf(9/d,2),bb,ph);dust(c,t,.6f*fi*fo,1);spark(c,V(),GO,fi*fo*(120+520*ev(t,T_n6+.3f,T_p1+.3f,.9f,1.2f)));
  F pe=150000*powf(12/d,2);auto pass=[&](F tc,V col,F k){F x=(t-tc)*11;if(fabsf(x)<24)packet(c,x,col,1,k,pe);};
  pass(T_p1+2.0f,V(1,.07f,.04f),2.0f);pass(T_p2+.35f,V(.08f,1,.18f),2.44f);pass(T_p2+1.75f,V(.08f,.28f,1),2.83f);
  {F x=(t-T_p4)*8;if(x>-24&&x<8)packet(c,min(x,.3f*x),mix(VI,V(.7f,.3f,1),.3f),1-ss(T_p4-.15f,T_p4+.9f,t),10.7f,pe*1.6f,2.6f*(1-.5f*ss(0,.9f,t-T_p4)));}
  emission(c,t-dn0-.5f,3.0f,pe*26*fo);
  if(t>T_p7-.1f)galaxy(t,ss(T_p7-.1f,T_p7+1.3f,t),0);return;}
 if(t<T_m1+.2f){F b=1-ss(E_p7+.3f,T_m1-.1f,t);galaxy(t,b,.15f*(t-T_p7-.9f));F f=ss(T_m1-1.0f,T_m1+.2f,t);if(f>0){Cam c(V(0,1.6f,11),V());c.ap=9;F Rr=bondR(t);V sh(Rr/2,0,0);c.p=c.p-sh*(1-.0f);c.foc=11;molecule(c,t,900000,300000*f,Rr,0);}return;}
 if(t<T_w1+.4f){F Rr=bondR(t);F f=1-ss(T_w1-.7f,T_w1+.35f,t);F k=ss(T_m1+.5f,T_m2+4,t);F d=11-1.0f*k-2.8f*ss(T_m2+3,T_m3,t);F a=.35f*ss(T_m2,T_m3,t)+.75f*ss(T_m3+2,T_m4+.2f,t)-1.0f*ss(T_m4-.6f,T_m5+1,t);V tg(-Rr/2*(1-k),0,0);Cam c(tg+norm(V(sinf(a),.145f,cosf(a)))*d,tg);c.ap=9;F mc=ss(T_m2+5.2f,T_m3+4.0f,t);molecule(c,t,1200000,330000*f*powf(10/d,2)*(1-.30f*ss(6,1.4f,Rr)),Rr,mc);dust(c,t,.6f*f,1);
  {F ge=150+900*ss(3,1.4f,Rr);spark(c,V(-Rr/2,0,0),GO,ge*f);spark(c,V(Rr/2,0,0),GO,ge*f);}
  if(t>T_w1-.7f){Cam q(V(.3f,.16f,1.05f),V());q.ap=9;water(q,(t-T_w1+1)*24,ss(T_w1-.5f,T_w1+.4f,t),0,0,0,1,t);}return;}
 const F Y0=T_e1+.1f,Y1=E_e2-2.0f;
 if(t<Y0){F a=.28f+(t-T_w1)*.035f;F d=1.1f+.75f*ss(T_w2-1.0f,T_w2+4,t);Cam c(norm(V(sinf(a),.15f,cosf(a)))*d,V());c.ap=9;c.ap=8;F fi=(t-T_w1+1)*24;water(c,fi,1,ss(T_w2-.3f,T_w2+2.4f,t),ss(T_w1+2.1f,T_w1+3.1f,t),ss(T_w1+3.4f,T_w1+4.3f,t),1,t);
  F wm=ss(T_w4+.8f,E_w4,t);if(wm>0){splat(W*.5f,H*.5f,300*PS,V(1,.42f,.12f)*(wm*90000*PS*PS*.6f));}return;}
 if(t<T_e3+.2f){F u=cl((t-Y0)/(Y1-Y0));F s=u*u*(3-2*u)*.5f+u*.5f;F d0=1.85f;F tn=tanf(20*.0174533f)*W/H;F lw0=log10f(d0*2*tn)-7;F lw=mix(lw0,log10f(1.9f),s);F cb=1-ss(T_e3-1.0f,T_e3-.55f,t);
  if(lw>-.05f)eye(Q0*cl(1-(powf(10,lw)-.02f)/1.88f),powf(10,lw),rp,cb,cb<.02f?0:1,t);else zoomW(lw,t,rp,1,(t-T_w1+1)*24);return;}
 if(t<T_e5+.3f){F f=ss(T_e4-.4f,T_e4+1.6f,t);F x=ss(T_e4+5.2f,T_e4+6.6f,t);F o=1-ss(T_e5-.9f,T_e5+.2f,t);if(f<=0)return;if(x<1){Cam c(norm(V(sinf(t*.1f),.18f,cosf(t*.1f)))*(9-.6f*x),V());c.ap=10;cloud(c,t,900000,170000*f*(1-x),0,0);dust(c,t,.6f*f*(1-x),1);spark(c,V(),GO,f*(1-x)*(120+500*ev(t,T_e4+3.0f,T_e4+5.4f,.6f,.8f)));}
  if(x>0){F a=t*.05f;Cam c(norm(V(sinf(a),.15f,cosf(a)))*(1.5f+.3f*x),V());c.ap=8;water(c,(t-T_e4)*24,x*o,1,1,1,1,t);}
  if(t>T_e5-.9f)assemble(t,0,ss(T_e5-.9f,T_e5+.6f,t));return;}
 if(t<T_e6+.0f){F s=cl((t-T_e5)/(E_e5-T_e5-.1f));F b=ss(T_e5-.9f,T_e5+.6f,t)*(1-ss(T_e6-.55f,T_e6-.05f,t));assemble(t,s,b);return;}
 {F op=ss(T_e6+.15f,T_e6+1.9f,t);F k=(t-T_e6)/6;F b2=1-ss(T_END-.2f,T_END+1.0f,t);eye(V(0,-.02f,0),1.9f-.12f*k,.29f-.095f*ss(T_e6+.7f,T_e6+2.4f,t)+.006f*sinf(t*2),op,b2,t);}
}
void post(vector<uint8_t>&o,int fn){ // composite levels
 static Img A,Bm[7];if(!A.w){A.init(W,H);int w=W,h=H;for(auto&b:Bm){w=(w+1)/2;h=(h+1)/2;b.init(w,h);}}
 auto up=[&](Img&I,F x,F y){x=x*I.w-.5f;y=y*I.h-.5f;int a=floorf(x),b=floorf(y);F u=x-a,v=y-b;auto g=[&](int i,int j){return I.d[min(max(j,0),I.h-1)*I.w+min(max(i,0),I.w-1)];};return mix(mix(g(a,b),g(a+1,b),u),mix(g(a,b+1),g(a+1,b+1),u),v);};
 for(int l=NL-2;l>=0;l--){Img&S=L[l+1],&D=L[l];for(int j=0;j<D.h;j++)for(int i=0;i<D.w;i++){V q=up(S,(i+.5f)*.5f/S.w,(j+.5f)*.5f/S.h);D.d[j*D.w+i]=D.d[j*D.w+i]+q;}}
 Img*s=&L[0];for(int l=0;l<7;l++){Img&D=Bm[l];for(int j=0;j<D.h;j++)for(int i=0;i<D.w;i++){V a;for(int y=-1;y<=2;y++)for(int x=-1;x<=2;x++){F k=((x==0||x==1)?3:1)*((y==0||y==1)?3:1)/64.f;int X=min(max(i*2+x,0),s->w-1),Y=min(max(j*2+y,0),s->h-1);V q=s->d[Y*s->w+X];if(l==0){F m=max(q.x,max(q.y,q.z));if(m>12)q=q*(12/m);}a=a+q*k;}D.d[j*D.w+i]=a;}s=&D;}
 for(int l=5;l>=0;l--){Img&S=Bm[l+1],&D=Bm[l];for(int j=0;j<D.h;j++)for(int i=0;i<D.w;i++)D.d[j*D.w+i]=D.d[j*D.w+i]+up(S,(i+.5f)/D.w,(j+.5f)/D.h)*.92f;}
 R g(fn*7919+3);for(int j=0;j<H;j++)for(int i=0;i<W;i++){F x=(i+.5f)/W,y=(j+.5f)/H;V c=L[0].d[j*W+i]*.94f+up(Bm[0],x,y)*.028f;F dx=(x-.5f)*1.78f,dy=y-.5f;F v=1-.42f*ss(.35f,1.08f,sqrtf(dx*dx+dy*dy));c=c*(v*1.25f);
  F m=max(c.x,max(c.y,c.z));if(m>1e-6f){F dz=ss(1.2f,7.f,m)*.6f;c=mix(c,V(m,m,m),dz);}F q[3]={c.x,c.y,c.z};F n=((g.n()&1023)+(g.n()&1023))/1023.f-1;for(int k=0;k<3;k++){F a=max(0.f,q[k]);a=1-expf(-a*1.15f);a=powf(a,1/1.62f);a=a*a*(3-2*a)*.35f+a*.65f;a=a+n*(.012f+.010f*(1-a)*ss(0,.1f,a));o[(j*W+i)*3+k]=(uint8_t)cl(a*255+.5f,0,255);}}}
int main(int c,char**v){ // render W H t|f0 f1
 W=atoi(v[1]);H=atoi(v[2]);PS=H/1080.f;int w=W,h=H;for(auto&l:L){l.init(w,h);w=(w+1)/2;h=(h+1)/2;}
 FILE*f=fopen("out/md.bin","rb");fseek(f,0,SEEK_END);size_t n=ftell(f)/4;MD.resize(n);rewind(f);(void)!fread(MD.data(),4,n,f);NF=n/(NA*3);levels();irisPts();vector<uint8_t>o(W*H*3);
 if(string(v[3])=="trk"){for(int i=atoi(v[4]);i<atoi(v[5]);i+=2){frame(i/24.f);printf("%d %.4f %.4f\n",i,LX/W,LY/H);}return 0;}
 if(string(v[3])=="chk"){vector<Pt>A;ACC=&A;Cam q(V(0,0,9),V());auto rep=[&](const char*n,F x0,bool two){double s=0,r=0,y=0,y2=0,mx=0,mid=0;for(auto&a:A){double w=a.c.x;s+=w;r+=w*len(a.p);y+=w*a.p.y;y2+=w*a.p.y*a.p.y;mx=max(mx,w);if(fabsf(a.p.x)<.2f)mid+=w;}printf("%s norm %.4f <r> %.4f <y> %.4f <y2> %.4f maxw %.2f mid %.4f\n",n,s/A.size(),r/s,y/s,y2/s,mx,mid/s);A.clear();};
  cloud(q,5,1500000,1,0,0);rep("1s (exact <r> 1.5, y2 1)",0,0);cloud(q,5,1500000,1,1,0);rep("2p (exact <r> 5, y2 18)",0,0);cloud(q,5,1500000,1,sqrtf(.5f),0);rep("1s+2p (exact <y> 0.7449, y2 9.5)",0,0);molecule(q,5,1500000,1,1.4f,0);rep("H2 HLW R=1.4",0,0);return 0;}
 if(string(v[3])=="lw"){for(int i=0;i<30*24;i++)printf("%.4f\n",pch(i/24.f));return 0;}
 if(string(v[3])=="list"){for(int i=4;i<c;i++){F t=atof(v[i]);auto t0=chrono::steady_clock::now();frame(t);post(o,(int)(t*24));fprintf(stderr,"%.1f:%.1fs ",t,chrono::duration<double>(chrono::steady_clock::now()-t0).count());char b[99];sprintf(b,"out/s_%06.2f.ppm",t);FILE*q=fopen(b,"wb");fprintf(q,"P6 %d %d 255\n",W,H);fwrite(o.data(),1,o.size(),q);fclose(q);}return 0;}
 int a=atoi(v[3]),b=atoi(v[4]);for(int i=a;i<b;i++){frame(i/24.f);post(o,i);fwrite(o.data(),1,o.size(),stdout);}}
