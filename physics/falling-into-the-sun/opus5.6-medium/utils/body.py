from sunsh import *
BODY=Pass(NO.replace('\nfloat N2','\nuniform sampler2D nz;\nfloat N2',1)+'''
uniform sampler2D g0;uniform float f,mode,sinA,vis,fogm,trm,rx;uniform vec3 ro,L,Lc,amb,fogc,gl;uniform mat3 cam;uniform vec3 J[14];uniform vec4 bs;uniform vec3 up;
float cap(vec3 p,vec3 a,vec3 b,float r1,float r2){vec3 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return length(pa-ba*h)-mix(r1,r2,h);}
float box(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float cyl(vec3 p,float r,float h,float e){vec2 d=abs(vec2(length(p.xz),p.y))-vec2(r,h)+e;return min(max(d.x,d.y),0.)+length(max(d,0.))-e;}
vec2 U(vec2 a,vec2 b){return a.x<b.x?a:b;}
vec2 limb(vec3 p,vec3 a,vec3 b,vec3 c,float r1,float r2,float r3){float d=smin(cap(p,a,b,r1,r2),cap(p,b,c,r2*1.03,r3),.05);
 float w=.0045*sin(38.*length(p-b))*smoothstep(.2,.02,length(p-b));return vec2(d+w,1.);}
vec2 man(vec3 p){ // y up, z front
 vec2 r=vec2(smin(box(p-vec3(0,.28,0),vec3(.215,.27,.145),.12),box(p-vec3(0,-.03,0),vec3(.18,.13,.135),.11),.12),1.);
 r=U(r,vec2(box(p-vec3(0,.33,-.25),vec3(.205,.33,.13),.05),2.));
 r=U(r,vec2(box(p-vec3(0,.33,.165),vec3(.12,.085,.05),.02),2.));
 vec3 h=p-vec3(0,.74,.01);float hd=length(h/vec3(1.,1.06,1.04))-.172;
 r=U(r,vec2(hd,3.));
 float v=max(length((h-vec3(0,-.005,.035))/vec3(1.,1.02,1.))-.158,-(h.z-.045+abs(h.y)*.10));r=U(r,vec2(v,4.));
 r=U(r,vec2(length(vec2(length((p-vec3(0,.575,0)).xz)-.125,p.y-.575))-.028,5.));
 r=U(r,limb(p,J[0],J[1],J[2],.092,.075,.062));r=U(r,limb(p,J[3],J[4],J[5],.092,.075,.062));
 r=U(r,limb(p,J[6],J[7],J[8],.115,.092,.082));r=U(r,limb(p,J[9],J[10],J[11],.115,.092,.082));
 for(int k=0;k<2;k++){vec3 a=J[k*3+1],b=J[k*3+2],d=normalize(b-a);r=U(r,vec2(cap(p,b,b+d*.028,.068,.066),5.));
  float g=cap(p,b+d*.05,b+d*.13,.05,.05);vec3 s=normalize(cross(d,vec3(.2,1,.3)));for(int i=0;i<4;i++){float o=(float(i)-1.5)*.03;g=smin(g,cap(p,b+d*.13+s*o,b+d*.215+s*o*1.35-vec3(0,.02,0),.019,.016),.012);}
  g=smin(g,cap(p,b+d*.07+s*.04,b+d*.14+s*.10,.022,.018),.02);r=U(r,vec2(g,6.));
  vec3 kn=J[k*3+7],q=J[k*3+8],e=normalize(q-kn),fw=normalize(cross(vec3(1,0,0),e));if(dot(fw,vec3(0,-.3,1))<0.)fw=-fw;
  r=U(r,vec2(smin(cap(p,q-e*.03,q+e*.10,.088,.086),cap(p,q+e*.115-fw*.03,q+e*.125+fw*.15,.07,.062),.05),6.));}
 return r;}
vec2 hand(vec3 p){ // first-person glove: arm along +z, palm facing the viewer's left/down
 vec2 r=vec2(cap(p,vec3(0,0,-.5),vec3(0,0,-.09),.078,.062)+.003*sin(p.z*120.)*smoothstep(-.12,-.3,p.z),1.);r=U(r,vec2(cap(p,vec3(0,0,-.085),vec3(0,0,-.06),.068,.066),5.));
 float g=box(p-vec3(0,0,.015),vec3(.052,.022,.062),.021);
 for(int i=0;i<4;i++){float x=(float(i)-1.5)*.0265,ln=i==0?.82:i==1?.97:i==2?1.:.78;float sp=x*.35;vec3 a=vec3(x,.002,.065),b=a+vec3(sp*.5,.006,.042*ln),c=b+vec3(sp*.4,-.002,.032*ln),d=c+vec3(sp*.3,-.010,.026*ln);
  float q=smin(cap(p,a,b,.0145,.0138),cap(p,b,c,.0138,.0128),.004);q=smin(q,cap(p,c,d,.0128,.0112),.004);g=smin(g,q,.010);}
 vec3 a=vec3(rx*.040,-.004,-.012),b=vec3(rx*.074,-.004,.030),c=vec3(rx*.092,0,.066);g=smin(g,smin(cap(p,a,b,.021,.0165),cap(p,b,c,.0165,.0132),.006),.018);
 return U(r,vec2(g,6.));}
vec2 thumb(vec3 p){float d=smin(cap(p,vec3(0,-.09,0),vec3(0,-.028,.001),.0125,.0108),cap(p,vec3(0,-.028,.001),vec3(0,.0,.0005),.0108,.0098),.01);d=smin(d,length((p-vec3(0,-.001,-.002))/vec3(1.08,1.5,.9))-.0098,.008);d+=.00035*sin(p.y*900.)*smoothstep(.004,.0,abs(p.y+.030))*step(0.,p.z);
 vec3 n=p-vec3(0,.0045,.0036);float nl=max(length(n/vec3(1.,1.25,.86))-.0082,length(max(abs(p.xy-vec2(0,.0038))-vec2(.0048,.0072),0.))-.0022);d=max(d,-(nl-.0006)*step(0.,p.z)*0.+d);
 return U(vec2(d,10.),vec2(nl,11.));}
vec2 probe(vec3 p){vec2 r=vec2(cyl(p-vec3(0,1.25,0),1.15,.057,.03),12.);r=U(r,vec2(cyl(p-vec3(0,.95,0),.55,.2,.02),13.));vec3 q=p;float a=atan(q.z,q.x),n=6.2832/6.;a=mod(a+n*.5,n)-n*.5;q.xz=length(q.xz)*vec2(cos(a),sin(a));
 r=U(r,vec2(max(q.x-.48,abs(p.y)-.72)-.01,14.));vec3 s=p;s.x=abs(s.x);s.x-=.55;s.y+=.15;float c=cos(-1.1),k=sin(-1.1);s.xy=mat2(c,-k,k,c)*s.xy;r=U(r,vec2(box(s-vec3(.42,0,0),vec3(.42,.025,.33),.01),15.));
 r=U(r,vec2(cap(p,vec3(0,-.7,0),vec3(0,-2.1,0),.02,.012),13.));for(int i=0;i<4;i++){float w=.785+1.571*float(i);r=U(r,vec2(cap(p,vec3(cos(w)*.6,1.05,sin(w)*.6),vec3(cos(w)*2.1,.75,sin(w)*2.1),.018,.012),13.));}return r;}
vec2 map(vec3 p){if(mode<.5)return man(p);if(mode<1.5)return vec2(length(p)-.42,7.);if(mode<2.5){vec3 q=p;float k=1.-.35*(q.y+.12);q.xz*=1./k;return vec2(box(q,vec3(.46,.13,.2),.03)*.8,8.);}if(mode<3.5)return hand(p);if(mode<4.5)return thumb(p);return probe(p);}
vec3 nor(vec3 p,float e){vec2 h=vec2(1,-1)*e;return normalize(h.xyy*map(p+h.xyy).x+h.yyx*map(p+h.yyx).x+h.yxy*map(p+h.yxy).x+h.xxx*map(p+h.xxx).x);}
void main(){vec2 s=(uv-.5)*vec2(1920,1080);vec3 rd=normalize(cam*vec3(s,f));o=vec4(0);
 vec3 oc=ro-bs.xyz;float b=dot(oc,rd),c=dot(oc,oc)-bs.w*bs.w,h=b*b-c;if(h<0.)return;h=sqrt(h);float t=max(-b-h,0.),te=-b+h;float cov=0.;float px=1./f;vec2 m;bool hit=false;float mn=1e9,mt=0.;
 for(int i=0;i<110;i++){m=map(ro+rd*t);float w=m.x/(px*t);if(w<mn){mn=w;mt=t;}if(m.x<px*t*.35){hit=true;break;}t+=m.x*.9;if(t>te)break;}
 if(!hit){if(mn>1.)return;t=mt;m=map(ro+rd*t);cov=1.-clamp(mn,0.,1.);}else cov=1.;
 vec3 p=ro+rd*t;float sc=mode>3.5&&mode<4.5?.05:1.;vec3 n=nor(p,max(.0012*sc,px*t*.6));float id=m.y;
 vec3 al=vec3(.80,.81,.83);float sp=.12,gs=18.;float fab=0.;
 if(id<1.5||abs(id-6.)<.1){float wr=N3(p*vec3(26,34,26))*.6+N3(p*61.)*.4;vec3 g=vec3(N3(p*30.+.2)-N3(p*30.-.2),N3(p*30.+vec3(.2,.5,.1))-N3(p*30.-vec3(.2,.1,.4)),N3(p*30.+vec3(9.))-N3(p*30.+vec3(9.3)));n=normalize(n+g*(id<1.5?.34:.16));al*=.88+.2*wr;}
 if(id>1.5&&id<2.5){al=vec3(.72,.73,.76);if(p.z<-.2){vec2 q=abs(fract(p.xy*vec2(4.6,3.1)+.5)-.5);al*=.75+.25*smoothstep(.02,.035,min(q.x,q.y));}else{al=vec3(.35,.37,.4);vec2 q=fract(p.xy*vec2(28.,28.))-.5;if(length(q)<.28)al=mod(floor(p.x*28.),3.)<1.?vec3(.8,.2,.1):vec3(.75);}}
 if(abs(id-3.)<.1){sp=.5;gs=60.;} if(abs(id-5.)<.1){al=vec3(.50,.53,.58);sp=.9;gs=40.;}
 if(abs(id-6.)<.1){al=vec3(.62,.64,.68);if(mode<.5&&p.y<-.4)al=vec3(.5,.52,.56);}
 if(id<1.5&&mode<.5){float bnd=min(abs(length(p-J[1])-.09),abs(length(p-J[4])-.09));if(bnd<.022)al=vec3(.85,.16,.05);}
 if(id<1.5&&mode>2.5&&abs(p.z+.27)<.02)al=vec3(.85,.16,.05);
 float nl=dot(n,L),E=mix(max(nl,0.),.5+.5*nl,sinA*sinA);
 float ao=1.;for(int i=1;i<4;i++){float d=.035*float(i)*sc;ao-=(d-map(p+n*d).x)*(3.2/float(i))/sc*.9;}ao=clamp(ao,.12,1.);
 float sh=1.;if(sinA<.75&&mode<3.5||mode>4.5){float tt=.03;for(int i=0;i<22;i++){float d=map(p+n*.012+L*tt).x;sh=min(sh,d*9./tt+.0);tt+=clamp(d,.02,.25);if(d<.002||tt>2.5)break;}sh=clamp(sh,0.,1.);sh=mix(sh,1.,sinA*sinA);}
 vec3 H=normalize(L-rd);float fr=pow(1.-clamp(dot(n,-rd),0.,1.),5.);
 vec3 col=al*(Lc*E*ao*sh+amb*ao*(.6+.4*dot(n,up)))+sp*Lc*pow(max(dot(n,H),0.),gs)*sh*.5+fr*(.25*amb+.35*Lc*smoothstep(-.4,.6,nl)*sh);
 if(abs(id-4.)<.1||id>6.5&&id<8.5){ // mirror materials: reflect the Sun
  vec3 r=reflect(rd,n);float ca=sqrt(max(1.-sinA*sinA,0.)),cd=dot(r,L);vec3 X=normalize(cross(L,abs(L.y)<.9?vec3(0,1,0):vec3(1,0,0))),Y=cross(X,L);vec2 q=vec2(dot(r,X),dot(r,Y))/max(cd+.15,.12);
  float gg=mode>.5?.4:textureLod(g0,q*2.4+.3,1.5).r*.8;float on=mode>.5?smoothstep(-.9,1.,cd):smoothstep(ca-.004-.03*sinA,ca+.004+.03*sinA,cd);vec3 env=Lc*on*(sinA>.5?(.62+.24*gg)*(.5+.5*smoothstep(ca,1.,cd)):1.6)+Lc*.10*exp(-max(ca-cd,0.)*(sinA>.5?9.:16.))+amb*(.5+.5*dot(r,up))*1.3;
  vec3 ti=abs(id-4.)<.1?mix(vec3(.95,.60,.22)*.75,vec3(1.),fr)*vis:id<7.5?vec3(.13,.135,.15):vec3(1.,.72,.26);col=ti*env+ (id>6.5?(id<7.5?vec3(.05,.05,.055):vec3(.10,.06,.02))*(Lc*E+amb):vec3(.012,.012,.02)*0.);if(id<7.5&&id>6.5)col*=.8+.35*fbm(p.xy*9.+p.z*7.);}
 if(id>9.5&&id<11.5){vec3 sk=vec3(.80,.50,.38);float w=.5+.5*nl;vec3 d=vec3(pow(w,1.2),pow(w,1.9),pow(w,2.4));if(id>10.5){sk=vec3(.95,.70,.62);float lu=smoothstep(.0012,.0,length((p.xy-vec2(0,-.0035))/vec2(1.3,.8))-.0028);sk=mix(sk,vec3(.98,.88,.83),lu*.7);sk=mix(sk,vec3(1.),smoothstep(.0088,.0102,p.y)*.6);}else sk*=.92+.12*N3(p*2400.);
  col=sk*(Lc*d*ao+amb*ao)+Lc*pow(max(dot(n,H),0.),id>10.5?70.:22.)*(id>10.5?.35:.10)+fr*.3*Lc*w;}
 if(id>11.5){al=id<12.5?(p.y>1.25?vec3(.92):vec3(.12)):id<13.5?vec3(.55,.56,.6):id<14.5?vec3(.62,.50,.24):vec3(.05,.07,.18);col=al*(Lc*max(nl,0.)*sh+amb*ao*1.6)+fr*.2*amb*6.;if(id>13.5&&id<14.5)col*=.7+.5*N3(p*14.);}
 col+=gl*(.25+1.6*pow(N3(p*7.+vec3(0,-rx,0)),2.)+.9*pow(1.-clamp(dot(n,-rd),0.,1.),2.));
 float fg=exp(-t*fogm);col=mix(fogc,col,fg);
 float a=cov*trm;o=vec4(col*a,a);}''')
import sunsh as _s
def _ens():
    if _s._g[0] is None: gran(3.3)
def pose(k=0.,t=0.,sp=1.):
    """k 0 = skydiver spread, 1 = standing relaxed, 2 = lying back afloat, 3 = curled drift"""
    s=lambda a,b:.03*np.sin(t*a+b)*sp
    def side(x,i):
        S=[x*.235,.45,0]
        P={0:([x*.50,.52+s(1.3,i),.10],[x*.70,.70+s(1.7,i+1),.24],[x*.105,-.10,0],[x*.20,-.50+s(1.1,i),.16+s(1.4,i)],[x*.25,-.80,-.18+s(1.2,i*2)]),
           1:([x*.33,.18,-.02],[x*.36,-.09,.08],[x*.10,-.10,0],[x*.115,-.50,.03],[x*.125,-.88,-.01]),
           2:([x*.52,.40+s(.8,i),-.05],[x*.78,.44+s(.7,i+1),.02],[x*.105,-.10,0],[x*.17,-.50,.07+s(.7,i)],[x*.21,-.88,.02+s(.8,i*2)]),
           3:([x*.40,.24+s(.6,i),.18],[x*.30,.10+s(.5,i),.42],[x*.11,-.10,.02],[x*.17,-.30+s(.5,i),.36],[x*.17,-.66,.14+s(.6,i)])}
        a=P[int(k)];b=P[min(int(k)+1,3)];u=k-int(k);return [S]+[list(np.array(p)*(1-u)+np.array(q)*u) for p,q in zip(a,b)]
    l,r=side(1,0),side(-1,2);return np.array([l[0],l[1],l[2],r[0],r[1],r[2],l[3],l[4],l[5],r[3],r[4],r[5],[0,0,0],[0,0,0]],'f4')
def rot(ax,ay,az):
    a,b,c=np.radians([ax,ay,az]);X=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]);Y=np.array([[np.cos(b),0,np.sin(b)],[0,1,0],[-np.sin(b),0,np.cos(b)]]);Z=np.array([[np.cos(c),-np.sin(c),0],[np.sin(c),np.cos(c),0],[0,0,1]]);return Y@X@Z
BS={0:(0,.05,0,1.35),1:(0,0,0,.45),2:(0,0,0,.62),3:(0,0,-.12,.48),4:(0,-.04,0,.07),5:(0,0,0,2.7)}
def body(mode,pos,R,dist_cam=None,fov=40,L=(0,-1,0),sinA=1.,Lc=(1,1,1),amb=(.02,.03,.05),vis=1.,fog=(0,(0,0,0)),a=1.,k=0.,t=0.,camR=None,glow=(0,0,0),up=(0,1,0),rx=1.,J=None):
    """camera at origin looking down camR[:,2]; pos/R place the body; all light directions in the same frame"""
    camR=np.eye(3)*[1,1,1] if camR is None else camR;R=np.asarray(R,float);ro=R.T@(-np.asarray(pos,float))
    L=np.asarray(L,float);L=L/np.linalg.norm(L);_ens()
    fb.use();add();p=BODY.p
    if 'J' in p: p['J'].write((pose(k,t) if J is None else np.asarray(J,'f4'))[:p['J'].array_length].tobytes())
    BODY(fb,nz=nz,g0=gt[0],f=float(540/np.tan(np.radians(fov/2))),mode=float(mode),sinA=float(sinA),vis=float(vis),fogm=float(fog[0]),fogc=tuple(fog[1]),trm=float(a),ro=ro,L=R.T@L,Lc=tuple(Lc),amb=tuple(amb),gl=tuple(glow),cam=(R.T@camR),bs=BS[mode],up=R.T@np.asarray(up,float),rx=float(rx))
