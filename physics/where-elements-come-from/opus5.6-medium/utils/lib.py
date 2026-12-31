from core import *
from el import *
from PIL import Image,ImageDraw
sm=lambda a,b,t:float(ss(a,b,t))
# ---------------------------------------------------------------- table
CS=256
def _atlas():
    import os
    f='cache/atlas.png'
    if not os.path.exists(f):
        A=Image.new('L',(18*CS,9*CS),0);d=ImageDraw.Draw(A)
        for z in range(1,119):
            c,r=pos(z);x,y=c*CS,r*CS;d.text((x+CS*.5,y+CS*.60),SY[z-1],font=font('im',112),fill=255,anchor='mm');d.text((x+CS*.13,y+CS*.12),str(z),font=font('im',40),fill=230,anchor='lt')
        A.save(f'cache/at{os.getpid()}.png');os.rename(f'cache/at{os.getpid()}.png',f)
    A=Image.open(f);t=ctx.texture(A.size,1,A.tobytes());t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);return t
_at=None
_t0=ctx.texture((18,9),4,dtype='f4');_t1=ctx.texture((18,9),4,dtype='f4')
for q_ in(_t0,_t1):q_.filter=(moderngl.NEAREST,)*2
FLt=ctx.texture((96,48),3,dtype='f4');FLt.filter=(moderngl.LINEAR,)*2;FLt.repeat_x=FLt.repeat_y=False
NO=ctx.texture3d((96,96,96),2,np.load('a/noise.npy').tobytes(),dtype='f2');NO.filter=(moderngl.LINEAR,)*2
TOP=9.95
def tpos(z):
    c,r=pos(z);return np.array([c+.5,TOP-r-.5-(.4 if r>6 else 0),0.])
TB=Pass('''uniform vec3 cp;uniform mat3 cR;uniform float cf,tm,amb;uniform sampler2D T0,T1,at,fl;uniform sampler3D no;uniform vec3 C[6];
float hh(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
vec3 env(vec3 r){vec3 s=vec3(.010,.014,.024)*(1.+r.y);s+=vec3(.55,.62,.75)*smoothstep(.10,.03,abs(r.y-.62-.1*r.x))*smoothstep(.9,.2,abs(r.x+.2));s+=vec3(.30,.22,.14)*smoothstep(.12,.02,abs(r.x-.75))*smoothstep(.8,.1,abs(r.y));return s;}
vec3 wall(vec3 o0,vec3 rd,float fz,out float hit){hit=0.;if(abs(rd.z)<1e-4)return vec3(0);float t=-o0.z/rd.z;if(t<=0.)return vec3(0);vec3 p=o0+rd*t;float v=9.95-p.y,u=p.x;if(v>7.&&v<7.4)return vec3(0);if(v>7.)v-=.4;if(v<0.||v>9.||u<0.||u>18.)return vec3(0);
 vec2 id=floor(vec2(u,v));vec2 q=vec2(u,v)-id-.5;q.y=-q.y;vec4 a=texelFetch(T0,ivec2(id),0),b=texelFetch(T1,ivec2(id),0);if(b.z<-.5)return vec3(0);
 float fw=(t+fz)/cf/max(abs(rd.z),.2)*.7+fz*.02;vec2 w=abs(q)-vec2(.455-.075);float d=length(max(w,0.))+min(max(w.x,w.y),0.)-.075;float m=smoothstep(fw,-fw,d);if(m<=0.)return vec3(0);hit=m;
 float bv=smoothstep(-.055,0.,d);vec2 g=normalize(q*pow(abs(q)/.455,vec2(5.))+1e-5);vec3 n=normalize(vec3(g*bv*1.3,1.));
 vec2 k=rd.xy/max(abs(rd.z),.25);vec2 q2=q+k*.16;float side=max(abs(q2.x),abs(q2.y));q2=clamp(q2,-.44,.44);float h=(q2.y+.42)/.84;
 float L=0.;vec3 c=vec3(0);float f[6]=float[6](a.x,a.y,a.z,a.w,b.x,b.y);float w0=.006*sin(q2.x*14.+tm*1.7+id.x*2.)+.004*sin(q2.x*23.-tm*2.3+id.y);float ns=texture(no,vec3(q2*.35+id*.37,tm*.03+id.x*.1)).r;
 for(int i=0;i<6;i++){if(f[i]>0.001){float l0=L,l1=L+f[i];float e=.012;float bnd=smoothstep(l0-e,l0+e,h+w0+(L==0.?1.:0.))*smoothstep(l1+.006,l1-.006,h+w0);c+=C[i]*bnd*(.55+.75*ns+.5*exp(-abs(h-l1)*30.));L=l1;}}
 vec3 top=f[4]>.001?C[4]:f[3]>.001?C[3]:f[2]>.001?C[2]:f[1]>.001?C[1]:f[5]>.001?C[5]:C[0];if(L>.001)c+=top*exp(-max(h-L,0.)*7.)*.18*step(L,h)+top*1.4*exp(-abs(h+w0-L)*55.)*step(.01,L)*step(L,.985);
 c*=1.-.45*smoothstep(.36,.45,side);c*=.34*b.w;
 vec2 tu=(id+vec2(q.x,-q.y)+.5)/vec2(18.,9.);float lod=log2(max(fw/.7*256.*1.3,1.));float gl=textureLod(at,tu,lod).r;float gs=textureLod(at,tu,max(lod,3.)+1.).r;
 vec3 r=reflect(rd,n);float F=.05+.95*pow(1.-clamp(-dot(rd,n)*sign(-rd.z*n.z),0.,1.),5.);
 c+=vec3(.008,.011,.018)*(1.+amb*4.);c*=1.-.72*clamp(gs*1.5,0.,1.)*step(.01,L);float lum=clamp(L*2.,0.,1.);c+=gl*mix(vec3(.05,.065,.09)*(1.+amb*3.),vec3(.80,.78,.74),lum*b.w);
 c+=env(vec3(r.x,r.y,abs(r.z)))*(F*3.+.06*bv)*(.35+amb);c+=vec3(.03,.04,.06)*bv*(1.+amb*2.);c+=b.z*vec3(1.2,1.25,1.4)*(.10+.9*smoothstep(-.06,-.005,d));
 return c*m;}
void main(){vec3 rd=normalize(cR*vec3((uv.x-.5)*1920./cf,(uv.y-.5)*1080./cf,1));float hit;vec3 c=wall(cp,rd,0.,hit);
 if(hit<1.&&rd.y<-.0005){float t=-cp.y/rd.y;vec3 p=cp+rd*t;if(p.z>-.0){float n1=texture(no,vec3(p.xz*.11,.3)).r,n2=texture(no,vec3(p.xz*.9,.7)).r;vec3 r=vec3(rd.x,-rd.y,rd.z);vec3 s=vec3(0);float h2;
   for(int i=0;i<4;i++){float j=hh(gl_FragCoord.xy+float(i)*17.3)-.5,j2=hh(gl_FragCoord.yx+float(i)*31.7)-.5;vec3 q=normalize(r+vec3(j*.012,j2*.045,0.)*(1.+n2));s+=wall(p,q,t*.6,h2);}
   float F=.10+.7*pow(1.-abs(rd.y),4.);vec3 al=vec3(.10,.11,.13)*(.4+.9*n1)*(.7+.5*n2);vec3 L=texture(fl,vec2((p.x+15.)/48.,p.z/24.)).rgb;c+=(1.-hit)*(s*.42*F*(.7+.5*n2)+al*(L+vec3(.05,.06,.09)*amb))*exp(-max(t-14.,0.)*.02);}}
 o=vec4(c,1);}''')
def table(cam,lv,fade=1.,amb=.0,sel={},t=0.,bri=None):
    """lv (119,6) fractions now filled; sel {z:strength}"""
    global _at
    if _at is None:_at=_atlas()
    a=np.zeros((9,18,8),'f4');a[...,6]=-1;E=np.zeros((9,18,3))
    for z in range(1,119):
        c,r=pos(z);a[r,c,:6]=lv[z];a[r,c,6]=sel.get(z,0.);b=1. if bri is None else bri[z];a[r,c,7]=b;E[r,c]=(lv[z][:,None]*COL).sum(0)*b+sel.get(z,0)*.3
    _t0.write(a[...,:4].tobytes());_t1.write(np.ascontiguousarray(a[...,4:]).tobytes())
    X=(np.arange(96)+.5)/96*48-15;Zz=(np.arange(48)+.5)/48*24;L=0
    ys=np.array([TOP-r-.5-(.4 if r>6 else 0) for r in range(9)]);xs=np.arange(18)+.5
    d2=(X[None,None,None,:]-xs[None,:,None,None])**2+ys[:,None,None,None]**2+Zz[None,None,:,None]**2;K=ys[:,None,None,None]*Zz[None,None,:,None]/d2**2;L=np.einsum('rczx,rck->zxk',K,E)*1.9
    FLt.write(L.astype('f4').tobytes());ctx.disable(moderngl.BLEND)
    p=TB.p;p['cp']=tuple(cam.pos);p['cR']=tuple(cam.R.astype('f4').ravel());p['cf']=float(cam.f);p['C'].write(COL.astype('f4').tobytes())
    TB(fb,T0=_t0,T1=_t1,at=_at,fl=FLt,no=NO,tm=float(t),amb=float(amb));fb.use();add()
# ---------------------------------------------------------------- stars background + lensing
_r=np.random.default_rng(12)
_s=_r.normal(size=(5200,3));_s/=np.linalg.norm(_s,axis=1,keepdims=True);_m=_r.pareto(1.6,5200)*.05+.03;_m=np.minimum(_m,1.6);_tc=_r.uniform(0,1,5200)[:,None];_sc=np.array([1.,.72,.5])*(1-_tc)+np.array([.62,.78,1.])*_tc
def sky(cam,k=1.,lens=()):
    P=cam.pos+_s*900;xy,z=cam(P);zr=(P-cam.pos)@cam.R[2];ok=zr>1;xy=xy[ok]
    for (c,re) in lens: # point-lens image position, primary image only
        d=xy-c;b=np.linalg.norm(d,axis=1)+1e-6;b2=(b+np.sqrt(b*b+4*re*re))/2;xy=c+d*(b2/b)[:,None]
    m=_m[ok];dots(xy,1.6+2.6*m**.5,_sc[ok]*(m*k*1.6)[:,None])
# ---------------------------------------------------------------- volumetric nebula (quarter-ish res)
NW,NH=640,360
nb=tex(NW,NH);nbf=ctx.framebuffer([nb])
NEB=Pass('''uniform vec3 cp,sq,cI,cO,cC,off;uniform mat3 cR;uniform float cf,R,th,na,nf,dn,core,hollow,tw,op,seed;uniform sampler3D no;
float h1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){vec3 rd=normalize(cR*vec3((uv.x-.5)*1920./cf,(uv.y-.5)*1080./cf,1));vec3 ro=cp-off;float B=(R+th*2.6)*(1.+na*.55)/min(sq.x,min(sq.y,sq.z));float b=dot(ro,rd),c=dot(ro,ro)-B*B,D=b*b-c;if(D<0.){o=vec4(0);return;}D=sqrt(D);float t0=max(-b-D,.02),t1=-b+D;if(t1<=t0){o=vec4(0);return;}
 const int N=44;float dt=(t1-t0)/float(N);float t=t0+dt*h1(gl_FragCoord.xy+seed);vec3 s=vec3(0);float T=1.;
 for(int i=0;i<N;i++){vec3 p=ro+rd*t;vec3 q=p*sq;float r=length(q);vec3 u=q/R;float ca=cos(tw*r),sa=sin(tw*r);u.xz=mat2(ca,-sa,sa,ca)*u.xz;vec2 n=texture(no,u*nf*.12+seed*.13).rg,n2=texture(no,u*nf*.31+.4+seed*.13).rg;float f=n.r*.65+n2.r*.35,rg=n.g*.6+n2.g*.4;
  float x=(r-R*(1.+na*(f-.5)))/th;float e=x>0.?exp(-x*x*2.2):mix(exp(-x*x),1.,hollow)*smoothstep(-R/th,-R/th*.5,x+.0001-(1.-hollow)*0.);float fil=smoothstep(.45,.98,rg);float d=dn*e*(.10+.35*f*f+1.6*fil*fil);
  vec3 cc=mix(cI,cO,smoothstep(.72,1.18,r/R+.35*(f-.5)));s+=T*cc*d*dt/R;s+=T*cC*core*exp(-r*r/(R*R)*14.)*dt/R;T*=exp(-d*op*dt/R);t+=dt;}
 o=vec4(s,1.-T);}''')
UP=Pass('uniform sampler2D s;uniform float k;void main(){vec2 p=1./vec2(640.,360.);vec4 c=texture(s,uv)*.28;for(int i=0;i<8;i++){float a=float(i)*.7854;float r=(i%2==0)?1.1:1.6;c+=texture(s,uv+vec2(cos(a),sin(a))*p*r)*.09;}o=c*k;}')
def nebula(cam,R=1.,th=.2,cI=(1,.5,.2),cO=(1,.2,.1),cC=(0,0,0),core=0.,na=.5,nf=3.,dn=3.,sq=(1,1,1),hollow=0.,tw=0.,op=.6,k=1.,seed=0.,off=(0,0,0)):
    if k<=.002:return
    ctx.disable(moderngl.BLEND);p=NEB.p;p['cp']=tuple(cam.pos);p['cR']=tuple(cam.R.astype('f4').ravel());p['cf']=float(cam.f)
    NEB(nbf,R=float(R),th=float(th),cI=cI,cO=cO,cC=cC,core=float(core),na=float(na),nf=float(nf),dn=float(dn),sq=sq,hollow=float(hollow),tw=float(tw),op=float(op),seed=float(seed),off=off,no=NO);fb.use();add();UP(fb,s=nb,k=float(k))
# ---------------------------------------------------------------- glowing star ball
ST=Pass('''uniform vec3 c;uniform vec3 col,hot;uniform float t,a,gr,cor,rot,str,sang;uniform sampler3D no;void main(){vec2 q=(gl_FragCoord.xy-vec2(c.x,1080.-c.y))/c.z;float ca=cos(sang),sa=sin(sang);q=mat2(ca,-sa,sa,ca)*q;q.x/=str;float r=length(q);if(r>4.)discard;vec3 o3=vec3(0);float al=0.;
 float aa=1.2/c.z;if(r<1.+aa){float z=sqrt(max(1.-r*r,0.));vec3 n=vec3(q,z);float cr=cos(rot),sr=sin(rot);n.xz=mat2(cr,-sr,sr,cr)*n.xz;float f=texture(no,n*gr*.12+t*.012).r*.6+texture(no,n*gr*.37-t*.02).r*.4,g=texture(no,n*gr*.2+t*.02+.3).g;float mu=z;vec3 k=mix(col,hot,smoothstep(.25,.85,f)*.8+.2*g);o3=k*(.35+.65*mu)*(.55+.9*f);al=smoothstep(1.+aa,1.-aa,r);o3*=al;}
 float d=max(r-1.,0.);float an=atan(q.y,q.x);float ray=texture(no,vec3(cos(an)*.4,sin(an)*.4,t*.02)).r;o3+=(1.-al)*col*cor*(exp(-d*5.)*.55+.10/(1.+d*d*10.)*smoothstep(3.,.5,d))*(.55+.9*ray);o=vec4(o3,al)*a;}''')
def star(x,y,r,col,hot,t=0,a=1.,gr=4.,cor=1.,rot=0.,str=1.,sang=0.):
    if a<=.002 or r<.3:return
    fb.use();add();ST(fb,c=(x,y,r),col=col,hot=hot,t=float(t),a=float(a),gr=float(gr),cor=float(cor),rot=float(rot),str=float(str),sang=float(sang),no=NO)
def flash(k):
    if k>.002: fb.use();add();blob(960,540,700,520,np.array([1.,.95,.88])*k);blob(960,540,2500,2500,np.array([1.,.95,.88])*k*.05)
# ---------------------------------------------------------------- nuclei
PK=np.load('a/pack.npy')
cP=np.array([.95,.17,.04]);cNn=np.array([.12,.27,.70]);tPr=(1.,.62,.48);tNe=(.70,.83,1.)
def protonmask(A,Zp,seed=0): # well mixed
    r=np.random.default_rng(seed);o=np.argsort(r.uniform(size=A));m=np.zeros(A,bool);m[o[:Zp]]=1;return m
def nucleus(cam,A,pm,c0=(0,0,0),t=0.,jig=.05,extra=None,emit=.12,scale=1.,glow=None,focus=None,ap=0.):
    """pm float (A,) 1 proton 0 neutron"""
    i=np.arange(A);J=np.stack([np.sin(t*5.3+i*1.7),np.sin(t*4.7+i*2.9+1),np.sin(t*6.1+i*4.1+2)],1)*jig
    a=t*.25;R=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])
    P=(PK[:A]+J)@R.T*scale+np.array(c0);pm=np.asarray(pm,float)[:,None];C=cP*pm+cNn*(1-pm);em=np.full(A,emit)
    if glow is not None:em=em+glow
    Q=P;r=np.full(A,1.0*scale)
    if extra is not None:Q=np.concatenate([P,extra[0]]);C=np.concatenate([C,extra[1]]);r=np.concatenate([r,np.full(len(extra[0]),scale)]);em=np.concatenate([em,np.full(len(extra[0]),emit)])
    balls(cam,Q,r,C,emit=em,focus=focus,ap=ap,seed=np.arange(len(Q))*.618%1);return P
def back(x,y,sx,sy,a):
    if a>.01:fb.use();add();blob(x,y,sx,sy,np.zeros(3),.93*a)
def cap(s,a,y=1012):
    back(960,y-8,430,24,a*.55)
    text(s,960,y,27,'i',(.88,.91,.96),a*.85,'m')
