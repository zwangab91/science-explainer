uniform vec3 C;uniform mat3 R;uniform float F,time,lid,drw,apv,key,amb0,vig;uniform vec2 jit;
uniform vec3 AP;uniform float AR; // apple centre, spin
uniform int nm;uniform vec4 mp[20];uniform vec4 ma[20];uniform vec4 mb[20];uniform vec4 mc[20]; // pos r | colA glow | colB blades | tilt axis, clearness
uniform sampler2D wd,top,lin;
const float HX=15.,HZ=10.5,HH=6.,IX=13.8,IZ=9.3,VY=5.3;
const vec3 LK=normalize(vec3(-.62,.80,.30));
float h1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
vec3 env(vec3 d){ // dim room with a tall window (key), a warm lamp on the right, a cool strip behind
 vec3 c=mix(vec3(.010,.009,.010),vec3(.030,.034,.048),smoothstep(-.2,1.,d.y));
 vec3 u=normalize(cross(LK,vec3(0,1,0))),v=cross(u,LK);float z=dot(d,LK);
 if(z>0.){vec2 q=vec2(dot(d,u),dot(d,v))/z;vec2 a=smoothstep(vec2(.34,.46),vec2(.28,.40),abs(q));float w=a.x*a.y;w*=1.-.93*max(smoothstep(.030,.016,abs(q.x)),smoothstep(.030,.016,abs(abs(q.y)-.0)));c+=w*vec3(9.,8.3,7.2)*key;c+=vec3(.20,.19,.18)*key*.5*exp(-dot(q,q)*1.6);}
 float l=smoothstep(.955,.985,dot(d,normalize(vec3(.86,.32,.40))));c+=l*vec3(3.0,1.7,.75);
 float s=smoothstep(.10,.05,abs(d.y-.42))*smoothstep(.55,.25,abs(d.x-.15))*step(d.z,0.);c+=s*vec3(.5,.7,1.1);
 return c;}
vec4 wood(vec2 p,float lod){return textureLod(wd,p/38.,lod);}
vec2 sph(vec3 o,vec3 d,vec4 s){vec3 q=o-s.xyz;float b=dot(q,d),c=dot(q,q)-s.w*s.w,h=b*b-c;if(h<0.)return vec2(1e9,-1e9);h=sqrt(h);return vec2(-b-h,-b+h);}
vec2 box(vec3 o,vec3 id,vec3 a,vec3 b,out int ax){vec3 t0=(a-o)*id,t1=(b-o)*id;vec3 l=min(t0,t1),h=max(t0,t1);float n=max(max(l.x,l.y),l.z),f=min(min(h.x,h.y),h.z);ax=l.x>=n?0:l.y>=n?1:2;return n<f&&f>0.?vec2(n,f):vec2(1e9,-1e9);}
// apple: surface of revolution, five soft lobes
float apd(vec3 p){float r=length(p.xz),a=atan(p.z,p.x);float lob=1.+.018*cos(5.*a)*smoothstep(1.,-3.,p.y);float w=1.+.075*p.y/3.2-.02*p.y*p.y/9.;vec2 q=vec2(r/(w*lob),p.y);q.y-=.10*smoothstep(3.,0.,r)*sign(p.y)*0.;vec2 e=vec2(abs(q.x-1.02),q.y);if(q.x<1.02)e.x=(1.02-q.x)*1.35;float d=length(e*vec2(1.,.80))-2.68;return d*.80;}
float stem(vec3 p){vec3 q=p-vec3(0,2.35,0);q.x-=.16*max(q.y,0.)*max(q.y,0.);float h=clamp(q.y,0.,2.0);return (length(q-vec3(0,h,0))-(.085+.05*smoothstep(1.5,2.,h)))*.85;}
float apple(vec3 o,vec3 d,out float m){m=0.;vec2 b=sph(o,d,vec4(AP,4.6));if(apv<.5||b.y<0.)return 1e9;float t=max(b.x,0.);
 for(int i=0;i<40;i++){vec3 p=o+d*t-AP;float a=apd(p),s=stem(p),e=min(a,s);if(e<.004){m=a<s?1.:2.;return t;}t+=e;if(t>b.y)break;}return 1e9;}
vec3 apn(vec3 p){vec2 e=vec2(.02,0);return normalize(vec3(apd(p+e.xyy)-apd(p-e.xyy),apd(p+e.yxy)-apd(p-e.yxy),apd(p+e.yyx)-apd(p-e.yyx)));}
mat2 rt(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
vec3 toLid(vec3 p,float w){p-=vec3(0,HH,-HZ)*w;p.yz=rt(-lid)*p.yz;return p;}
float ssph(vec3 p,vec3 L,vec4 s,float k){vec3 q=p-s.xyz;float b=dot(q,L);if(b>0.)return 1.;float D=sqrt(max(dot(q,q)-b*b,0.))-s.w;return smoothstep(-.6,1.,D/(k*max(-b,.3))*1.);}
float sbox(vec3 p,vec3 L,vec3 a,vec3 b,float k){ // soft shadow of a box: closest approach by sampling the slab interval
 vec3 il=1./L;int ax;vec2 t=box(p,il,a,b,ax);vec3 c=.5*(a+b),h=.5*(b-a);float r=1.;
 float u=max(dot(c-p,L),.0);for(int i=0;i<4;i++){vec3 q=abs(p+L*u-c)-h;float d=length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.);r=min(r,smoothstep(-1.,1.,d/(k*max(u,.4))));vec3 w=clamp(p+L*u,a,b);u=max(dot(w-p,L),0.);}
 if(t.y>0.&&t.x<1e8)r=min(r,.5);
 return r;}
float shad(vec3 p,vec3 n,bool inside,out vec3 tint){float s=1.;tint=vec3(1);p+=n*.03;
 if(apv>.5)s*=ssph(p,LK,vec4(AP+vec3(0,-.1,0),3.45),.16);
 if(!inside&&p.y<HH-.02)s*=sbox(p,LK,vec3(-HX,0.,-HZ),vec3(HX,HH,HZ),.16);
 if(lid>.03){vec3 q=toLid(p,1.),l=toLid(LK,0.);s*=sbox(q,l,vec3(-HX,0.,0.),vec3(HX,1.2,2.*HZ),.16);}
 for(int i=0;i<nm;i++){float k=ssph(p,LK,mp[i],.16);tint*=mix(ma[i].rgb*.30+.16,vec3(1),k);}
 return s;}
float aosph(vec3 p,vec3 n,vec4 s){vec3 q=s.xyz-p;float d2=dot(q,q);float c=dot(n,q)/sqrt(d2);return clamp((c*.8+.2),0.,1.)*min(s.w*s.w/d2,1.);}
float occ(vec3 p,vec3 n){float a=0.;for(int i=0;i<nm;i++)a+=aosph(p,n,mp[i])*.55;if(apv>.5)a+=aosph(p,n,vec4(AP,3.5))*.95;
 if(p.y<HH-.1&&n.y>.5&&p.y<.5){vec2 q=max(abs(p.xz)-vec2(HX,HZ),0.);a+=.62*exp(-length(q)*.42);}return clamp(1.-a,0.05,1.);}
vec3 diff(vec3 p,vec3 n,vec3 alb,bool ins,float soft){vec3 ti;float s=shad(p,n,ins,ti);float d=max((dot(n,LK)+soft)/(1.+soft),0.);float o=occ(p,n);
 vec3 c=vec3(2.3,2.05,1.75)*key*d*s*ti;c+=amb0*o*mix(vec3(.10,.075,.055),vec3(.17,.20,.27),.5+.5*n.y);c+=.30*vec3(1.,.55,.25)*max(dot(n,normalize(vec3(.8,.35,.45))),0.)*o;
 for(int i=0;i<nm;i++)if(ma[i].a>.01){vec3 q=mp[i].xyz-p;float r2=dot(q,q);c+=ma[i].rgb*ma[i].a*1.6*max(dot(n,q)/sqrt(r2)*.7+.3,0.)/(r2*.6+.8);}
 return alb*c;}
struct Hit{float t;vec3 p,n,alb;float m,rough,spec;int id;bool ins;}; // m metal, id: 0 none 1 wood/other 2 marble 3 apple
Hit scene(vec3 o,vec3 d,float pa,bool withm){Hit h;h.t=1e9;h.id=0;h.m=0.;h.rough=.3;h.spec=.04;h.ins=false;h.alb=vec3(0);h.n=vec3(0,1,0);vec3 id=1./d;int ax;
 float tt=-o.y*id.y;if(tt>0.&&tt<300.){h.t=tt;h.id=1;h.p=o+d*tt;h.n=vec3(0,1,0);float lod=log2(max(tt*pa*44./max(-d.y,.12),1.));vec4 w=wood(h.p.xz+vec2(7,11),lod);h.alb=pow(w.rgb,vec3(1.18))*.50;h.rough=.22+.2*(1.-w.a);h.spec=.045;
  float pl=abs(fract(h.p.z/14.+.31)-.5)*14.;h.alb*=1.-.75*smoothstep(.09,.03,abs(pl-7.));}
 vec2 b=box(o,id,vec3(-HX,.0,-HZ),vec3(HX,HH,HZ),ax);
 if(b.x<h.t&&b.x>0.){float t=b.x;vec3 p=o+d*t;vec3 n=vec3(0);bool ok=true;bool ins=false;vec3 alb;float met=0.,rg=.25,sp=.05;
  if(ax==1){n.y=1.;if(abs(p.x)<IX&&abs(p.z)<IZ){ins=true;float tv=(VY-o.y)*id.y;vec3 q=o+d*tv;vec3 a2=(sign(d)*vec3(IX,0,IZ)-o)*id;float tw=min(a2.x,a2.z);
     if(tw<tv){t=tw;p=o+d*t;n=a2.x<a2.z?vec3(-sign(d.x),0,0):vec3(0,0,-sign(d.z));alb=wood(vec2(p.x+p.z,p.y*3.),0.).rgb*.6;rg=.5;}
     else{t=tv;p=q;n=vec3(0,1,0);float lod=log2(max(t*pa*100./max(-d.y,.15),1.))-.6;vec4 c=textureLod(top,(p.xz+vec2(IX,IZ))/vec2(2.*IX,2.*IZ),lod);alb=c.rgb;met=c.a;rg=.28;sp=.02;
      vec2 g=vec2(1e9);for(int i=0;i<5;i++){float cx=i==0?-10.4:i==1?-6.2:i==2?-2.:i==3?3.6:9.7;if(abs(p.x-cx)<1.4){if(i==4)g=vec2(cx,-.1);else{float r=clamp(floor((p.z+6.7)/3.98+.5),0.,3.);g=vec2(cx,-6.7+3.98*r);}}}
      if(distance(p.xz,g)<1.252){vec4 s=vec4(g.x,VY+.35,g.y,1.3);vec2 k=sph(o,d,s);t=k.y;p=o+d*t;n=-(p-s.xyz)/s.w;alb=vec3(.012,.030,.052)*.9*(.35+.65*smoothstep(-1.3,-.2,p.y-s.y));met=0.;}}
   }else alb=wood(abs(p.x)>IX&&abs(p.x)-IX>abs(p.z)-IZ?p.zx*1.3+3.:p.xz*1.3,log2(max(t*pa*55.,1.))).rgb*1.25;}
  else{n[ax]=-sign(d[ax]);vec2 q=ax==0?p.zy:p.xy;alb=wood(q*1.3+vec2(ax*9,20.),log2(max(t*pa*55.,1.))).rgb*1.15;
   if(ax==2&&d.z<0.){vec2 e=abs(p.xy-vec2(0,2.4))-vec2(11.,1.45);float s=abs(max(e.x,e.y));alb*=mix(1.,.08,smoothstep(.09,.03,s));if(drw>.01&&max(e.x,e.y)<0.)alb=vec3(0);}
  }
  if(!ins){ // bevelled edges
   vec3 q=vec3(HX,HH,HZ)-abs(p);q.y=HH-p.y;vec3 e=1.-smoothstep(0.,.28,q);e[ax]=0.;n=normalize(n+e*vec3(sign(p.x),1.,sign(p.z))*.95);
   if(ins==false){vec3 k=vec3(HX-abs(p.x),HH-p.y,HZ-abs(p.z));float cr=k.x<2.2&&k.z<2.2&&k.y<2.2?1.:0.;if(cr>.5&&(k.x+k.z+k.y<2.5)){met=1.;alb=vec3(.80,.52,.20);rg=.22;}}}
  h.t=t;h.p=p;h.n=n;h.alb=alb;h.m=met;h.rough=rg;h.spec=sp;h.ins=ins;h.id=1;}
 if(drw>.01){b=box(o,id,vec3(-10.9,1.,HZ-1.),vec3(10.9,3.8,HZ+drw),ax);if(b.x<h.t&&b.x>0.){vec3 p=o+d*b.x,n=vec3(0);n[ax]=-sign(d[ax]);h.t=b.x;h.p=p;h.id=1;h.ins=false;h.m=0.;h.rough=.25;h.spec=.05;h.alb=wood(p.xy*1.3+vec2(18,20),1.).rgb*1.15;h.n=n;if(ax==1&&p.z<HZ+drw-.6&&abs(p.x)<10.3){h.alb=vec3(.0004);h.spec=0.;}}}
 {vec4 s=vec4(0,2.4,HZ+drw+.42,.42);vec2 k=sph(o,d,s);if(k.x>0.&&k.x<h.t){h.t=k.x;h.p=o+d*k.x;h.n=(h.p-s.xyz)/s.w;h.id=1;h.m=1.;h.alb=vec3(.80,.52,.20);h.rough=.12;h.ins=false;}}
 {vec3 lo=toLid(o,1.),ld=toLid(d,0.);b=box(lo,1./ld,vec3(-HX,0.,0.),vec3(HX,1.2,2.*HZ),ax);if(b.x<h.t&&b.x>0.){vec3 p=lo+ld*b.x,n=vec3(0);n[ax]=-sign(ld[ax]);float met=0.,rg=.25;vec3 alb;float lod=log2(max(b.x*pa*100./max(abs(ld.y),.15),1.));
   if(ax==1&&ld.y>0.&&abs(p.x)<IX&&abs(p.z-HZ)<IZ){vec4 c=textureLod(lin,vec2((p.x+IX)/(2.*IX),1.-(p.z-HZ+IZ)/(2.*IZ)),lod);alb=c.rgb;met=c.a;h.spec=.02;h.ins=true;}
   else{vec2 q=ax==1?p.xz:ax==0?p.zy:p.xy;alb=wood(q*1.3+vec2(5,31),log2(max(b.x*pa*55.,1.))).rgb*1.25;h.spec=.05;h.ins=false;vec3 k=vec3(HX-abs(p.x),min(p.y,1.2-p.y),min(p.z,2.*HZ-p.z));vec3 e=1.-smoothstep(0.,.2,k);e[ax]=0.;n=normalize(n+e*vec3(sign(p.x),sign(p.y-.6),sign(p.z-HZ))*.9);}
   h.t=b.x;h.p=o+d*b.x;n.yz=rt(lid)*n.yz;h.n=n;h.alb=alb;h.m=met;h.rough=rg;h.id=1;}}
 float am;float at=apple(o,d,am);if(at<h.t){h.t=at;h.p=o+d*at;vec3 q=h.p-AP;h.id=3;h.m=0.;h.spec=.045;h.rough=.16;h.ins=false;
  if(am>1.5){h.n=normalize(vec3(q.x-.16*pow(max(q.y-2.35,0.),2.),.1,q.z));h.alb=vec3(.10,.055,.025);h.rough=.5;}
  else{h.n=apn(q);q.xz=rt(AR)*q.xz;float a=atan(q.z,q.x),y=q.y/3.3;float r=length(q.xz);float st=vn(vec2(a*26.,y*1.6+4.))*.6+vn(vec2(a*70.,y*2.5))*.4;float bl=.5+.5*sin(a+1.1);float g=smoothstep(1.25,.2,r)*step(0.,y);
   vec3 red=mix(vec3(.20,.004,.007),vec3(.40,.018,.010),st);vec3 yel=vec3(.55,.24,.035);float m=smoothstep(.72,1.12,st*.75+bl*.42+.10*vn(vec2(a*3.,y*4.)));vec3 c=mix(red,yel,m*.6);c=mix(c,vec3(.42,.40,.06),g*.9);c=mix(c,vec3(.55,.45,.10),smoothstep(-.82,-1.,y));
   vec2 lp=vec2(a*9.,q.y*4.2);lp.x*=max(r/3.6,.3);vec2 li=floor(lp),lf=fract(lp)-.5-(vec2(h1(li),h1(li+7.))-.5)*.6;c=mix(c,vec3(.55,.33,.16),.5*smoothstep(.10,.05,length(lf))*step(.45,h1(li+3.)));h.alb=c;}}
 if(withm)for(int i=0;i<nm;i++){vec2 k=sph(o,d,mp[i]);if(k.x>0.&&k.x<h.t){h.t=k.x;h.id=2+16*(i+1);}}
 return h;}
vec3 cheap(vec3 o,vec3 d,float pa){Hit h=scene(o,d,pa,false);int im=-1;float t=h.t;for(int i=0;i<nm;i++){vec2 k=sph(o,d,mp[i]);if(k.x>.05&&k.x<t){t=k.x;im=i;}}
 if(im>=0){vec3 p=o+d*t,n=(p-mp[im].xyz)/mp[im].w;return ma[im].rgb*(.25+.5*max(dot(n,LK),0.)*key+ma[im].a)+env(reflect(d,n))*.06;}
 if(h.id==0)return env(d);if(h.m>.01&&h.m<=1.){vec3 b=diff(h.p,h.n,h.alb,h.ins,0.);return mix(b,h.alb*env(reflect(d,h.n))*.9+b*.3,h.m);}
 return diff(h.p,h.n,h.alb,h.ins,0.);}
vec3 marble(int i,vec3 o,vec3 d,float t,float pa){vec4 s=mp[i];vec3 p=o+d*t,n=(p-s.xyz)/s.w;float c=max(-dot(d,n),0.);float fr=.04+.96*pow(1.-c,5.);
 vec3 rl=clamp(cheap(p+n*.01,reflect(d,n),pa*6.),0.,30.);vec3 r=refract(d,n,1./1.5);float L=2.*dot(-r,n)*s.w;vec3 e=p+r*L,ne=-(e-s.xyz)/s.w;vec3 x=refract(r,ne,1.5);if(dot(x,x)<.01)x=reflect(r,ne);vec3 bg=clamp(cheap(e+x*.02,x,pa*8.),0.,30.);
 vec3 ax=normalize(mc[i].xyz);vec3 u=normalize(cross(ax,vec3(.31,.2,.93))),v=cross(ax,u);float T=1.;vec3 S=vec3(0);float nb=mb[i].a;float cl=mc[i].w;
 for(int k=0;k<14;k++){float f=(float(k)+.5)/14.;vec3 q=(p+r*L*f-s.xyz)/s.w;vec3 l=vec3(dot(q,u),dot(q,ax),dot(q,v));float ra=length(l.xz),R3=length(q);float an=atan(l.z,l.x)+l.y*2.1+.5*sin(l.y*4.+float(i));float bl=abs(sin(an*nb*.5))*ra/(nb*.5);
  float de=smoothstep(.095,.015,bl)*smoothstep(.96,.80,R3);float dc=smoothstep(.20,.04,ra)*smoothstep(.8,.5,abs(l.y));de=max(de,dc);if(cl>2.8)de=max(de,.9*smoothstep(1.,.8,R3));float a2=cl<.3?0.:1.-exp(-L/s.w/14.*1.5);
  vec3 co=mix(ma[i].rgb,mb[i].rgb,smoothstep(.15,.75,ra+.25*sin(an*2.+l.y*5.)));float li=.55+.75*max(dot(q,LK)*.6+.4,0.)*key+.35*smoothstep(.3,-.6,l.y);
  float a=1.-exp(-de*L/s.w/14.*7.*cl);S+=T*a*co*(li*.60+ma[i].a*1.6);T*=1.-a;S+=T*a2*ma[i].rgb*li*.30;T*=1.-a2;S+=T*ma[i].rgb*ma[i].a*.05*(1.-R3);}
 vec3 tr=mix(vec3(.94,.96,.97),ma[i].rgb*.7+.3,.42);vec3 body=S+T*bg*tr;
 vec3 foc=pow(max(dot(normalize(e-s.xyz),-LK),0.),14.)*mix(ma[i].rgb,vec3(1),.35)*.55*key; // light gathered on the far side
 return mix(body+foc*T,rl,fr);}
void main(){vec2 q=(gl_FragCoord.xy+jit-.5*vec2(1920,1080))/540.;vec3 d=normalize(R*vec3(q,-F));float pa=1./(540.*F);
 Hit h=scene(C,d,pa,true);vec3 c;
 if(h.id==0)c=env(d)*.6;
 else if(h.id>=18){c=marble(h.id/16-1,C,d,h.t,pa);}
 else{vec3 b=diff(h.p,h.n,h.alb,h.ins,h.id==3?.18:0.);vec3 rd=reflect(d,h.n);float fr=h.spec+(1.-h.spec)*pow(1.-max(-dot(d,h.n),0.),5.)*(1.-h.rough*1.4);
  if(h.m>.01){vec3 g=h.alb*(env(rd)*.75+env(normalize(rd+vec3(.2,.1,0)))*.35+vec3(.25,.22,.19)*(.3+.7*key));c=mix(b,g,h.m);if(h.ins)c+=0.;}
  else if(h.ins){float s=pow(1.-max(-dot(d,h.n),0.),3.);c=b+h.alb*s*.9*key;}
  else{c=b;if(h.spec>0.){vec3 rf=cheap(h.p+h.n*.02,rd,pa*20.);rf=clamp(rf,0.,3.);c+=rf*fr*(h.id==3?1.:.8);if(h.id==3){c+=vec3(1.2,1.1,1.)*key*.10*pow(max(dot(normalize(LK-d),h.n),0.),40.);}}}
  if(h.p.y<.01){float f=length(h.p.xz-vec2(-3,0));c*=mix(1.,.03,smoothstep(16.,58.,f));}
 }
 if(any(isnan(c))||any(isinf(c)))c=vec3(0);o=vec4(clamp(c,0.,40.),min(h.t,200.));}
