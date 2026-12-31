from eng import *
from scipy.fft import rfft2,irfft2
from scipy.ndimage import gaussian_filter
TH=2*np.pi
R1=tex(960,540);R1f=ctx.framebuffer([R1]);R2=tex(960,540);R2f=ctx.framebuffer([R2])
LMN=384;LMt=ctx.texture((LMN,LMN),3,dtype='f4');LMt.filter=(moderngl.LINEAR,)*2;LMt.repeat_x=LMt.repeat_y=False
COM='''uniform vec3 cp;uniform mat3 cR;uniform float cf;uniform vec4 reg;uniform sampler2D lm;
vec3 LM(vec2 p){vec2 q=(p-reg.xy)/reg.zw;vec2 e=smoothstep(vec2(0),vec2(.04),q)*smoothstep(vec2(1),vec2(.96),q);return texture(lm,q).rgb*e.x*e.y;}
vec3 env(vec3 p,vec3 r){vec3 s=mix(vec3(.004,.006,.011),vec3(.030,.042,.070),clamp(r.y*.7+.3,0.,1.));s+=smoothstep(.90,.985,dot(r,normalize(vec3(-.45,.80,.40))))*vec3(.40,.50,.66);
 if(r.y<-.02){vec2 h=p.xz+r.xz*(p.y/-r.y);s+=LM(h)*.10;}return s;}
'''
def camu(p,c):
    for n,v in(('cp',tuple(c.pos)),('cR',tuple(c.R.astype('f4').ravel())),('cf',float(c.f))):
        if n in p:p[n]=v
# cR given row-major -> GLSL columns are right,up,fwd : world = cR*vec(cam)
FL=Pass(COM+'''uniform sampler2D rf;uniform vec3 pool;uniform float refl;
float h2(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+1.),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vn(p);p=p*2.03+7.1;a*=.5;}return s;}
void main(){vec3 rd=normalize(cR*vec3((uv.x-.5)*1920./cf,(uv.y-.5)*1080./cf,1));vec3 c=vec3(.0025,.0035,.006);
 if(rd.y<-.001){float t=-cp.y/rd.y;vec3 p=cp+rd*t;float n=fb(p.xz*1.7),m=fb(p.xz*9.+3.);vec3 al=vec3(.10,.115,.14)*(.55+.9*n)*(.8+.4*m);
  float F=.05+.75*pow(1.-abs(rd.y),4.);vec2 d=(p.xz-pool.xy)/pool.z;vec3 k=vec3(.05,.065,.10)*exp(-dot(d,d));
  vec3 w=al*(LM(p.xz)+k)+texture(rf,uv).rgb*F*refl*(.75+.5*m);c=mix(c,w,exp(-max(t-9.,0.)*.045));}
 o=vec4(c,1);}''')
SPH=ctx.program(vertex_shader='''#version 330
in vec2 q;in vec4 pr;in vec4 st;in vec4 mt;uniform vec3 cp;uniform mat3 cR;uniform float cf;uniform float flip;out vec3 W;flat out vec4 P;flat out vec4 S;flat out vec4 M;
void main(){vec3 c=pr.xyz;c.y*=flip;vec3 d=normalize(c-cp);vec3 r=normalize(cross(d,vec3(0,1,0)));vec3 u=cross(r,d);float k=pr.w*1.12;W=c+(r*q.x+u*q.y)*k;P=vec4(c,pr.w);S=st;M=mt;vec3 v=transpose(cR)*(W-cp);gl_Position=vec4(v.x*cf/960.,v.y*cf/540.,0,v.z);if(dot(c-cp,cR[2])<.05)gl_Position=vec4(9,9,9,1);}''',
fragment_shader='#version 330\n'+COM+'''in vec3 W;flat in vec4 P;flat in vec4 S;flat in vec4 M;uniform float flip;out vec4 o;
void main(){vec3 rd=normalize(W-cp);vec3 oc=cp-P.xyz;float b=dot(oc,rd);float d2=dot(oc,oc)-b*b;float d=sqrt(max(d2,0.));float px=length(P.xyz-cp)/cf;float a=smoothstep(P.w+.6*px,P.w-.6*px,d);if(a<=0.)discard;
 float h=sqrt(max(P.w*P.w-d2,0.));vec3 p=cp+rd*(-b-h);vec3 n=(p-P.xyz)/P.w;float nv=clamp(-dot(n,rd),0.,1.);
 vec3 nn=vec3(n.x,n.y*flip,n.z),r2=reflect(vec3(rd.x,rd.y*flip,rd.z),nn);vec3 pp=vec3(p.x,p.y*flip,p.z);
 float F=.04+.96*pow(1.-nv,5.);vec3 c=env(pp,r2)*F*1.5;vec3 L=LM(pp.xz);
 if(M.w>.5){float k=clamp(dot(nn,normalize(vec3(-.45,.8,.4))),0.,1.);c=M.rgb*(L*(.55-.45*nn.y)+vec3(.06,.07,.09)*k+.01)+env(pp,r2)*F*.15;o=vec4(c*a,a);return;}
 c+=L*(.5-.5*nn.y)*vec3(.030,.034,.040)+vec3(.004,.006,.010);
 float e=S.x,g=S.y,f=S.z;
 c+=e*(vec3(.95,.33,.05)*(.20+.80*pow(nv,1.6))+vec3(2.1,1.15,.40)*pow(nv,11.));
 c+=g*(vec3(.006,.021,.047)*(.35+.9*nv*nv)+vec3(.012,.04,.08)*pow(1.-nv,2.5));
 c+=f*vec3(3.2,4.2,5.2)*(.3+nv);
 if(M.w<-.5){float al=clamp(.10+F*1.2,0.,1.);c=env(pp,r2)*(F*3.+.25)+vec3(.035,.08,.13)*(.4+pow(1.-nv,2.)*2.)+S.x*vec3(.5,.2,.04)*0.;o=vec4(c*a,al*a);return;}
 o=vec4(c*a,a);}''')
qv=ctx.buffer(np.array([-1,-1,1,-1,-1,1,1,1],'f4').tobytes());ib=ctx.buffer(reserve=48*40000,dynamic=True);SV=ctx.vertex_array(SPH,[(qv,'2f','q'),(ib,'4f 4f 4f/i','pr','st','mt')])
def lightmap(reg,P,h,I,col,extra=()):
    x0,z0,w,d=reg;n=LMN;out=np.zeros((n,n,3))
    gx=(np.arange(n)-n//2)*w/n;gz=(np.arange(n)-n//2)*d/n;r2=gx[None]**2+gz[:,None]**2
    for J,c in zip(I,col):
        if J.max()<=1e-4: continue
        u=(P[:,0]-x0)/w*n-.5;v=(P[:,2]-z0)/d*n-.5;i=np.floor(u).astype(int);j=np.floor(v).astype(int);fu=u-i;fv=v-j;g=np.zeros((n,n))
        for a in(0,1):
            for b in(0,1):
                ii,jj=i+a,j+b;k=(ii>=0)&(ii<n)&(jj>=0)&(jj<n);np.add.at(g,(jj[k],ii[k]),(J*(fu if a else 1-fu)*(fv if b else 1-fv))[k])
        hh=max(h,1.2*w/n);K=h**2*hh/(r2+hh*hh)**1.5;L=np.maximum(irfft2(rfft2(g)*rfft2(np.fft.ifftshift(K)),(n,n)),0);out+=L[...,None]*np.array(c)
    for p,ii,c in extra:
        X=x0+(np.arange(n)+.5)*w/n-p[0];Z=z0+(np.arange(n)+.5)*d/n-p[2];out+=(ii*p[1]/(X[None]**2+Z[:,None]**2+p[1]**2)**1.5)[...,None]*np.array(c)
    LMt.write(out.astype('f4').tobytes())
def spheres(c,P,r,S,M,flip,order):
    camu(SPH,c);SPH['flip']=float(flip);a=np.concatenate([P,r[:,None],S,M],1)[order].astype('f4');ib.orphan();ib.write(a.tobytes());LMt.use(3);SPH['lm']=3;SV.render(moderngl.TRIANGLE_STRIP,4,instances=len(a))
def field(c,P,r,e,g,f,pool=(0,0,6),gain=1.,marg=3.,refl=1.,M=None,extra=(),mirror=None,after=None):
    """lamps: e amber, g nitrogen glow, f flash"""
    P=np.asarray(P,float);n=len(P);r=np.broadcast_to(np.asarray(r,float),(n,));e,g,f=(np.broadcast_to(np.asarray(q,float),(n,)) for q in(e,g,f));M=np.zeros((n,4)) if M is None else M
    x0,x1,z0,z1=P[:,0].min()-marg,P[:,0].max()+marg,P[:,2].min()-marg,P[:,2].max()+marg;reg=(x0,z0,x1-x0,z1-z0)
    lit=M[:,3]==0
    lightmap(reg,P,float(np.median(r[lit])) if lit.any() else .2,((e+0)*lit*gain,(g*.05+f*1.6)*lit*gain),((1.5,.62,.14),(.4,.8,1.3)),extra)
    S=np.stack([e,g,f,e*0],1);od=np.argsort(-np.linalg.norm(P-c.pos,axis=1))
    for p in(SPH,FL.p,):
        if 'reg' in p:p['reg']=reg
    R1f.use();ctx.clear(0,0,0,0);add();spheres(c,P,r,S,M,-1,od)
    if mirror:mirror()
    ctx.disable(moderngl.BLEND)
    BQ(R2f,s=R1,d=(1/960,0));BQ(R1f,s=R2,d=(0,1/540))
    camu(FL.p,c);FL(fb,rf=R1,lm=LMt,pool=pool,refl=float(refl));fb.use();add();spheres(c,P,r,S,M,1,od)
BQ=Pass('uniform sampler2D s;uniform vec2 d;void main(){vec4 c=texture(s,uv)*.2;for(int i=1;i<5;i++){float w=exp(-float(i*i)*.12)*.17;c+=w*(texture(s,uv+d*float(i)*1.4)+texture(s,uv-d*float(i)*1.4));}o=c;}')
# ---------- plates
_P={}
def plate(n):
    if n not in _P:
        a=np.load(f'a/{n}.npy');h,w=a.shape[:2];_P[n]=tex(w,h,3,'f2',np.ascontiguousarray(a[::-1]).tobytes())
    return _P[n]
PLS=Pass('''uniform sampler2D a,b,c,nz;uniform vec3 wa,wb,wc;uniform vec3 v;uniform float mixn;void main(){vec2 q=(uv-.5)/v.z+v.xy;vec3 A=texture(a,q).rgb,B=texture(b,q).rgb,D=texture(c,q).rgb;
 if(mixn>=0.){float n=texture(nz,q).r;float k=smoothstep(n-.12,n+.12,mixn*1.3-.15);o=vec4(mix(A,B,k)*wa,1);}else o=vec4(A*wa+B*wb+D*wc,1);}''')
_n=np.random.default_rng(2).normal(size=(270,480));_n=gaussian_filter(_n,1.2)*3+gaussian_filter(_n,8)*14;_n=(np.argsort(np.argsort(_n.ravel())).reshape(_n.shape)/_n.size);NZ=tex(480,270,1,'f4',_n.astype('f4').tobytes())
def plates(names,ws,v=(.5,.5,1),mixn=-1.):
    n=list(names)+[names[0]]*(3-len(names));w=list(ws)+[(0,0,0)]*(3-len(ws));ctx.disable(moderngl.BLEND);PLS(fb,a=plate(n[0]),b=plate(n[1]),c=plate(n[2]),nz=NZ,wa=w[0],wb=w[1],wc=w[2],v=v,mixn=float(mixn));fb.use();add()
def pv(p,v): # plate coords (x right,y down 0..1) -> px
    p=np.asarray(p,float);return np.stack([((p[...,0]-v[0])*v[2]+.5)*1920,((p[...,1]-(1-v[1]))*v[2]+.5)*1080],-1)
def clear(c=(0,0,0)): fb.use();ctx.clear(*c,0);add()
# ---------- candle + flame
CAN=Pass(COM+'''uniform vec3 cc;uniform vec4 cd;uniform float t,flip;uniform vec3 lp;uniform float li;
float sd(vec3 p){p-=cc;float R=cd.x+.012*sin(atan(p.z,p.x)*5.+1.)*smoothstep(cd.y-1.,cd.y,p.y);vec2 d=vec2(length(p.xz)-R+.05,abs(p.y-cd.y*.5)-cd.y*.5+.05);float s=min(max(d.x,d.y),0.)+length(max(d,0.))-.05;
 s=max(s,-(length((p-vec3(0,cd.y+.16,0))*vec3(1,1.6,1))-.36)*.6);float pu=length((p-vec3(0,.0,0))/vec3(cd.w,.07,cd.w))-1.;s=min(s,pu*.06);
 vec3 w=p-vec3(0,cd.y+.02,0);w.x-=.05*w.y;s=min(s,max(length(w.xz)-.022,abs(w.y)-.12));return s;}
void main(){vec3 rd=normalize(cR*vec3((uv.x-.5)*1920./cf,(uv.y-.5)*1080./cf,1));vec3 ro=cp;ro.y*=flip;rd.y*=flip;if(flip<0.){}
 vec3 c=vec3(0);float al=0.;vec3 oc=ro-cc;float a=dot(rd.xz,rd.xz),b=dot(oc.xz,rd.xz),q=b*b-a*(dot(oc.xz,oc.xz)-1.6);
 if(q>0.){float s=max((-b-sqrt(q))/a,0.);bool hit=false;for(int i=0;i<70;i++){vec3 p=ro+rd*s;float d=sd(p);if(d<.0015*s*.3){hit=true;break;}s+=d*.8;if(s>(-b+sqrt(q))/a||p.y<-.05)break;}
  if(hit){vec3 p=ro+rd*s;vec2 e=vec2(.004,0);vec3 n=normalize(vec3(sd(p+e.xyy)-sd(p-e.xyy),sd(p+e.yxy)-sd(p-e.yxy),sd(p+e.yyx)-sd(p-e.yyx)));vec3 l=p-cc;bool wk=length(l.xz-vec2(.05*(l.y-cd.y-.02),0))<.03&&l.y>cd.y-.14;
   vec3 wax=vec3(.80,.70,.55);float dep=cd.y-l.y;c=wax*(cd.z*vec3(1.5,.62,.17)*(exp(-max(dep,0.)*1.7)*1.1+.03));vec3 L=lp-p;float d2=dot(L,L);c+=wax*vec3(1.4,.6,.15)*li*max(dot(n,normalize(L))*.75+.25,0.)/d2*.35;
   c+=wax*vec3(.05,.065,.10)*max(dot(n,normalize(vec3(-.45,.8,.4))),0.);c+=LM(p.xz)*wax*.10*max(-n.y+.4,0.);vec3 r=reflect(rd,n);c+=env(p,r)*(.04+.5*pow(1.-abs(dot(n,rd)),5.));if(wk)c=vec3(.01)+cd.z*vec3(1.2,.3,.05)*smoothstep(.02,.12,l.y-cd.y);al=1.;}
 }
 // flame on camera-facing plane through the axis
 if(cd.z>.001){vec3 fo=cc+vec3(.01,cd.y+.10,0);vec3 fw=normalize(vec3(cp.x-fo.x,0,cp.z-fo.z));float s=dot(fo-ro,fw)/dot(rd,fw);vec3 p=ro+rd*s-fo;vec3 rt=normalize(cross(vec3(0,1,0),fw));float x=dot(p,rt),y=p.y;x-=.035*sin(t*5.1+y*3.)*y+.02*sin(t*9.3+y*6.)*y;
  float H=.78*(1.+.05*sin(t*7.)+.04*sin(t*11.7+1.));float u=clamp(y/H,0.,1.);float w=.135*pow(max(u,0.)+.03,.42)*pow(1.-u,.75)*1.75;float in_=(y>-.02&&y<H)?1.:0.;float k=in_*smoothstep(1.,.25,abs(x)/max(w,.001));
  vec3 fc=mix(vec3(3.4,1.9,.75),vec3(2.6,.95,.18),smoothstep(.45,1.,u))*mix(.35,1.,smoothstep(.05,.35,u));fc+=vec3(.05,.16,.7)*smoothstep(.22,.0,u);c=c*(1.-.75*k*cd.z)+fc*k*cd.z*1.25;al=max(al,.75*k*cd.z);
  c+=vec3(1.,.42,.10)*.10*cd.z*exp(-dot(vec2(x,y-.3),vec2(x,y-.3))*3.);}
 o=vec4(c,al);}''')
def candle(c,pos,R,H,fl,pud,t,lp,li,flip,dst):
    camu(CAN.p,c);CAN(dst,cc=pos,cd=(R,H,fl,pud),t=float(t),flip=float(flip),lp=lp,li=float(li),lm=LMt)
# ---------- coins (analytic short cylinders)
def _coin():
    im=Image.new('L',(1024,512),110);d=ImageDraw.Draw(im)
    for k,ch in enumerate('HT'):
        x=256+512*k;d.ellipse([x-246,10,x+246,502],fill=165);d.ellipse([x-222,34,x+222,478],fill=95);d.text((x,262),ch,font=ImageFont.truetype('fonts/cormorant-garamond-latin-600-normal.ttf',370),fill=200,anchor='mm')
        for a in np.linspace(0,TH,60,endpoint=False): d.ellipse([x+208*np.cos(a)-3,256+208*np.sin(a)-3,x+208*np.cos(a)+3,256+208*np.sin(a)+3],fill=165)
    a=gaussian_filter(np.array(im,float),2.2)/255;return tex(1024,512,1,'f4',a[::-1].astype('f4').copy().tobytes())
CO=Pass(COM+'''uniform vec3 cc,ax,ux;uniform float cr,dim;uniform sampler2D ct;
void main(){vec3 rd=normalize(cR*vec3((uv.x-.5)*1920./cf,(uv.y-.5)*1080./cf,1));vec3 oc=cp-cc;float bb=dot(oc,rd);if(dot(oc,oc)-bb*bb>cr*cr*1.2)discard;vec3 vx=cross(ax,ux);float th=cr*.075;float best=1e9;vec3 n=vec3(0);vec2 q=vec2(0);float side=0.;float cov=1.;
 float dn=dot(rd,ax);float sg=dn>0.?-1.:1.;float s=(sg*th-dot(oc,ax))/dn;vec3 p=oc+rd*s;vec2 w=vec2(dot(p,ux),dot(p,vx));float rr=length(w);float px=length(oc)/cf/max(abs(dn),.15);if(rr<cr+px){best=s;n=ax*sg;q=w/cr;side=sg;cov=smoothstep(cr+px*.7,cr-px*.7,rr);}
 vec3 O=oc-ax*dot(oc,ax),D=rd-ax*dn;float A=dot(D,D),B=dot(O,D),C=B*B-A*(dot(O,O)-cr*cr);if(C>0.){float s2=(-B-sqrt(C))/A;float hh=dot(oc,ax)+dn*s2;if(abs(hh)<th&&(s2<best||cov<1.)){best=s2;vec3 pr=O+D*s2;n=pr/cr;side=0.;cov=1.;}}
 if(best>1e8)discard;
 if(side!=0.){vec2 e=vec2(.006,0);vec2 k=vec2(q.x*(side>0.?1.:1.),q.y*side);vec2 tuv=vec2((k.x*.5*.965+.5)*.5+(side>0.?0.:.5),k.y*.5*.965+.5);float h0=texture(ct,tuv-e.xy*.5).r,h1=texture(ct,tuv+e.xy*.5).r,h2=texture(ct,tuv-e.yx).r,h3=texture(ct,tuv+e.yx).r;n=normalize(n-ux*(h1-h0)*.9-vx*side*(h3-h2)*.9);}
 vec3 r=reflect(rd,n),P=oc+cp-cp+rd*best+cc;vec3 e=vec3(.05,.06,.08)+vec3(1.1,1.05,1.)*pow(clamp(dot(r,normalize(vec3(-.35,.55,.75))),0.,1.),5.)+vec3(.35,.45,.6)*pow(clamp(dot(r,normalize(vec3(.8,.3,.4))),0.,1.),8.)+env(P,r)*1.2+LM(cc.xz)*.10*(.6-.4*n.y);
 o=vec4(vec3(1.0,.60,.17)*e*1.35,1.)*cov*dim;}''')
_ct=[None]
def coin(c,pos,ax,cr,dim=1.):
    if _ct[0] is None:_ct[0]=_coin()
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);camu(CO.p,c);ux=np.array([1.,0,0]);xy,z=c(np.array(pos));rp=int(cr*c.f/z*1.2)+4;x,y=xy
    ctx.scissor=(max(0,int(x-rp)),max(0,int(1080-y-rp)),2*rp,2*rp);CO(fb,cc=pos,ax=ax,ux=ux,cr=float(cr),dim=float(dim),ct=_ct[0],lm=LMt);ctx.scissor=None
# ---------- flames alone, Earth, tree rings
FLM=Pass('''uniform vec2 c;uniform float s,t,a;float h2(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+1.),f.x),f.y);}
void main(){vec2 p=vec2(gl_FragCoord.x-c.x,gl_FragCoord.y-(1080.-c.y))/s;if(abs(p.x)>1.6||p.y<-.4||p.y>3.)discard;vec2 q=p*vec2(2.2,1.3)-vec2(0,t*2.2);float n=vn(q)*.6+vn(q*2.1+3.)*.28+vn(q*4.3)*.14;float u=(p.y+.25)/2.6;float w=1.15*pow(clamp(1.-u,0.,1.),.7);float k=smoothstep(0.,.55,n+.35-u*1.15-pow(abs(p.x)/max(w,.01),2.)*.75+.12)*smoothstep(-.3,.0,p.y);
 k*=k;o=vec4(vec3(2.6,.85,.13)*k+vec3(1.2,1.1,.5)*pow(k,4.),k*.25)*a;}''')
EA=Pass('''uniform sampler2D d,w;uniform float rot,hot,a;uniform vec3 c;float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+1.),f.x),f.y),f.z);}
void main(){vec2 q=(gl_FragCoord.xy-vec2(c.x,1080.-c.y))/c.z;float r=length(q);vec3 L=normalize(vec3(-.65,.35,.55));vec3 o3=vec3(0);float al=0.;
 if(r<1.01){float z=sqrt(max(1.-r*r,0.));vec3 n=vec3(q,z);float ct=cos(.4),st=sin(.4);vec3 m=vec3(n.x,n.y*ct-n.z*st,n.y*st+n.z*ct);float lon=atan(m.x,m.z)+rot,lat=asin(clamp(m.y,-1.,1.));vec2 t=vec2(lon/6.28318+.5,lat/3.14159+.5);vec3 g=pow(textureGrad(d,t,vec2(1./c.z/3.,0),vec2(0,1./c.z/3.)).rgb,vec3(2.2));float df=max(dot(n,L),0.);float wt=textureGrad(w,t,vec2(.001,0),vec2(0,.001)).r;
  vec3 b=g*(df*.85+.008)+wt*vec3(1.,.9,.7)*pow(max(dot(reflect(vec3(0,0,-1),n),L),0.),30.)*.35;vec3 s=vec3(cos(rot)*m.x+sin(rot)*m.z,m.y,-sin(rot)*m.x+cos(rot)*m.z);float k=0.,am=.5;vec3 p=s*3.;for(int i=0;i<5;i++){k+=am*abs(vn(p)*2.-1.);p*=2.1;am*=.5;}
  vec3 lv=mix(vec3(2.4,.75,.10),vec3(.05,.02,.015),smoothstep(.10,.42,k))+vec3(.10,.05,.035)*df;o3=mix(b,lv,hot);o3+=mix(vec3(.10,.25,.6),vec3(.7,.2,.05),hot)*pow(1.-z,3.)*(df*1.2+.05);al=smoothstep(1.003,.997,r);o3*=al;}
 else o3=mix(vec3(.10,.25,.6),vec3(.8,.22,.04),hot)*exp(-(r-1.)*30.)*max(dot(normalize(q),normalize(L.xy))*.5+.45,0.)*.35;
 o=vec4(o3,al)*a;}''')
def earth(x,y,r,rot,hot,a):
    if 'ed' not in _P:
        for k,f in(('ed','a/earth-day.jpg'),('ew','a/earth-water.png')):
            im=Image.open(f).convert('RGB').resize((4096,2048));t=ctx.texture((4096,2048),3,np.ascontiguousarray(np.array(im)[::-1]).tobytes());t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);_P[k]=t
    EA(fb,d=_P['ed'],w=_P['ew'],rot=float(rot),hot=float(hot),a=float(a),c=(x,y,r))
RG=Pass('''uniform vec3 v;uniform float a,sw;float h2(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+1.),f.x),f.y);}
void main(){vec2 p=(gl_FragCoord.xy-vec2(960,540))/v.z+v.xy;float th=atan(p.y,p.x);float r=length(p);vec2 dr=p/max(r,1e-3);float w=r*(1.+.035*sin(th*2.+.7)+.03*vn(dr*1.6+3.)+.012*vn(dr*7.));float u=w*30.;float id=0.;u+=2.4*vn(vec2(w*2.2,4.))+1.2*vn(vec2(w*9.,1.));id=floor(u);float f=fract(u);float late=smoothstep(.35,.95,f)*(1.-smoothstep(.96,1.,f));
 vec3 c=mix(vec3(.62,.38,.18),vec3(.20,.085,.03),late*(.55+.45*h2(vec2(id,2.))));c*=mix(1.,.72,smoothstep(.55,.0,w))*(.86+.22*h2(vec2(id,9.)));float ry=vn(vec2(th*260.,w*9.));c*=.90+.18*ry;float g=vn(p*900.);c*=.9+.2*g;float ck=smoothstep(.012,.0,abs(th-1.9+.12*vn(vec2(w*6.,2.))-.06)*r)*smoothstep(.0,.3,r)*.7;c*=1.-ck;
 float R=1.55;float k=smoothstep(R+.004,R-.004,w);vec3 bk=vec3(.05,.03,.02)*(.5+.8*vn(vec2(th*40.,w*30.)));c=mix(bk,c,k);float k2=smoothstep(R+.10+.02*vn(dr*20.),R+.09,w);
 float li=.55+.55*exp(-dot(p-vec2(-.5,.5),p-vec2(-.5,.5))*.8);c*=li*.62;float band=smoothstep(1.2,0.,abs(id-sw))*step(.5,sw);c+=vec3(1.,.5,.12)*band*.55*k;o=vec4(c*k2,k2)*a;}''')
