from eng import *
from lab import COMMON
RM=2.6;DEL=np.pi/2
P=Pass(COMMON+'''uniform vec3 cp;uniform mat3 R;uniform vec2 j;uniform float foc,wt,sA,cut,wed,psa,arr,ants,t,amb,trail,wg;
const float RM=2.6,PI=3.14159265,DE=1.5707963;
const vec3 L0=vec3(-6.,8.5,3.),L1=vec3(7.,6.,-5.);const vec3 CYA=vec3(.02,.36,.72),AMB=vec3(.95,.30,.02);
vec3 lamp(vec3 p,vec3 n,vec3 v,float r,vec3 alb,vec3 f0,float s0){vec3 c=vec3(0);for(int i=0;i<2;i++){vec3 l=(i==0?L0:L1)-p,K=(i==0?vec3(1.,.90,.76)*150.*s0:vec3(.5,.66,1.)*55.);float d2=dot(l,l);l/=sqrt(d2);float nl=max(dot(n,l),0.);vec3 h=normalize(l+v);float nh=max(dot(n,h),0.),vh=max(dot(v,h),0.);
 c+=K/d2*nl*(alb/3.14+(f0+(1.-f0)*pow(clamp(1.-vh,0.,1.),5.))*D_(nh,r*r*r*r)*.25/(.25+.75*max(dot(n,v),.05)));}return (c+alb*vec3(.10,.115,.14))*amb;}
float ell(vec3 ro,vec3 rd,vec3 c,vec3 r,mat3 M,out vec3 n){vec3 o=(ro-c)*M/r,d=rd*M/r;float a=dot(d,d),b=dot(o,d),k=dot(o,o)-1.,D=b*b-a*k;if(D<0.)return 1e9;float q=(-b-sqrt(D))/a;n=normalize(M*((o+d*q)/r));return q>0.?q:1e9;}
float cap(vec3 ro,vec3 rd,vec3 a,vec3 b,float r,out vec3 n){vec3 ba=b-a,oa=ro-a;float bb=dot(ba,ba),bd=dot(ba,rd),bo=dot(ba,oa),rdo=dot(rd,oa),oo=dot(oa,oa);float A=bb-bd*bd,B=bb*rdo-bo*bd,C=bb*oo-bo*bo-r*r*bb,h=B*B-A*C;if(h<0.)return 1e9;float q=(-B-sqrt(h))/A,y=bo+q*bd;if(y>0.&&y<bb){n=normalize(oa+q*rd-ba*y/bb);return q>0.?q:1e9;}return 1e9;}
vec3 surf(float s,float ps){float cA=sqrt(max(1.-sA*sA,0.)),f=ps/sA;return vec3(s*sA*sin(f),(RM-s)*cA+.02,s*sA*cos(f));}
// ink arrow in paper coordinates
float sdArrow(vec2 p,vec2 c,vec2 u,float L){vec2 e=p-c;vec2 q=vec2(dot(e,u),abs(dot(e,vec2(-u.y,u.x))));float sh=max(abs(q.x+.12*L)-.38*L*1.,q.y-.035);float hd=max(-(q.x-.24*L),(q.y-(0.5*L-q.x)*.62)*.85);return min(sh,hd);}
vec3 paper(float s,float ps,vec3 base){vec2 u=s*vec2(sin(ps),cos(ps));vec2 g=abs(fract(u/.4+.5)-.5)*.4;float w=.008+.0006*0.;float ln=smoothstep(w+.006,w-.002,min(g.x,g.y));vec3 c=mix(base,vec3(.30,.44,.56),ln*.55);return c;}
void main(){vec2 q=(gl_FragCoord.xy-vec2(960,540)+j)/foc;vec3 rd=normalize(vec3(q,1.)*R),ro=cp,v=-rd;float th=-ro.y/rd.y;vec3 p=ro+rd*th,n=vec3(0,1,0),c;int id=0;float cA=sqrt(max(1.-sA*sA,0.));float S=0.,ps=0.;
 // paper sheet (exactly developable: every stage is a piece of a true cone)
 float hA=RM*cA+.02;float half_=PI-DE*.5*cut;
 for(int k=0;k<2;k++){float tt;if(cA<.004){if(k==1)continue;tt=(.02-ro.y)/rd.y;}else{vec3 o_=ro-vec3(0,hA,0);float a=dot(rd.xz,rd.xz)*cA*cA-rd.y*rd.y*sA*sA,b=dot(o_.xz,rd.xz)*cA*cA-o_.y*rd.y*sA*sA,cc=dot(o_.xz,o_.xz)*cA*cA-o_.y*o_.y*sA*sA,D=b*b-a*cc;if(D<0.)continue;float r1=(-b-sqrt(D))/a,r2=(-b+sqrt(D))/a;tt=k==0?min(r1,r2):max(r1,r2);}
  if(tt<=0.||tt>=th)continue;vec3 e=ro+rd*tt;if(cA>=.004&&e.y>hA)continue;float s=length(e.xz)/sA;float f=atan(e.x,e.z)*sA; if(s>RM)continue;if(abs(f)>half_)continue;
  th=tt;p=e;id=1;S=s;ps=f;vec2 h=e.xz/max(length(e.xz),1e-4);n=normalize(vec3(h.x*cA,sA,h.y*cA));if(dot(n,rd)>0.){n=-n;id=2;}}
 // the wedge that is cut away: slides toward the viewer
 if(cut>.5&&wed<1.){float tt=(.02+.02-ro.y)/rd.y;vec3 e=ro+rd*tt;e.z+=wed*3.2;float s=length(e.xz),f=atan(e.x,e.z);if(s<RM&&abs(f)>PI-DE*.5&&tt<th+.1){th=tt;p=ro+rd*tt;n=vec3(0,1,0);id=3;S=s;ps=f;}}
 // ants
 if(ants>.01)for(int k=0;k<2;k++){float sg=k==0?1.:-1.;float a=psa*sg;vec3 g=surf(1.75,a),hd=normalize(surf(1.75,a+.02*sg)-g),rr=normalize(g-surf(1.4,a));vec3 up=normalize(cross(hd,rr))*sg;if(up.y<0.)up=-up;vec3 bc=g+up*.10;vec3 oc=ro-bc;float bb=dot(oc,rd);if(bb*bb-dot(oc,oc)+.16<0.)continue;
   mat3 M=mat3(hd,up,cross(hd,up));vec3 nn;float tt;
   tt=ell(ro,rd,bc-hd*.155+up*.01,vec3(.105,.07,.075),M,nn);if(tt<th){th=tt;n=nn;id=4;p=ro+rd*tt;}
   tt=ell(ro,rd,bc,vec3(.066,.042,.045),M,nn);if(tt<th){th=tt;n=nn;id=4;p=ro+rd*tt;}
   tt=ell(ro,rd,bc+hd*.118+up*.012,vec3(.056,.05,.058),M,nn);if(tt<th){th=tt;n=nn;id=4;p=ro+rd*tt;}
   vec3 sd=M[2];for(int l=0;l<6;l++){float z=float(l%3)-1.,s2=l<3?1.:-1.;float ph=sin(t*14.+float(l)*3.14159+(s2>0.?0.:3.14159))*.035*trail;vec3 A=bc+hd*z*.035,K=bc+hd*(z*.09+ph*.5)+sd*s2*.10+up*.045,F=g+hd*(z*.15+ph)+sd*s2*.17;tt=cap(ro,rd,A,K,.0085,nn);if(tt<th){th=tt;n=nn;id=4;p=ro+rd*tt;}tt=cap(ro,rd,K,F,.007,nn);if(tt<th){th=tt;n=nn;id=4;p=ro+rd*tt;}}
   for(int l=0;l<2;l++){float s2=l==0?1.:-1.;tt=cap(ro,rd,bc+hd*.16+up*.03,bc+hd*.27+up*.09+sd*s2*.06,.005,nn);if(tt<th){th=tt;n=nn;id=4;p=ro+rd*tt;}}}
 if(id==0){float g=ns(vec3(p.x*.8,p.z*10.,1.))*.6+ns(vec3(p.x*3.,p.z*42.,4.))*.4;vec3 alb=mix(vec3(.035,.020,.013),vec3(.095,.052,.030),g);float r=length(p.xz);float rim=RM*sA;float sh=smoothstep(rim-.1,rim+.35+cA*.9,length(p.xz-vec2(.22+cA*.5,-.18-cA*.25)));float gap=abs(atan(p.x,p.z))>half_/sA&&r<rim?1.:0.;
  float a=mix(.30,1.,sh);if(cut>.5&&gap>.5)a=mix(.55,.95,wed);c=lamp(p,normalize(vec3((g-.5)*.02,1,(g-.5)*.1)),v,.4,alb,vec3(.04),a)*mix(a,1.,.4);}
 else if(id<4){vec3 base=vec3(.80,.78,.72)*(.97+.05*ns(p*vec3(40.)));base=paper(S,ps,base);
  float eg=RM-S;base*=1.-.25*smoothstep(.02,.0,eg);if(id==1){
   vec2 u=S*vec2(sin(ps),cos(ps));
   if(trail>.0){float dd=abs(S-1.75);float dash=step(.5,fract(abs(ps)*1.75/.16));if(abs(ps)<psa-.12)base=mix(base,ps>0.?CYA:AMB,smoothstep(.022,.012,dd)*dash*.9);}
   if(arr>.01)for(int k=0;k<2;k++){float sg=k==0?1.:-1.;float a=psa*sg;vec2 ce=1.02*vec2(sin(a),cos(a));float d=sdArrow(u,ce,vec2(0,1),.62);float dsh=sdArrow(u-vec2(.05,-.05),ce,vec2(0,1),.62);if(abs(ps-a)<1.4){base*=1.-.35*arr*smoothstep(.05,-.03,dsh);base=mix(base,k==0?CYA:AMB,arr*smoothstep(.008,-.008,d));}}
   // contact shadows of ants
   if(ants>.01)for(int k=0;k<2;k++){float a=psa*(k==0?1.:-1.);vec2 e=u-1.75*vec2(sin(a),cos(a))-vec2(.05,-.03);base*=1.-.5*exp(-dot(e,e)/.022);}
   base=mix(base,vec3(.95,.55,.15),wg*step(PI-DE*.5,abs(ps))*.55);
   base*=1.-.35*smoothstep(.02,.0,abs(abs(ps)-(PI-DE*.5))*S)*step(.5,cut+wg);}
  if(id==3)base=mix(base,vec3(.95,.55,.15),.55);
  float s0=1.;vec3 l=normalize(L0-p);if(id==2)s0=.25;c=lamp(p,n,v,.75,base,vec3(.03),s0);if(id==1&&dot(n,l)<0.)c+=vec3(0);if(id==3)c*=1.;}
 else{c=lamp(p,n,v,.26,vec3(.055,.018,.010),vec3(.06),1.)+vec3(.02,.03,.045)*pow(1.-max(dot(n,v),0.),3.);}
 c*=smoothstep(17.,5.,length(p.xz));if(id==3)c=c*(1.-0.);if(isnan(c.x+c.y+c.z)||isinf(c.x+c.y+c.z))c=vec3(0);o=vec4(clamp(c,0.,60.)*wt,0.);}''')
def draw(cam,w,t,sA=1.,cut=0,wed=0.,psa=.12,arr=0.,ants=0.,trail=0.,wg=0.,aa=4,amb=1.):
    if w<.003: return
    add();js=[(-.125,-.375),(.375,-.125),(-.375,.125),(.125,.375)][:aa]
    for j in js: P(fb,j=j,cp=cam.pos,R=cam.R,foc=cam.f,wt=float(w)/len(js),sA=float(sA),cut=float(cut),wed=float(wed),psa=float(psa),arr=float(arr),ants=float(ants),trail=float(trail),wg=float(wg),t=float(t),amb=float(amb))
