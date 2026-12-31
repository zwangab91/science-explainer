from eng import *
import eng
TH=2*np.pi
NOI='''float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb3(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n3(p);p=p*2.03+7.1;a*=.5;}return s;}
'''
# ---------------- galaxies: dust + stars integrated through a tilted disc, once
NG=14;GS=512
GT=ctx.texture_array((GS,GS,NG),4,dtype='f2');GT.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);GT.repeat_x=GT.repeat_y=False
_g=tex(GS,GS);_gf=ctx.framebuffer([_g])
GAL=Pass(NOI+'''uniform float inc,arms,wind,bul,seed,ell,bar,dust;
void main(){vec2 q=(uv-.5)*2.2;vec3 c=vec3(0);
 if(ell>0.){float r=length(q*vec2(1.,ell))*1.25;float I=exp(-7.67*(pow(r/.28,.25)-1.))*.05;o=vec4(vec3(1.,.78,.54)*I*smoothstep(1.05,.55,r),1);return;}
 float ci=cos(inc),si=sin(inc);vec3 D=vec3(0,si,ci);vec3 T=vec3(1);const int N=72;float ds=2.4/float(N)*.5/max(ci,.16);
 for(int i=0;i<N;i++){float s=(float(i)-float(N)*.5)*ds;vec3 p=vec3(q.x,q.y*ci,-q.y*si)-D*(-s);
  float r=length(p.xy),z=p.z,th=atan(p.y,p.x);if(r>1.1||abs(z)>.35)continue;
  float ph=arms*(th-wind*log(r+.06))+seed+3.2*(fb3(vec3(p.xy*4.5,seed))-.5)+1.6*(fb3(vec3(p.xy*13.,seed+4.))-.5);float w=.5+.5*cos(ph);float n=fb3(vec3(p.xy*7.,z*14.+seed*3.));float n2=fb3(vec3(p.xy*24.+9.,z*20.+seed));
  float arm=pow(w,2.6)*(.35+1.3*n);float env=exp(-r/.24)*smoothstep(1.05,.7,r);
  float dk=exp(-abs(z)/.022);
  vec3 e=vec3(1.,.80,.58)*env*(.55+.5*n)*exp(-abs(z)/.045)*2.2;
  e+=vec3(.40,.62,1.)*env*arm*dk*15.*smoothstep(.06,.22,r)*(.4+1.4*n2);
  e+=vec3(1.,.28,.36)*env*pow(w,4.)*smoothstep(.60,.78,n2)*dk*46.*smoothstep(.12,.25,r);
  e+=vec3(.75,.85,1.)*env*arm*dk*smoothstep(.70,.80,n3(vec3(p.xy*75.,seed)))*18.*smoothstep(.1,.25,r);
  float rb=length(vec3(p.xy,z*1.35));e+=vec3(1.,.76,.48)*bul*exp(-rb/.052)*34.;
  if(bar>0.){vec2 b=mat2(.8,-.6,.6,.8)*p.xy;e+=vec3(1.,.77,.5)*bar*exp(-pow(abs(b.x)/.22,3.)-abs(b.y)/.035)*dk*9.;}
  float wd=.5+.5*cos(ph+.75);float k=dust*env*2.2*(pow(wd,3.)+.25)*exp(-abs(z)/.014)*(.3+1.9*n*n2*2.)*smoothstep(.05,.13,r)*60.;
  c+=T*e*ds;T*=exp(-k*ds*vec3(.7,1.,1.45));}
 o=vec4(c*1.25*smoothstep(1.1,.85,length(q)),1);}''')
_sp=[dict(inc=.35,arms=2,wind=3.2,bul=.8,seed=1.,dust=1.),dict(inc=.95,arms=2,wind=2.7,bul=1.,seed=4.,dust=1.2),dict(inc=1.25,arms=2,wind=3.4,bul=1.1,seed=9.,dust=1.3),dict(inc=1.46,arms=2,wind=3.,bul=1.2,seed=3.,dust=1.6),dict(inc=.6,arms=3,wind=2.4,bul=.5,seed=6.,dust=.8),
 dict(inc=.15,arms=2,wind=2.1,bul=.6,seed=2.,bar=1.,dust=1.),dict(inc=.8,arms=2,wind=2.3,bul=.6,seed=7.,bar=.9,dust=1.),dict(inc=1.1,arms=4,wind=2.9,bul=.5,seed=5.,dust=.9),dict(inc=.5,arms=2,wind=4.2,bul=1.3,seed=8.,dust=1.1),dict(inc=1.38,arms=2,wind=3.,bul=.7,seed=11.,dust=1.3),
 dict(ell=1.),dict(ell=1.45),dict(ell=2.1),dict(inc=1.,arms=3,wind=2.1,bul=.35,seed=13.,dust=.7)]
import os
if os.path.exists('cache/gal.npy'): GT.write(np.load('cache/gal.npy').tobytes())
else:
    A=[]
    for d in _sp:
        k=dict(inc=0.,arms=2.,wind=3.,bul=0.,seed=0.,ell=0.,bar=0.,dust=1.);k.update({a:float(b) for a,b in d.items()});GAL(_gf,**k);A.append(np.frombuffer(_gf.read(components=4,dtype='f2'),'f2').copy())
    A=np.stack(A).reshape(NG,GS,GS,4);np.save('cache/gal.npy',A);GT.write(A.tobytes())
GT.build_mipmaps()
GP=ctx.program(vertex_shader='''#version 330
in vec2 q;in vec4 a;in vec4 c;out vec2 u;flat out vec4 C;flat out float L;void main(){float s=sin(a.w),k=cos(a.w);float fl=floor(c.w*.01);vec2 p=mat2(k,s,-s,k)*q*a.z+a.xy;u=q*.5+.5;C=c;L=c.w;gl_Position=vec4(p.x/960.-1.,1.-p.y/540.,0,1);}''',
fragment_shader='#version 330\nin vec2 u;flat in vec4 C;flat in float L;uniform sampler2DArray t;out vec4 o;void main(){o=vec4(texture(t,vec3(u,L)).rgb*C.rgb,0);}')
qv=ctx.buffer(np.array([-1,-1,1,-1,-1,1,1,1],'f4').tobytes());gb_=ctx.buffer(reserve=32*20000,dynamic=True);GV=ctx.vertex_array(GP,[(qv,'2f','q'),(gb_,'4f 4f/i','a','c')])
def gals(x,y,s,rot,col,lay,clip=None):
    """s = half-size px"""
    a=np.stack([x,y,s,rot,col[:,0],col[:,1],col[:,2],lay],1).astype('f4');k=(x>-s)&(x<W+s)&(y>-s)&(y<H+s)&(col.max(1)>.002);a=a[k]
    if not len(a):return
    gb_.orphan();gb_.write(a.tobytes());add();GT.use(0);GP['t']=0
    if clip:fb.scissor=clip
    GV.render(moderngl.TRIANGLE_STRIP,4,instances=len(a));fb.scissor=None
# ---------------- deep space backdrop
BG_=Pass(NOI+'''uniform float k,seed;void main(){vec2 p=(uv-.5)*vec2(1.78,1.);float n=fb3(vec3(p*1.6+seed,seed)),m=fb3(vec3(p*3.1-seed,2.));
 vec3 c=mix(vec3(.0016,.0022,.0050),vec3(.010,.013,.028),n*n*1.6)+vec3(.012,.006,.012)*m*m*m;o=vec4(c*k,1);}''')
# ---------------- sky + meadow + ball
SKY=Pass(NOI+'''uniform sampler2D pl;uniform float pitch,fz,night,tm,bon;uniform vec4 ball;uniform float spin;uniform float space;
vec3 sky(float z){z=clamp(z,0.,1.);vec3 a=vec3(1,.50,.22),b=vec3(.80,.42,.32),c=vec3(.22,.22,.37),d=vec3(.03,.06,.17);
 vec3 s=z<.10?mix(a,b,z/.10):z<.28?mix(b,c,(z-.10)/.18):mix(c,d,clamp((z-.28)/.52,0.,1.));
 vec3 nn=mix(vec3(.10,.085,.12),vec3(.006,.010,.028),smoothstep(0.,.35,z));return mix(s*.62,nn,night);}
void main(){vec2 s=vec2((uv.x-.5)*1920.,(uv.y-.5)*1080.)/fz;float cp=cos(pitch),sp=sin(pitch);vec3 rd=normalize(vec3(s.x,1.*cp-s.y*sp,sp+s.y*cp));
 vec3 c=sky(rd.z);
 float cl=0.;if(rd.z>.0){vec2 q=rd.xy/(rd.z+.10);float n=fb3(vec3(q*vec2(.55,1.5)+vec2(tm*.012,0),1.));cl=smoothstep(.50,.78,n)*smoothstep(.02,.15,rd.z)*smoothstep(.95,.45,rd.z);
  c=mix(c,mix(vec3(.95,.42,.30),vec3(.30,.24,.34),smoothstep(.05,.45,rd.z))*mix(.72,.10,night),cl*.55);}
 float st=0.;vec3 g=floor(rd*150.),f=fract(rd*150.)-.5;float hh=h3(g+3.);if(hh>.982){vec3 of=vec3(h3(g+7.),h3(g+11.),h3(g+17.))-.5;float d=length(f-of*.5);st=exp(-d*d*110.)*pow((hh-.982)/.018,5.)*3.4+exp(-d*d*200.)*.22;}
 c+=st*vec3(.9,.95,1.)*clamp(smoothstep(.25,.75,rd.z)*.3+night*1.2,0.,1.)*(1.-cl*.7);
 c*=1.-space;
 float yy=rd.y;if(yy>.0){vec2 u=vec2(rd.x/yy,rd.z/yy)/vec2(.64941,.36529)*.5+.5;if(u.y<1.&&u.x>0.&&u.x<1.&&u.y>0.){vec4 p=texture(pl,u);float al=p.a;vec3 pc=p.rgb*mix(2.4,.0,night)+p.rgb*vec3(.45,.65,1.)*night*.55;c=c*(1.-al)+pc*(1.-space);}else if(u.y<=0.)c=vec3(.01);}
 if(bon>0.){vec2 d=(gl_FragCoord.xy-ball.xy)/ball.z;float r=length(d);float px=1./ball.z;float al=smoothstep(1.+px*.7,1.-px*.7,r)*bon;if(al>0.){float nz=sqrt(max(0.,1.-r*r));vec3 n=normalize(vec3(d,nz));
  vec3 L=normalize(vec3(-.75,.12,.35));float df=max(dot(n,L),0.);vec3 m=n;float cs=cos(spin),ss=sin(spin);m.yz=mat2(cs,ss,-ss,cs)*m.yz;m.xy=mat2(.88,-.47,.47,.88)*m.xy;
  vec3 al2=mix(vec3(.62,.030,.018),vec3(.86,.78,.64),smoothstep(.20,.175,abs(m.y)));al2*=.93+.14*n3(m*26.);
  vec3 amb=mix(vec3(.10,.085,.05),vec3(.27,.29,.44),.5+.5*n.y)*mix(1.,.35,night);vec3 lt=vec3(2.1,.98,.46)*mix(1.,.55,night);vec3 h=normalize(L+vec3(0,0,1));
  vec3 bc=al2*(lt*df+amb)+lt*pow(max(dot(n,h),0.),48.)*.35+vec3(.4,.3,.35)*pow(1.-nz,4.)*.35*mix(1.,.3,night);c=mix(c,bc,al);}}
 o=vec4(c,1);}''')
_m=np.load('a/meadow.npy');MEA=tex(_m.shape[1],_m.shape[0],4,'f2',np.ascontiguousarray(_m[::-1]).tobytes())
def sky(pitch,fz=1478.,night=0.,tm=0.,ball=None,spin=0.,space=0.,bon=1.):
    """ball=(x,y(depth),z,r) metres, camera at height 1.15"""
    b=(0,0,1,0);on=0.
    if ball is not None:
        x,y,z,r=ball;z-=1.15;cp,sp=np.cos(pitch),np.sin(pitch);d=y*cp+z*sp;u=-y*sp+z*cp
        if d>.1:b=(960+x/d*fz,540+u/d*fz,max(r/d*fz,.6),0);on=bon
    SKY(fb,pl=MEA,pitch=float(pitch),fz=float(fz),night=float(night),tm=float(tm),ball=b,spin=float(spin),bon=float(on),space=float(space));return b
# ---------------- glass box of space on a dark floor
def camu(p,c):
    for n,v in(('cp',tuple(c.pos)),('cR',tuple(c.R.astype('f4').ravel())),('cf',float(c.f))):
        if n in p:p[n]=v
BOX=Pass(NOI+'''uniform vec3 cp;uniform mat3 cR;uniform float cf,L,glow,tm,ed;const float G=.16;
vec2 slab(vec3 o_,vec3 d){vec3 a=(vec3(-L*.5,G,-L*.5)-o_)/d,b=(vec3(L*.5,G+L,L*.5)-o_)/d;vec3 mn=min(a,b),mx=max(a,b);return vec2(max(mn.x,max(mn.y,mn.z)),min(mx.x,min(mx.y,mx.z)));}
float seg(vec3 o_,vec3 d,vec3 a,vec3 b,out float t){vec3 u=b-a,w=o_-a;float B=dot(d,u),C=dot(u,u),D=dot(d,w),E=dot(u,w);float den=C-B*B;float s=clamp((E-B*D)/max(den,1e-5),0.,1.);t=max(s*B-D,0.);return length(w+d*t-u*s);}
vec3 look(vec3 o_,vec3 d,float wpx){vec3 c=vec3(0);vec2 t=slab(o_,d);
 if(t.y>max(t.x,0.)){float a=max(t.x,0.),l=t.y-a;float n=0.;for(int i=0;i<6;i++){vec3 p=o_+d*(a+l*(float(i)+.5)/6.);n+=fb3(p*1.7+vec3(0,tm*.12,tm*.07));}n/=6.;
  c+=vec3(.05,.42,.62)*glow*l*(.55+.9*n)*.36;
  for(int k=0;k<2;k++){float tt=k==0?t.x:t.y;if(tt<0.)continue;vec3 p=o_+d*tt;vec3 q=(p-vec3(0,G+L*.5,0))/(L*.5);vec3 aq=abs(q);vec3 n_=aq.x>aq.y&&aq.x>aq.z?vec3(sign(q.x),0,0):aq.y>aq.z?vec3(0,sign(q.y),0):vec3(0,0,sign(q.z));float F=.03+.6*pow(1.-abs(dot(n_,d)),5.);vec3 r=reflect(d,n_);float sb=smoothstep(.965,.995,dot(r,normalize(vec3(-.5,.75,.45))))+.5*smoothstep(.97,.99,dot(r,normalize(vec3(.8,.35,.5))));c+=F*(vec3(.05,.07,.10)*(.6+.6*r.y)+sb*vec3(.8,.9,1.)*1.2)*ed;}}
 float h=L*.5;for(int i=0;i<12;i++){vec3 a,b;int k=i/4,j=i%4;float u=float(j%2)*2.-1.,v=float(j/2)*2.-1.;if(k==0){a=vec3(-h,u*h,v*h);b=vec3(h,u*h,v*h);}else if(k==1){a=vec3(u*h,-h,v*h);b=vec3(u*h,h,v*h);}else{a=vec3(u*h,v*h,-h);b=vec3(u*h,v*h,h);}
  vec3 off=vec3(0,G+h,0);float tt;float ds=seg(o_,d,a+off,b+off,tt);float w=.011+tt*wpx*.7;c+=vec3(.55,.78,.95)*ed*(exp(-ds*ds/(w*w))*.55*min(1.,.011/w*1.6+.3)+exp(-ds/.05)*.030);}
 return c;}
void main(){vec3 rd=normalize(cR*vec3((uv.x-.5)*1920./cf,(uv.y-.5)*1080./cf,1));vec3 c=vec3(.004,.006,.011)*(1.+rd.y);
 c+=vec3(.010,.013,.022)*exp(-pow((rd.y-.02)*5.,2.));
 if(rd.y<-.001){float t=-cp.y/rd.y;vec3 p=cp+rd*t;float n=fb3(vec3(p.xz*1.3,1.));float F=.05+.75*pow(1.-abs(rd.y),4.);vec3 r=normalize(vec3(rd.x,-rd.y,rd.z)+(vec3(h3(floor(p*240.)),0,h3(floor(p*240.)+5.))-.5)*.018);
  vec3 rf=look(p,r,1./cf);float dd=dot(p.xz,p.xz);vec3 pool=vec3(.05,.42,.62)*glow*L*L*L*.050/(dd+L*L*.7)+vec3(.05,.06,.085)*exp(-dd/14.);
  c=mix(c,(pool*(.5+.7*n)*.55+rf*F*(.75+.5*n)),exp(-max(t-9.,0.)*.09));}
 c+=look(cp,rd,1./cf);o=vec4(c,1);}''')
SPH=ctx.program(vertex_shader='''#version 330
in vec2 q;in vec4 pr;in vec4 mt;uniform vec3 cp;uniform mat3 cR;uniform float cf;uniform float flip;out vec3 Wd;flat out vec4 P;flat out vec4 M;
void main(){vec3 c=pr.xyz;c.y*=flip;vec3 d=normalize(c-cp);vec3 r=normalize(cross(d,vec3(0,1,0)));vec3 u=cross(r,d);float k=pr.w*1.12;Wd=c+(r*q.x+u*q.y)*k;P=vec4(c,pr.w);M=mt;vec3 v=transpose(cR)*(Wd-cp);gl_Position=vec4(v.x*cf/960.,v.y*cf/540.,0,v.z);}''',
fragment_shader='''#version 330
in vec3 Wd;flat in vec4 P;flat in vec4 M;uniform vec3 cp;uniform float cf,flip,glow,dim;out vec4 o;
void main(){vec3 rd=normalize(Wd-cp);vec3 oc=cp-P.xyz;float b=dot(oc,rd);float d2=dot(oc,oc)-b*b;float d=sqrt(max(d2,0.));float px=length(oc)/cf;float a=smoothstep(P.w+.6*px,P.w-.6*px,d);if(a<=0.)discard;
 float h=sqrt(max(P.w*P.w-d2,0.));vec3 n=(cp+rd*(-b-h)-P.xyz)/P.w;n.y*=flip;vec3 v=vec3(rd.x,rd.y*flip,rd.z);float nv=clamp(-dot(n,v),0.,1.);vec3 r=reflect(v,n);
 vec3 L1=normalize(vec3(-.5,.75,.45)),L2=normalize(vec3(.8,.35,.5));vec3 en=vec3(.05,.06,.08)*(1.+r.y)+vec3(.03,.22,.32)*glow*(.8+.3*r.y)+2.6*smoothstep(.86,.97,dot(r,L1))*vec3(1.,.96,.9)+1.1*smoothstep(.93,.98,dot(r,L2))*vec3(.7,.85,1.);
 vec3 F=M.rgb+(1.-M.rgb)*pow(1.-nv,5.);vec3 c=F*en+M.rgb*(max(dot(n,L1),0.)*.55+.05);o=vec4(c*a*dim,a*M.w*dim);}''')
sb=ctx.buffer(reserve=32*4000,dynamic=True);SV=ctx.vertex_array(SPH,[(qv,'2f','q'),(sb,'4f 4f/i','pr','mt')])
def grains(c,P,r,col,glow,flip=1,dim=1.):
    od=np.argsort(-np.linalg.norm(P*[1,flip,1]-c.pos,axis=1));a=np.concatenate([P,np.broadcast_to(r,(len(P),))[:,None],col,np.ones((len(P),1))],1)[od].astype('f4');camu(SPH,c);SPH['flip']=float(flip);SPH['glow']=float(glow);SPH['dim']=float(dim);sb.orphan();sb.write(a.tobytes());add();SV.render(moderngl.TRIANGLE_STRIP,4,instances=len(a))
# ---------------- Earth and a ball of space the same size
from PIL import Image
def _im(n,ch):
    im=Image.open('a/'+n).convert('RGB' if ch==3 else 'L').transpose(1);t=ctx.texture(im.size,ch,im.tobytes());t.build_mipmaps();t.repeat_x=True;t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);return t
_E=None
EAR=Pass(NOI+'''uniform sampler2D day,wat;uniform vec4 e,b;uniform float rot,glow,tm,ka,kb;
vec3 sun=normalize(vec3(-.62,.35,.70));
void main(){vec2 p=(uv-.5)*vec2(1920,1080);vec3 c=vec3(0);
 {vec2 d=(p-e.xy)/e.z;float r=length(d);if(r<1.){vec3 n=vec3(d,sqrt(1.-r*r));vec3 g=n;float ct=.92,st=.39;g.yz=mat2(ct,-st,st,ct)*g.yz;float lo=atan(g.x,g.z)+rot,la=asin(clamp(g.y,-1.,1.));vec2 q=vec2(lo/6.28318+.5,la/3.14159+.5);
   vec2 dx=dFdx(q),dy=dFdy(q);if(abs(dx.x)>.5)dx.x=0.;if(abs(dy.x)>.5)dy.x=0.;vec3 a=pow(textureGrad(day,q,dx,dy).rgb,vec3(2.2))*1.25;float w=textureGrad(wat,q,dx,dy).r;
   float cl=smoothstep(.50,.80,fb3(g*3.2+vec3(tm*.01,0,3.)+1.2*fb3(g*2.4+5.)))*.85;float df=max(dot(n,sun),0.);float sf=smoothstep(0.,.25,df);vec3 h=normalize(sun+vec3(0,0,1));
   vec3 s=mix(a,vec3(.80),cl)*df*1.7+w*(1.-cl)*pow(max(dot(n,h),0.),70.)*vec3(1.,.85,.6)*.7;float rim=pow(1.-n.z,3.);s+=vec3(.12,.34,.95)*rim*(.05+1.2*sf);c+=s*ka*smoothstep(1.,1.-1.6/e.z,r);}
  else c+=vec3(.10,.30,.9)*exp(-(r-1.)*30.)*smoothstep(-.35,.6,dot(vec3(d/r,0),sun))*.65*ka;}
 {vec2 d=(p-b.xy)/b.z;float r=length(d);if(r<1.){float l=2.*sqrt(1.-r*r);float n=0.;for(int i=0;i<5;i++){float z=(float(i)/4.-.5)*l;n+=fb3(vec3(d,z)*2.+vec3(0,tm*.1,9.));}n/=5.;c+=vec3(.05,.42,.62)*l*(.45+1.1*n)*glow*.42*kb;}
  float w=1.3/b.z;c+=vec3(.45,.75,.95)*exp(-pow((r-1.)/w/1.2,2.))*.6*kb*min(1.,b.z/60.);c+=vec3(.05,.42,.62)*exp(-abs(r-1.)*14.)*.10*kb;}
 o=vec4(c,1);}''')
def earth(e,b,rot,glow,tm,ka,kb):
    global _E
    if _E is None:_E=(_im('earth-day.jpg',3),_im('earth-water.png',1))
    EAR(fb,day=_E[0],wat=_E[1],e=(*e,0.),b=(*b,0.),rot=float(rot),glow=float(glow),tm=float(tm),ka=float(ka),kb=float(kb))
PL=Pass('uniform sampler2D s;uniform vec3 v;uniform float g;void main(){vec2 q=(uv-.5)/v.z+.5+v.xy;o=vec4(texture(s,q).rgb*g,1);}')
_PL={}
def plate(n,x=0,y=0,z=1.,g=1.):
    if n not in _PL:a=np.load(f'a/{n}.npy')[...,:3];_PL[n]=tex(a.shape[1],a.shape[0],3,'f2',np.ascontiguousarray(a[::-1]).tobytes())
    PL(fb,s=_PL[n],v=(x,y,z),g=float(g))
# ---------------- a field of glass beads, any number
BEA=Pass(NOI+'''uniform vec3 cp;uniform mat3 cR;uniform float cf,rk;uniform vec2 nn;uniform vec2 red;uniform float nk;
void main(){vec3 rd=normalize(cR*vec3((uv.x-.5)*1920./cf,(uv.y-.5)*1080./cf,1));vec3 c=vec3(.0022,.003,.006);if(rd.y>-.002){o=vec4(c,1);return;}
 float t=-cp.y/rd.y;vec3 p=cp+rd*t;vec2 h=nn*.5;float n=fb3(vec3(p.xz*.25,1.));c=vec3(.006,.008,.014)*(.6+.8*n)*exp(-length(p.xz)/(h.x*3.+20.));
 float fp=t/cf/abs(rd.y)*.6+t/cf*.4;
 if(all(lessThan(abs(p.xz),h))){vec2 g=p.xz+h;vec2 id=floor(g),f=fract(g)-.5;float s=smoothstep(.12,.42,fp);
  float d=length(f);float R=.34;float al=smoothstep(R+fp*.6,R-fp*.6,d);float nz=sqrt(max(0.,1.-d*d/R/R));vec3 N=normalize(vec3(f.x/R,nz,f.y/R));vec3 r=reflect(rd,N);float F=.05+.9*pow(1.-max(-dot(N,rd),0.),5.);
  float br=.75+.5*h3(vec3(id,3.));vec3 b=vec3(.05,.21,.34)*(.35+.9*nz*nz)*br+F*vec3(.10,.15,.22)*(1.+r.y)+smoothstep(.93,.985,dot(r,normalize(vec3(-.35,.8,-.45))))*vec3(1.3,1.5,1.7);
  vec3 fl=c+vec3(.012,.05,.08)*(1.-smoothstep(R,.7,d))*.5;vec3 near=mix(fl,b,al);vec3 far=vec3(.030,.115,.185)*(.86+.28*fb3(vec3(p.xz*.02,4.)));c=mix(near,far,s);
  if(all(equal(id,red)))c=mix(c,mix(fl,vec3(3.4,.32,.10)*(.4+nz)+.5*b,al),(1.-s)*rk);}
 vec2 q=red+.5-h;float rr=length(p.xz-q);c+=vec3(1.6,.20,.06)*rk*.10/(1.+rr*rr*.9);
 o=vec4(c*(.75+.25*exp(-length(p.xz)/h.x)),1);}''')
def beads(c,nx,nz,red,rk):
    camu(BEA.p,c);BEA(fb,nn=(float(nx),float(nz)),red=(float(red[0]),float(red[1])),rk=float(rk))
    p=np.array([red[0]+.5-nx/2,.1,red[1]+.5-nz/2]);xy,z=c(p[None]);s=max(c.px(z)[0]*.5,5.);k=rk*np.clip((9-c.px(z)[0]*.34)/7,0,1)
    add();dots(xy,[s*4.],[np.array([3.,.35,.10])*k*1.0]);dots(xy,[max(s*1.0,4.5)],[np.array([6.,1.2,.5])*k]);return xy[0]
