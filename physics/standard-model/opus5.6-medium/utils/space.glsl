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
uniform int nb,nc;uniform vec4 bs[12];uniform vec4 bc[12];uniform vec4 ca[14];uniform vec4 cb[14];uniform vec3 bgc;
float cap(vec3 ro,vec3 rd,vec3 pa,vec3 pb,float r){vec3 ba=pb-pa,oa=ro-pa;float baba=dot(ba,ba),bard=dot(ba,rd),baoa=dot(ba,oa),rdoa=dot(rd,oa),oaoa=dot(oa,oa);float a=baba-bard*bard,b=baba*rdoa-baoa*bard,c=baba*oaoa-baoa*baoa-r*r*baba,h=b*b-a*c;if(h>=0.){float t=(-b-sqrt(h))/a,y=baoa+t*bard;if(y>0.&&y<baba)return t;vec3 oc=y<=0.?oa:ro-pb;b=dot(rd,oc);c=dot(oc,oc)-r*r;h=b*b-c;if(h>0.)return -b-sqrt(h);}return 1e9;}
vec3 cheap(vec3 o,vec3 d,float pa){int im=-1;float t=1e8;for(int i=0;i<nm;i++){vec2 k=sph(o,d,mp[i]);if(k.x>.05&&k.x<t){t=k.x;im=i;}}
 if(im>=0){vec3 p=o+d*t,n=(p-mp[im].xyz)/mp[im].w;return ma[im].rgb*(.25+.5*max(dot(n,LK),0.)*key+ma[im].a)+env(reflect(d,n))*.06;}return env(d)*.55+bgc;}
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

void main(){vec2 q=(gl_FragCoord.xy+jit-.5*vec2(1920,1080))/540.;vec3 d=normalize(R*vec3(q,-F));float pa=1./(540.*F);float t=1e8;int im=-1;vec4 c=vec4(0);
 for(int i=0;i<nm;i++){vec2 k=sph(C,d,mp[i]);if(k.x>0.&&k.x<t){t=k.x;im=i;}}
 float tc=1e8;int ic=-1;for(int i=0;i<nc;i++){float k=cb[i].w>.5?1e9:cap(C,d,ca[i].xyz,cb[i].xyz,ca[i].w);if(cb[i].w>.5){float u=(ca[i].y-C.y)/d.y;vec3 p=C+d*u;if(u>0.&&length(p-ca[i].xyz)<ca[i].w)k=u;}if(k>0.&&k<tc){tc=k;ic=i;}}
 if(tc<t){vec3 p=C+d*tc,n;if(cb[ic].w>.5){float r=length(p-ca[ic].xyz)/ca[ic].w;vec3 e=normalize(vec3(p.xz-ca[ic].xz,0.).xzy);n=normalize(vec3(0,1,0)+e*(smoothstep(.86,.90,r)*-.8+smoothstep(.94,1.,r)*1.8));}else{vec3 b=cb[ic].xyz-ca[ic].xyz;float h=clamp(dot(p-ca[ic].xyz,b)/dot(b,b),0.,1.);n=normalize(p-ca[ic].xyz-b*h);}
  if(dot(n,d)>0.)n=-n;vec3 al=vec3(.80,.52,.20);c=vec4(al*(cheap(p+n*.02,reflect(d,n),pa)*.8+env(normalize(reflect(d,n)+vec3(.2,.1,0.)))*.3+.10+.55*key*max(dot(n,LK),0.)),1);t=tc;}
 else if(im>=0)c=vec4(marble(im,C,d,t,pa),1);
 for(int i=0;i<nb;i++){vec2 k=sph(C,d,bs[i]);if(k.y<0.||k.x>1e8)continue;vec3 p=C+d*k.x,n=(p-bs[i].xyz)/bs[i].w;float f=1.-max(-dot(d,n),0.);float L=(min(k.y,t)-min(k.x,t))/(2.*bs[i].w);vec3 e=k.x<t?bc[i].rgb*(pow(f,3.)*.75+.03)*bc[i].a+(min(env(reflect(d,n)),vec3(2.))*.05)*min(bc[i].a,1.):vec3(0);c.rgb+=e+bc[i].rgb*L*.065*bc[i].a;c.a=max(c.a,min(pow(f,3.)*.3*bc[i].a,.6));}
 o=c;}
