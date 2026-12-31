from eng import *
import glob
L_CZ=.95;K_=2*np.pi/.2;ZS=8.4;CZ=.95;CR=.55;D=1.2
_al=np.round(np.arange(0,1.01,.1),2)
_g=np.arctan2(((np.arange(512)+.25)/40-6.4)[None,:],(L_CZ-((np.arange(488)+.25)/40-2.))[:,None])
def _st(a):
    # alpha>1/2 from exact symmetry: psi_a(x) = exp(i delta) psi_(1-a)(-x), delta = polar angle round the coil
    if a<=.5: return np.load(f'cache/st_{a:.3f}.npy')[::2,::2]
    return np.load(f'cache/st_{1-a:.3f}.npy')[::2,1::2][:,::-1]*np.exp(1j*_g)
ST=np.stack([_st(a) for a in _al])
assert len(ST)==11
NC=np.load('cache/st_nc.npy')[::2,::2] if glob.glob('cache/st_nc.npy') else ST[0]
ST=np.concatenate([ST,NC[None]]);nA,nz,nx=ST.shape
T3=ctx.texture3d((nx,nz,nA),2,np.stack([ST.real,ST.imag],-1).astype('f2').tobytes(),dtype='f2');T3.filter=(moderngl.LINEAR,)*2;T3.repeat_x=T3.repeat_y=T3.repeat_z=False
PK={}
def pk(a):
    if a not in PK: PK[a]=np.load('cache/pk_nc.npy' if a=='nc' else f'cache/pk_{a:.2f}.npy',mmap_mode='r')
    return PK[a]
TP2=tex(nx,nz,2)
SX,SY=1440,390;SCR=tex(SX,SY,1,'f4');XS=4.8;YS=1.3
xs=(np.arange(SX)+.5)/SX*2*XS-XS
_iz=int((8.3+2.0)*40);_xf=(np.arange(nx)+.5)/40-6.4
IA=np.array([np.interp(xs,_xf,(abs(ST[i][_iz-1:_iz+2])**2).mean(0)) for i in range(nA)]);NRM=IA[0].max();IA/=NRM;INC=IA[11]/IA[11].max();IA=IA[:11]
_a=_al[:10]*2*np.pi;_c0=IA[:10].mean(0);_c1=np.abs((IA[:10]*np.exp(1j*_a)[:,None]).mean(0))*2;ENV=_c0+_c1;AVG=_c0
def inten(al):
    if al>1.05: return INC
    al=al%1.0;f=al*10;i=min(int(f),10);j=min(i+1,10);u=f-i;return IA[i]*(1-u)+IA[j]*u
yp=lambda y:np.exp(-(np.abs(y)/.95)**6)
def _draws(rng,al,n):
    p=inten(al);c=np.cumsum(p);x=np.searchsorted(c,rng.random(n)*c[-1]);y=rng.uniform(-1.1,1.1,n*2);y=y[rng.random(n*2)<yp(y)][:n]
    while len(y)<n: y=np.r_[y,rng.uniform(-.8,.8,n-len(y))]
    return x+rng.random(n),(y/YS*.5+.5)*SY
def splat(X,Y,w,r=1.3):
    im=np.zeros((SY,SX),'f4');X=np.asarray(X);Y=np.asarray(Y);w=np.broadcast_to(w,X.shape);R=int(np.ceil(r*2))
    ix=X.astype(int);iy=Y.astype(int)
    for a in range(-R,R+1):
        for b in range(-R,R+1):
            g=np.exp(-((ix+a+.5-X)**2+(iy+b+.5-Y)**2)/(r*r));q=(ix+a>=0)&(ix+a<SX)&(iy+b>=0)&(iy+b<SY);np.add.at(im,(iy[q]+b,ix[q]+a),(w*g)[q])
    return im
def live(t,alf,on=1.,rate=170,tau=.9,smooth=.5):
    """steady stream: dots of the last few moments, drawn from the solved pattern at each moment's flux"""
    f=int(round(t*30));X=[];Y=[];W_=[]
    for k in range(int(tau*30*2.2)):
        g=f-k;rg=np.random.default_rng(g+999);n=int(rate*(on(g/30) if callable(on) else on))
        if n<1: continue
        a,b=_draws(rg,alf(g/30),n);X.append(a);Y.append(b);W_.append(np.full(n,np.exp(-k/30/tau)))
    y=(np.arange(SY)+.5)/SY*2*YS-YS;o=on(t) if callable(on) else on
    base=(inten(alf(t))[None,:]*yp(y)[:,None]*smooth*o).astype('f4')
    if X: base=base+splat(np.concatenate(X),np.concatenate(Y),np.concatenate(W_)*.55,1.6)
    SCR.write(base.astype('f4').tobytes())
_BX,_BY=_draws(np.random.default_rng(3),1.1,30000)
def build(n,g=1.,r=2.0,last=None):
    n=int(n);w=np.full(n,g,'f4')
    if last is not None and n: w[-1]+=last
    SCR.write((splat(_BX[:n],_BY[:n],w,r) if n else np.zeros((SY,SX),'f4')).astype('f4').tobytes())
COMMON='''
float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);float r=0.;for(int k=0;k<8;k++){vec3 o_=vec3(k&1,(k>>1)&1,k>>2);vec3 w=mix(1.-f,f,o_);r+=w.x*w.y*w.z*h3(i+o_);}return r;}
float box(vec3 ro,vec3 rd,vec3 lo,vec3 hi,out vec3 n){vec3 i=1./rd,a_=(lo-ro)*i,b=(hi-ro)*i,m=min(a_,b),M=max(a_,b);float t0=max(m.x,max(m.y,m.z)),t1=min(M.x,min(M.y,M.z));n=-sign(rd)*step(m.yzx,m)*step(m.zxy,m);return(t0<t1&&t0>0.)?t0:1e9;}
vec3 strands(vec3 ro,vec3 rd,float ta,float tb,float rr,float t,float px){float s=0.;for(int i=0;i<19;i++){vec2 c=i==0?vec2(0):(i<7?.38*vec2(cos(float(i)*1.0472),sin(float(i)*1.0472)):.74*vec2(cos(float(i)*.5236+.2),sin(float(i)*.5236+.2)));c*=rr;
 vec2 oc=ro.xz-c;float a=dot(rd.xz,rd.xz)+1e-6,q=clamp(-dot(oc,rd.xz)/a,ta,tb);vec3 p=ro+rd*q;float d=length(p.xz-c);float w=max(.012*rr/.55,px*q);float pu=.55+.45*sin(p.y*7.-t*4.+float(i)*2.3);s+=(exp(-d*d/(w*w))*1.6+.030/(1.+d*d/(w*w)/9.)*2.)*pu;}
 return vec3(.62,.22,1.)*s+vec3(.5,.35,.6)*s*s*.12;}
float D_(float nh,float a2){float d=nh*nh*(a2-1.)+1.;return a2/(3.1416*d*d);}
'''
P=Pass(COMMON+'''uniform vec3 cp;uniform mat3 R;uniform vec2 j;uniform float ybot,foc,wt,al,ph,on,ytop,shW,pkt,zc,cutA,cutW,scrG,reveal,t,wallW,amb,inW,floorR;uniform sampler3D T;uniform sampler2D Q,S;
const float CZ=.95,CR=.55,ZS=8.4,FY=-1.75,TAU=6.28318;
const vec3 CYA=vec3(.10,.62,1.),VIO=vec3(.62,.22,1.);
vec2 psi(vec2 p){ // complex amplitude, slowly-varying-in-time part
 if(p.y<-.08){float A=.9*exp(-pow(abs(p.x)/3.2,8.));if(pkt>.5)A*=exp(-(p.y-zc)*(p.y-zc)/4.);else A*=smoothstep(-6.,-2.5,p.y);float f=31.416*(p.y+1.)+min(al,1.)*(al>1.05?0.:1.)*atan(p.x,CZ-p.y);return A*vec2(cos(f),sin(f));}
 vec2 u=vec2(p.x/12.8+.5,(p.y+2.)/12.2);
 return pkt>.5?texture(Q,u).rg:texture(T,vec3(u,(al*10.+.5)/12.)).rg;}
const vec3 L0=vec3(-6.5,8.,-5.),L1=vec3(7.,7.,7.),L2=vec3(0.,9.,13.);
vec3 lamp(vec3 p,vec3 n,vec3 v,float r,vec3 alb,vec3 f0){vec3 c=vec3(0);
 for(int i=0;i<3;i++){vec3 l=(i==0?L0:i==1?L1:L2)-p,K=(i==0?vec3(.62,.78,1.)*52.:i==1?vec3(1.,.72,.48)*30.:vec3(.45,.6,1.)*30.);float d2=dot(l,l);l/=sqrt(d2);float nl=max(dot(n,l),0.);if(nl<=0.)continue;vec3 h=normalize(l+v);float nh=max(dot(n,h),0.),vh=max(dot(v,h),0.);
  c+=K/d2*nl*(alb/3.14+(f0+(1.-f0)*pow(clamp(1.-vh,0.,1.),5.))*D_(nh,r*r*r*r)*.25/(.25+.75*max(dot(n,v),.05)));}
 return c*amb;}
vec3 envm(vec3 d){float a=smoothstep(.55,.95,dot(d,normalize(vec3(-.6,.75,-.4)))),b=smoothstep(.8,.97,dot(d,normalize(vec3(.75,.55,.4))));float s=smoothstep(.02,.0,abs(d.y-.35))*.0;return (vec3(.010,.014,.024)*(1.+d.y)+a*vec3(.35,.45,.62)+b*vec3(.55,.36,.22)+s)*amb;}
float scr(vec2 p){return texture(S,vec2(p.x/9.6+.5,p.y/2.6+.5)).r;}
// light from the glowing screen and sheet on things
vec3 spill(vec3 p,vec3 n){vec3 c=vec3(0);for(int i=0;i<3;i++){vec3 l=vec3(float(i-1)*2.2,0,ZS-.1)-p;float d2=dot(l,l)+.5;c+=CYA*max(dot(n,l),0.)/(d2*sqrt(d2))*scrG*1.0;}
 float dy=abs(p.y)+.25;c+=CYA*shW*.05/dy*(.4+.6*max(-n.y*sign(p.y),0.))*smoothstep(9.,2.,length(p.xz-vec2(0,2)));return c;}
int hit(vec3 ro,vec3 rd,out float th,out vec3 n){th=1e9;int id=0;vec3 nn;float q;n=vec3(0);
 if(wallW>.02){float X=5.*wallW;
 vec3 bl[5]=vec3[5](vec3(-X,-1.05,-.07),vec3(-.99,-1.05,-.07),vec3(1.41,-1.05,-.07),vec3(-1.41,.92,-.07),vec3(-1.41,-1.05,-.07)),bh[5]=vec3[5](vec3(-1.41,1.05,.07),vec3(.99,1.05,.07),vec3(X,1.05,.07),vec3(1.41,1.05,.07),vec3(1.41,-.92,.07));
 vec3 g;if(box(ro,rd,vec3(-X,-1.05,-.071),vec3(X,1.05,.071),g)<1e8||true)for(int i=0;i<5;i++){q=box(ro,rd,bl[i],bh[i],nn);if(q<th){th=q;n=nn;id=1;}}}
 // screen
 q=box(ro,rd,vec3(-4.8,-1.3,ZS),vec3(4.8,1.3,ZS+.08),nn);if(scrG>=0.&&q<th){th=q;n=nn;id=3;}
 q=box(ro,rd,vec3(-4.92,-1.42,ZS+.03),vec3(4.92,1.42,ZS+.16),nn);if(scrG>=0.&&q<th){th=q;n=nn;id=4;}
 // coil
 vec2 oc=ro.xz-vec2(0,CZ);float a=dot(rd.xz,rd.xz),b=dot(oc,rd.xz),c=dot(oc,oc)-CR*CR,d=b*b-a*c;
 if(d>0.){float s=sqrt(d);q=(-b-s)/a;vec3 p=ro+rd*q;float az=atan(p.x,p.z-CZ);float da=abs(mod(az-cutA+3.1416,TAU)-3.1416);bool win=ybot<-3.&&da<cutW&&abs(p.y-1.15)<.62;
  if(q>0.&&q<th&&p.y<ytop&&p.y>ybot&&!win){th=q;n=vec3((p.xz-vec2(0,CZ))/CR,0).xzy;id=2;}
  else if((p.y<ytop+3.||win)&&ybot<-3.){ // inside: far wall
   float ri=CR*.86;float ci=dot(oc,oc)-ri*ri,di=b*b-a*ci;
   if(win&&q>0.&&q<th){ if(di>0.){float qq=(-b+sqrt(di))/a;if(qq<th){vec3 pp=ro+rd*qq;th=qq;n=-vec3((pp.xz-vec2(0,CZ))/ri,0).xzy;id=5;}}else{th=q;n=vec3((p.xz-vec2(0,CZ))/CR,0).xzy;id=6;} }
   if(rd.y<0.){q=(ytop-ro.y)/rd.y;p=ro+rd*q;float r=length(p.xz-vec2(0,CZ));if(q>0.&&q<th&&r<CR){th=q;n=vec3(0,1,0);id=r>ri?6:7;}}}
 }
 q=(FY-ro.y)/rd.y;if(q>0.&&q<th){th=q;n=vec3(0,1,0);id=8;}
 return id;}
vec3 fieldOld(vec3 p){ // glow of trapped flux: vertical strands drifting up
 vec2 q=(p.xz-vec2(0,CZ))/CR;float r=length(q);float a=atan(q.x,q.y);float s=0.;for(int i=0;i<4;i++){float fi=float(i);s+=smoothstep(.10,.0,abs(fract(a/TAU*9.+fi*.37)-.5)*.6)*(.55+.45*sin(p.y*5.-t*3.2+fi*2.+floor(a/TAU*9.+fi*.37)*1.7));}
 return VIO*(.55+.9*s*.4)*on;}
vec3 shade(vec3 ro,vec3 rd,int id,float th,vec3 n,bool refl){vec3 p=ro+rd*th,v=-rd,c=vec3(0);
 if(id==1){float g=ns(vec3(p.x*2.,p.y*70.,p.z*6.));float r=.34+.12*g;vec3 f0=vec3(.36,.39,.44)*(.75+.4*g);c=lamp(p,n,v,r,vec3(.03),f0)+envm(reflect(rd,n))*f0*.8+spill(p,n)*.25;
  float e=min(1.05-abs(p.y),min(abs(abs(p.x)-1.41),abs(abs(p.x)-.99)));c+=vec3(.12,.16,.22)*smoothstep(.022,.0,e)*step(.5,abs(n.z))*amb;
  if(n.z<-.5){float A=length(psi(vec2(p.x,-.1)));c+=CYA*A*A*shW*.22*exp(-p.y*p.y*9.);}}
 else if(id==2){float w=p.y/.062+atan(p.x,p.z-CZ)/TAU;float f=fract(w)*2.-1.;vec3 m=normalize(n*sqrt(max(1.-f*f*.86,.02))+vec3(0,f*.93,0));float o_=1.-pow(abs(f),6.)*.8;vec3 cu=vec3(.96,.50,.28);
  c=(lamp(p,m,v,.27,cu*.05,cu)*.8+envm(reflect(rd,m))*cu*1.1+spill(p,m)*cu*.5+cu*.006*amb)*o_;}
 else if(id==6)c=lamp(p,n,v,.3,vec3(.1,.05,.03),vec3(.96,.5,.28))+vec3(.30,.13,.06)*amb*.5;
 else if(id==5){float f=(fract(p.y/.062)*2.-1.)*smoothstep(.030,.010,th/foc*1.);c=vec3(.085,.040,.024)*(1.-f*f*.7)*amb*(.12+.55*pow(max(dot(n,-rd),0.),2.))+VIO*on*.05*(1.-.6*f*f);}
 else if(id==7)c=vec3(.004)+VIO*on*.10;
 else if(id==3){float I=n.z<-.5?scr(p.xy):0.;c=vec3(.010,.012,.016)*amb+(lamp(p,n,v,.6,vec3(.02),vec3(.03)))*.5;c+=mix(CYA,vec3(.72,.95,1.),smoothstep(.2,1.6,I))*I*1.15*max(scrG,0.);}
 else if(id==4)c=lamp(p,n,v,.4,vec3(.02),vec3(.12))+vec3(.003);
 return c;}
void sheet(vec3 ro,vec3 rd,float th,inout vec3 c,float g){float q=-ro.y/rd.y;if(q<=0.||q>th||shW<=0.)return;vec3 p=ro+rd*q;if(p.z>ZS||abs(p.x)>6.2)return;if(ybot<.0&&length(p.xz-vec2(0,CZ))<CR)return;
 float rs=min(length(p.xz-vec2(1.2,0)),length(p.xz-vec2(-1.2,0)));float K=p.z<0.?1.:sqrt(1.+rs*.9);vec2 z=psi(p.xz)*K;float A=length(z);vec2 e=vec2(cos(ph),-sin(ph));float re=z.x*e.x-z.y*e.y;
 float fw=q/foc/max(abs(rd.y),.05);float soft=smoothstep(.16,.05,fw);
 float cr=mix(.38,pow(clamp(.5+.5*re/(A+1e-4),0.,1.),2.2),soft);float E=smoothstep(6.2,4.6,abs(p.x))*smoothstep(reveal,reveal-.6,p.z);
 float am=min(A,1.6);vec3 k=mix(CYA*.75,vec3(.55,.92,1.),cr*am*.7);vec3 s=k*am*(.05+1.05*cr)*.62;
 // moving highlight from crest slope
 float zz=(z.x*e.y+z.y*e.x);s+=vec3(.5,.75,1.)*pow(clamp(.5-.5*zz/(A+1e-4),0.,1.),10.)*am*.16*soft;
 float gr=clamp(.10/max(abs(rd.y),.05),1.,1.8);
 float cov=clamp(am*.55,0.,.6)*E*shW;c=c*(1.-cov*g)+s*E*shW*g*mix(1.,gr,.3)*(p.z<0.?inW:1.);}
void main(){vec2 q=(gl_FragCoord.xy-vec2(960,540)+j)/foc;vec3 rd=normalize(vec3(q,1.)*R),ro=cp;float th;vec3 n;int id=hit(ro,rd,th,n);vec3 c;
 if(id==8){vec3 p=ro+rd*th;vec3 m=normalize(vec3((ns(p*vec3(3,1,3))-.5)*.012,1,(ns(p*vec3(3,1,3)+9.)-.5)*.012));c=lamp(p,m,-rd,.42,vec3(.012,.014,.018),vec3(.04))*.55;vec3 rr=reflect(rd,m);float t2;vec3 n2;int i2=hit(p,rr,t2,n2);vec3 e=vec3(0);if(i2>0&&i2!=8)e=shade(p,rr,i2,t2,n2,true);else e=envm(rr)*.3;sheet(p,rr,t2,e,1.);
  float fr=.05+.7*pow(1.-max(dot(-rd,m),0.),4.);c+=e*fr*floorR;c*=exp(-max(th-9.,0.)*.09);}
 else if(id>0)c=shade(ro,rd,id,th,n,false);else c=envm(rd)*.25;
 if((id==5||id==6||id==7)&&on>0.)c+=strands(ro-vec3(0,0,CZ),rd,id==7?th:max(th-1.6,0.),id==7?th+2.5:th,CR*.86,t,.7/foc)*on;
 if(th>45.)c=vec3(0);
 sheet(ro,rd,th,c,1.);
 if(isnan(c.x+c.y+c.z)||isinf(c.x+c.y+c.z))c=vec3(0);o=vec4(clamp(c,0.,60.)*wt,0.);}''')
def draw(cam,w=1.,al=0.,ph=0.,on=0.,ytop=30.,sheet=1.,pkt=None,cut=None,scr=1.,reveal=99.,t=0.,wall=1.,amb=1.,inw=.55,floor=1.,ybot=-30.,cutw=1.,aa=2):
    """pkt=(alpha,u in 0..1)"""
    if w<=.003: return
    zc=0.
    if pkt:
        a,u=pkt;M=pk(a);f=np.clip(u,0,1)*(len(M)-1);i=int(f);i2=min(i+1,len(M)-1);TP2.write((M[i]*(1-(f-i))+M[i2]*(f-i)).astype('f2').tobytes())
        zc=-1+(u*(2.7+11.6)-2.7)
    cA=np.arctan2(cam.pos[0],cam.pos[2]-CZ) if cut is None else cut
    add();js=((-.25,-.25),(.25,.25)) if aa==2 else ((0,0),)
    for j in js: P(fb,j=j,cp=cam.pos,R=cam.R,foc=cam.f,wt=float(w)/len(js),al=float(al),ph=float(ph%(2*np.pi)),on=float(on),ytop=float(ytop),shW=float(sheet),pkt=1. if pkt else 0.,zc=float(zc),cutA=float(cA),cutW=.95*float(cutw) if ytop>2 else 0.,scrG=float(scr),reveal=float(reveal),t=float(t),wallW=float(wall),amb=float(amb),inW=float(inw),floorR=float(floor),ybot=float(ybot),T=T3,Q=TP2,S=SCR)
def begin():
    fb.use();ctx.clear(0,0,0,0)
def vis(cam,Pt,ytop=30.):
    """1 where a point is not hidden behind the coil"""
    Pt=np.asarray(Pt,float);d=Pt-cam.pos;o=cam.pos;ox=np.array([o[0],o[2]-CZ]);dx=d[...,[0,2]];a=(dx**2).sum(-1);b=dx@ox;c=ox@ox-CR**2;q=b*b-a*c
    s=(-b-np.sqrt(np.maximum(q,0)))/a;y=o[1]+s*d[...,1];return np.where((q>0)&(s<.985)&(s>0)&(y<ytop),0.,1.)
