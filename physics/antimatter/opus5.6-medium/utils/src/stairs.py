from gfx import *
# steps: tread k spans z in [k,k+1], height -k*HS ; upper landing at height GP for z<0. rows of balls on treads
HS=.72;GP=3.1;RB=.34;SP=.86
ST=Pass('''uniform vec3 ro,cx,cy,cz;uniform float f,t,occ0,occ1,hs,push,g,hero,fogk,landing,gone;uniform int hk,hi;uniform vec3 hp,hc,L2;uniform float L2i;
const float HS=.72,GP=3.1,RB=.34,SP=.86;
float h1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float ns(vec2 p){vec2 i=floor(p),u=fract(p);u=u*u*(3.-2.*u);return mix(mix(h1(i),h1(i+vec2(1,0)),u.x),mix(h1(i+vec2(0,1)),h1(i+1.),u.x),u.y);}
float fb(vec2 p){return ns(p)*.5+ns(p*2.1)*.27+ns(p*4.3)*.15+ns(p*9.1)*.08;}
float occ(float k){return smoothstep(occ1+.6,occ1-.6,k)*step(occ0,k);}
float bx(float i,float k){float x=i*SP;x-=push*.05*(1.+.6*sin(t*23.+i*2.1));if(int(k)==hk&&int(i)==hi+1)x-=hs*SP;return x;}
vec4 sph(vec3 o,vec3 d,vec3 c,float r){vec3 q=o-c;float b=dot(q,d),h=b*b-dot(q,q)+r*r;if(h<0.)return vec4(-1);float s=-b-sqrt(h);return vec4(s,0,0,0);}
vec3 env(vec3 d){float a=smoothstep(-.2,1.,d.y);vec3 c=mix(vec3(.004,.006,.014),vec3(.10,.15,.26),a*a);c+=vec3(1.5,1.35,1.15)*smoothstep(.93,.985,dot(d,normalize(vec3(-.45,.80,.42))));c+=vec3(.25,.4,.8)*smoothstep(.90,.98,dot(d,normalize(vec3(.8,.35,.2))));return c;}
vec3 trace(vec2 px){vec2 q=(px-vec2(960,540))/540.;vec3 d=normalize(cx*q.x+cy*q.y+cz*f);float T=1e9;int id=0;vec3 n=vec3(0);float K=0.;vec3 bc=vec3(0);
 if(landing>.5&&d.y<0.){float s=(GP-ro.y)/d.y;float z=ro.z+d.z*s;if(s>0.&&z<0.&&z>-30.){T=s;id=1;n=vec3(0,1,0);K=-1.;}}
 for(int i=0;i<26;i++){float k=float(i);float y=-k*HS;if(d.y<0.){float s=(y-ro.y)/d.y,z=ro.z+d.z*s;if(s>0.&&s<T&&z>=k&&z<k+1.){T=s;id=1;n=vec3(0,1,0);K=k;}}
  if(d.z<0.){float s=(k-ro.z)/d.z,yy=ro.y+d.y*s;float top=i==0?(landing>.5?GP:0.):y+HS;if(s>0.&&s<T&&yy<=top&&yy>=y){T=s;id=2;n=vec3(0,0,1);K=k;}}
  float oc=occ(k);if(oc>.01){vec3 c=vec3(0,y+RB,k+.5);float s=(c.z-ro.z)/d.z;float xx=ro.x+d.x*s,yy=ro.y+d.y*s;if(s>0.&&abs(yy-c.y)<.75){float ic=floor(xx/SP+.5);for(float j=-1.;j<=1.;j++){float ii=ic+j;if(int(k)==hk&&int(ii)==hi)continue;vec3 cc=vec3(bx(ii,k),c.y,c.z);float R=RB*(oc);vec4 v=sph(ro,d,vec3(cc.x,y+R,cc.z),R);if(v.x>0.&&v.x<T){T=v.x;id=3;K=k;bc=vec3(cc.x,y+R,cc.z);n=(ro+d*T-bc)/R;}}}}}
 if(hero>0.){vec4 v=sph(ro,d,hp,RB);if(v.x>0.&&v.x<T){T=v.x;id=4;bc=hp;n=(ro+d*T-bc)/RB;}}
 if(id==0)return vec3(.003,.005,.012);
 vec3 p=ro+d*T;vec3 c;float dep=max(K,0.);
 vec3 lh=hp-p;float dh=dot(lh,lh);vec3 hl=hc*hero*max(dot(n,normalize(lh))*.8+.2,0.)*1.5/(.25+dh);
 vec3 l2=L2-p;hl+=vec3(.6,.62,1.)*L2i*max(dot(n,normalize(l2))*.7+.3,0.)/(.3+dot(l2,l2));
 if(id<3){float s=id==1?fb(p.xz*vec2(1.6,2.2)+K*7.):fb(p.xy*vec2(1.6,2.2)+K*3.);vec3 al=mix(vec3(.050,.062,.090),vec3(.12,.14,.185),s);float ao=1.;
  if(id==1)ao*=smoothstep(-.1,.55,p.z-K+(K<0.?9.:0.))*.75+.25;else{float hb=p.y+K*HS;ao*=smoothstep(-.05,.45,hb)*.7+.3;}
  float oc=occ(K);if(oc>.01&&K>=0.){float i0=floor(p.x/SP+.5);for(float j=-1.;j<=1.;j++){if(int(K)==hk&&int(i0+j)==hi)continue;vec3 v=vec3(bx(i0+j,K),-K*HS+RB,K+.5)-p;float q=dot(v,v);ao*=1.-oc*.80*max(dot(v/sqrt(q),n),0.)*RB*RB/q;}}
  if(hero>0.){vec3 v=hp-p;float q=dot(v,v);ao*=1.-.7*max(dot(v/sqrt(q),n),0.)*RB*RB/max(q,RB*RB);}
  float key=id==1?1.:.30;c=al*(vec3(1.25,1.18,1.05)*key+vec3(.25,.33,.5))*ao+al*hl*3.;
  if(id==1){float e=smoothstep(.965,1.,p.z-K);c+=vec3(.20,.24,.32)*e*(K<0.?0.:1.);vec3 r=reflect(d,n);vec3 v=hp-p;float b=max(dot(v,r),0.);float m=length(v-r*b);c+=hc*hero*exp(-m*m*14.)*.22;}
 }else{vec3 col=vec3(.02,.20,.42);float fr=pow(1.-max(dot(n,-d),0.),3.);vec3 r=reflect(d,n);float ao=.35+.65*smoothstep(-1.,.5,n.y);
  if(id==3){c=col*(.55+.9*max(n.y,0.))*ao*vec3(1.1,1.05,1.)+col*fr*1.6+env(r)*(.10+.6*fr)*ao+col*hl*2.;}
  else{c=hc*(.55+.5*n.z*n.z+1.6*fr)+env(r)*.3;}}
 float fg=exp(-max(dep-fogk,0.)*.42)*exp(-max(T-14.,0.)*.09)*exp(-pow(abs(p.x)/11.,4.));return c*fg*(1.-gone)+(id==4?c*gone:vec3(0));}
void main(){vec3 c=trace(gl_FragCoord.xy+vec2(-.25,.25))+trace(gl_FragCoord.xy+vec2(.25,-.25));o=vec4(c*.5*g,0.);}''')
def stairs(cam,t,g=1.,occ1=-9.,hk=-1,hi=0,hs=0.,push=0.,hero=None,hc=CY,hg=1.,fogk=5.,landing=1.,gone=0.,L2=(0,0,0),L2i=0.):
    fb.use();add();R=cam.R;ST(fb,ro=cam.pos,cx=R[0],cy=R[1],cz=R[2],f=cam.f/540,t=float(t),occ0=0.,occ1=float(occ1),hs=float(hs),push=float(push),g=float(g),hero=0. if hero is None else float(hg),hp=(0,0,0) if hero is None else hero,hc=hc,fogk=float(fogk),landing=float(landing),gone=float(gone),L2=L2,L2i=float(L2i))
    pi=1
def seti(hk,hi): ST.p['hk']=int(hk);ST.p['hi']=int(hi)
