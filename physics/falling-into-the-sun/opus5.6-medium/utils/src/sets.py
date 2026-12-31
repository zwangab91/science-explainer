from body import *
PAL='''
vec3 pal(float r){vec3 a=vec3(.62,.80,1.25),b=vec3(1.05,.86,.62),c=vec3(1.05,.50,.13),d=vec3(.92,.30,.05);return r<.25?mix(a,b,smoothstep(.02,.25,r)):r<.7?mix(b,c,smoothstep(.25,.7,r)):mix(c,d,smoothstep(.7,1.,r));}
'''
HD=NO.replace('\nfloat N2','\nuniform sampler2D nz;\nfloat N2',1)+PAL
SEC=Pass(HD+'''uniform vec2 c;uniform float R,tm,dim,wave,cor;
void main(){vec2 p=vec2(gl_FragCoord.x,1080.-gl_FragCoord.y)-c;float r=length(p)/R,a=atan(p.y,p.x);vec3 C=vec3(0);
 float cv=0.;if(r>.68&&r<1.02){float n1=N2(vec2(a*5.+40.,1.)+tm*.02);float w=(r-.713)/.287;vec2 q=vec2(a*22.+1.4*fbm(vec2(a*6.+9.,w*3.-tm*.10)),w*2.6);cv=fbm(q*1.7+vec2(0.,-tm*.18)+1.8*fbm(q+vec2(tm*.06,3.)))-.48;}
 float in_=smoothstep(1./R,-1./R,r-1.);
 vec3 b=pal(r)*(.30+.62*exp(-r*r*14.)+.34*exp(-r*2.));b*=1.+2.4*cv*smoothstep(.69,.74,r);b*=1.+.10*(fbm(p/R*9.+20.)-.5);b+=vec3(1.,.55,.2)*.55*smoothstep(.985,1.,r)+vec3(1.,.8,.5)*.05*exp(-abs(r-.713)*260.);
 b*=1.+wave*exp(-pow((r-mod(tm*.10,1.25))*9.,2.))*1.6;
 C=b*in_*dim;float o_=max(r-1.,0.);C+=(1.-in_)*cor*(vec3(1.,.62,.32)*.22*exp(-o_*22.)+vec3(.7,.8,1.)*.05*exp(-o_*3.5)*(.5+fbm(vec2(a*4.,r*1.5))));o=vec4(C,1);}''')
MED=Pass(HD+'''uniform float rc,sc,tm,sp;void main(){vec2 p=vec2(uv.x-.5,uv.y-.5)*vec2(1920,1080);float r=rc+p.y*sc;vec3 b=pal(r)*(.17+.26*exp(-r*r*16.));
 float h=0.;for(int i=0;i<3;i++){float k=1.+float(i);vec2 q=vec2(p.x*sc*26.*k+float(i)*7.,r*26.*k/(1.+sp*5.)-tm*.03*k);h+=(fbm(q+1.5*fbm(q*.6+tm*.02))-.48)/k;}b*=1.+1.1*h;b*=1.-.35*dot(p/1400.,p/1400.);o=vec4(b,1);}''')
COR=Pass(HD+'''uniform float tm,k;void main(){vec2 p=(uv-.5)*vec2(1.78,1.);vec3 C=vec3(.07,.08,.24)*.5;for(int i=0;i<4;i++){float z=fract(float(i)/4.+tm*.012);float s=mix(6.,1.2,z),w=sin(z*3.1416);vec2 q=p*s+float(i)*13.7;float f=fbm(q+1.7*fbm(q*.8+tm*.05));C+=w*(vec3(.26,.36,1.)*pow(f,4.)*4.2+vec3(1.,.72,.5)*pow(max(f-.47,0.),2.)*9.);}
 C*=(.55+.7*exp(-dot(p,p)*3.))*k;o=vec4(C,1);}''')
def img(fn):
    im=Image.open(fn).convert('RGB');t=ctx.texture(im.size,3,im.transpose(Image.FLIP_TOP_BOTTOM).tobytes());t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);t.build_mipmaps();t.anisotropy=8;return t
ET,EC=img('earth-blue-marble.jpg'),img('clouds.png')
EAR=Pass('''uniform sampler2D et,ec;uniform vec2 c;uniform float R,rot,fd;uniform vec3 L;void main(){vec2 p=(gl_FragCoord.xy-c)/R;float r2=dot(p,p);float r=sqrt(r2);o=vec4(0);if(r>1.15)return;vec3 a=vec3(.25,.5,1.);
 if(r<1.){vec3 n=vec3(p,sqrt(1.-r2));float t=.4;vec3 m=vec3(n.x,n.y*cos(t)+n.z*sin(t),n.z*cos(t)-n.y*sin(t));vec2 u=vec2(atan(m.x,m.z)/6.28318+rot,.5+asin(clamp(m.y,-1.,1.))/3.14159);vec3 k=pow(textureLod(et,u,max(0.,log2(2048./(6.28*R)))).rgb,vec3(2.2));float cl=smoothstep(.25,1.,textureLod(ec,u+vec2(.01,0),max(0.,log2(2048./(6.28*R)))).r);k=mix(k*1.2,vec3(.9),cl*.8);float d=dot(n,L);float l=smoothstep(-.08,.35,d)*max(d+.1,0.);vec3 C=k*l*1.0;C+=a*pow(1.-n.z,3.)*.9*smoothstep(-.2,.4,d);float e=smoothstep(1.,1.-1.5/R,r);o=vec4(C*e,e)*fd;}
 else{float d=dot(normalize(vec3(p,0.)),L);o=vec4(a*exp(-(r-1.)*45.)*.6*smoothstep(-.3,.5,d),0.)*fd;}}''')
def earth(x,y,R,L=(-1,0,.3),rot=.2,a=1.):
    fb.use();add();L=np.array(L,float);EAR(fb,et=ET,ec=EC,c=(x,1080-y),R=float(R),rot=float(rot),L=L/np.linalg.norm(L),fd=float(a))
TANK=Pass(HD+'''uniform vec3 ro;uniform mat3 cam;uniform float f,tm,ht[5];uniform vec3 vx[5],vd[5];uniform vec3 vc[5];
const float RR=16.9,ZB=-18.1,ZT=18.1;
vec3 wall(vec3 p,vec3 n,vec2 u,float dist){vec2 g=u/.707,i=floor(g),q=(fract(g)-.5)*.707;float r=length(q),px=dist*.0009;vec3 C=vec3(.012,.012,.014);
 float e=smoothstep(.255+px,.255-px,r);vec3 lp=vec3(0,0,ZT-2.);vec3 l=normalize(lp-p);float df=max(dot(n,l),0.)*260./(60.+dot(lp-p,lp-p));
 float h=sqrt(max(1.-r*r/.066,0.));vec3 gold=vec3(1.,.62,.24)*(.10+.55*df*(.45+.55*h));float sp=smoothstep(.10,.0,length(q-vec2(.05,.09)))*1.6+smoothstep(.05,0.,length(q+vec2(.08,.04)))*.4;gold+=vec3(1.,.9,.7)*sp*df;
 C=mix(C+vec3(.03,.03,.034)*df,gold,e);
 float rn=N2(i*3.7+.5)*.5+fract(sin(dot(i,vec2(12.99,78.23)))*43758.5)*.5;
 for(int k=0;k<5;k++){if(ht[k]<=0.)continue;vec2 cu=(i+.5)*.707;vec3 v=p-vx[k];float an=acos(clamp(dot(normalize(v),vd[k]),-1.,1.));float w=exp(-pow((an-.733)/.075,2.));float hit=step(1.-w*.34,fract(sin(dot(i+float(k)*7.,vec2(39.3,11.1)))*9371.3));C+=e*hit*vc[k]*ht[k]*(1.5+h)*1.5;C+=vc[k]*ht[k]*w*.012;}
 return C;}
vec3 tr(vec3 ro,vec3 rd,out vec3 P){float a=dot(rd.xy,rd.xy),b=dot(ro.xy,rd.xy),c=dot(ro.xy,ro.xy)-RR*RR;float t=(-b+sqrt(max(b*b-a*c,0.)))/max(a,1e-6);float tz=rd.z>0.?(ZT-ro.z)/rd.z:(ZB-ro.z)/rd.z;vec3 n;vec2 u;
 if(t<tz){P=ro+rd*t;n=vec3(-P.xy/RR,0);u=vec2(atan(P.y,P.x)*RR,P.z);}else{t=tz;P=ro+rd*t;n=vec3(0,0,-sign(rd.z));u=P.xy;}return wall(P,n,u,t);}
void main(){vec2 s=(uv-.5)*vec2(1920,1080);vec3 rd=normalize(cam*vec3(s,f)),P,C;float wz=-6.;
 float tw=(wz-ro.z)/rd.z;vec3 W=ro+rd*tw;if(rd.z<0.&&dot(W.xy,W.xy)<RR*RR){float d=1./(1.+tw*.05);vec3 n=normalize(vec3((N3(vec3(W.xy*.8,tm*.5))-.5)*.05*d+(N3(vec3(W.xy*2.5,tm*.8))-.5)*.03*d,(N3(vec3(W.yx*.8+9.,tm*.5))-.5)*.05*d+(N3(vec3(W.yx*2.5+4.,tm*.8))-.5)*.03*d,1.));float F=.02+.98*pow(1.-max(dot(n,-rd),0.),5.);vec3 r=reflect(rd,n);r.z=abs(r.z);C=tr(W,r,P)*F;vec3 k=refract(rd,n,.75);vec3 B=tr(W,k,P);float l=length(P-W);C+=(1.-F)*(B*exp(-l*vec3(.055,.018,.012)));}
 else C=tr(ro,rd,P);o=vec4(C*1.0,1);}''')
DAWN=Pass(HD+'''uniform float tm,sy,sx,k;void main(){vec2 p=(uv-.5)*vec2(1920,1080)/1080.;float hy=-.10;vec2 S=vec2(sx,sy);vec2 q=p;float sea=step(p.y,hy);float dy=abs(p.y-hy);vec3 C;
 vec2 e=p;if(sea>.5)e.y=2.*hy-p.y;float h=e.y-hy;float ds=length((e-S));
 vec3 zen=vec3(.05,.12,.30),mid=vec3(.55,.42,.42),hor=vec3(1.25,.52,.18);vec3 sky=mix(hor,mid,smoothstep(0.,.20,h));sky=mix(sky,zen,smoothstep(.10,.75,h));sky*=.45+.75*exp(-ds*1.6);sky+=vec3(1.,.55,.2)*.8*exp(-ds*7.)+vec3(1.,.8,.5)*.7*exp(-ds*24.);
 vec2 cq=vec2(e.x*1.6+tm*.004,h*9./(1.+h*3.));float cl=smoothstep(.52,.80,fbm(cq*vec2(1.6,1.1)+3.));sky=mix(sky,sky*.55+vec3(1.,.45,.22)*.55*exp(-ds*1.7)+vec3(.05,.05,.08),cl*.75*smoothstep(.02,.12,h));
 C=sky;if(sea<.5){C+=vec3(14.,11.,7.5)*smoothstep(.0245,.0225,length(p-S))*k;}
 else{float z=1./(dy+.004);vec2 w=vec2(p.x*z*1.4,z*1.1);float n=fbm(w*vec2(1.,3.)+vec2(tm*.25,tm*.5))-.48;float n2=fbm(w*vec2(3.,9.)+vec2(-tm*.4,tm*.9))-.48;float fz=clamp(dy*10.,0.,1.);
  C=sky*(.55-.25*fz)*(.8+n*1.3)+vec3(.01,.03,.06);float wd=.018+dy*.22;float g=exp(-pow((p.x-S.x)/wd,2.));float gl=smoothstep(.12,.34,n*.7+n2*.8+g*.22);C+=vec3(6.,3.6,1.5)*gl*g*k*(.35+.65*(1.-fz*.5));}
 float gy=-.315-.05*p.x+.035*sin(p.x*2.1+1.)-.10*pow(abs(p.x+.25),2.);float bl=0.;float bx=p.x*170.;for(int i=0;i<3;i++){float fi=float(i);float id=floor(bx*(1.+fi*.37)+fi*31.);float r=fract(sin(id*12.9898)*43758.5);float lx=fract(bx*(1.+fi*.37)+fi*31.)-.5;float ht=.010+.026*r;float yy=(p.y-gy)/ht;float bend=.35*yy*yy*sin(tm*1.1+id*.05)+(r-.5)*yy;bl=max(bl,smoothstep(.0,.25,.5*(1.-yy)-abs(lx-bend))*step(yy,1.)*step(0.,yy+.3));}
 bl=max(bl,smoothstep(.001,-.001,p.y-gy));vec3 gr=vec3(.012,.013,.010)+vec3(.30,.14,.04)*exp(-abs(p.y-gy)*60.)*exp(-abs(p.x-S.x)*1.6)*.7;C=mix(C,gr,bl);o=vec4(C,1);}''')
