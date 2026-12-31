from eng import *
import eng
# --------------- soft 3-D spheres (particles), lit, depth of field, painter sorted
BP=ctx.program(vertex_shader='''#version 330
in vec2 q;in vec4 pos;in vec4 col;in vec4 ex;out vec2 E;flat out vec4 C;flat out vec4 X;flat out float R;
void main(){float r=pos.z+pos.w+1.5;E=q*r;C=col;X=ex;R=pos.z;gl_Position=vec4((pos.x+q.x*r)/960.-1.,1.-(pos.y+q.y*r)/540.,0,1);X.w=pos.w;}''',
fragment_shader='''#version 330
in vec2 E;flat in vec4 C;flat in vec4 X;flat in float R;out vec4 o;
float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
void main(){float c=X.w,d=length(E);float a=1.-smoothstep(R-c-.8,R+c+.8,d);if(a<=0.)discard;
 vec2 e=E/max(R+c*.5,1.);float r2=min(dot(e,e),.999);vec3 n=vec3(e.x,-e.y,sqrt(1.-r2));
 vec3 L=normalize(vec3(-.45,.75,.55)),L2=normalize(vec3(.7,-.25,.25));float w=max(0.,dot(n,L)*.62+.38);float f=pow(1.-n.z,2.6);
 float sp=pow(max(0.,dot(reflect(vec3(0,0,-1),n),L)),38.)*smoothstep(10.,0.,c);
 vec3 b=C.rgb;float g=X.x; // g = translucency (shell)
 float tx=1.;if(R>26.&&c<8.) tx=.82+.36*ns(n*3.2+X.z*17.);
 vec3 s=b*tx*(.10+.95*w*w)+b*.35*max(0.,dot(n,L2))+(b*.6+.4)*f*.55+vec3(1.,.97,.92)*sp*.75+b*X.y;
 float al=a*C.a*mix(1.,.30+.65*f,g);s=mix(s,b*(.12+.35*w)+(b*.65+.35)*f*1.1+vec3(1)*sp*.8,g);
 o=vec4(s*a*C.a*mix(1.,.75,g),al);}''')
_bq=ctx.buffer(CQ.astype('f4').tobytes());_bi=ctx.buffer(reserve=4<<20,dynamic=True)
_bv=ctx.vertex_array(BP,[(_bq,'2f','q'),(_bi,'4f 4f 4f/i','pos','col','ex')])
def balls(cam,P,r,col,a=1.,shell=0.,emit=0.,focus=None,ap=0.,seed=None,near=.35):
    """P (n,3) world; r world radius; col (n,3)"""
    P=np.atleast_2d(np.asarray(P,float));n=len(P)
    if n==0:return
    b=lambda v,k=None:np.broadcast_to(np.asarray(v,float),(n,) if k is None else (n,k))
    r,a,shell,emit=b(r),b(a),b(shell),b(emit);col=b(col,3);seed=np.arange(n)*.618%1 if seed is None else b(seed)
    xy,z=cam(P);zr=(P-cam.pos)@cam.R[2];R=cam.f*r/z;coc=np.zeros(n) if focus is None else np.minimum(ap*np.abs(1/z-1/focus)*cam.f,90)
    k=ss(near,near*2.2,zr)*(a>.002);ok=(k>0)&(xy[:,0]>-R-coc)&(xy[:,0]<1920+R+coc)&(xy[:,1]>-R-coc)&(xy[:,1]<1080+R+coc);i=np.where(ok)[0];i=i[np.argsort(-zr[i])]
    if len(i)==0:return
    R_=R[i];c=coc[i];dim=np.clip((R_/(R_+c*.6)),.02,1)**1.2
    d=np.concatenate([xy[i],R_[:,None],c[:,None],col[i],(a*k)[i,None]*dim[:,None],shell[i,None],emit[i,None],seed[i,None],0*c[:,None]],1).astype('f4')
    _bi.orphan(4<<20);_bi.write(d.tobytes());_bv.render(moderngl.TRIANGLES,6,instances=len(i))
def halo(cam,P,r,col,focus=None):
    P=np.atleast_2d(P);xy,z=cam(P);zr=(P-cam.pos)@cam.R[2];k=ss(.3,.8,zr);dots(xy,cam.f*np.broadcast_to(r,(len(P),))/z,np.broadcast_to(np.asarray(col,float),(len(P),3))*k[:,None])
# --------------- glowing plasma fog (background)
FOG=Pass('''uniform float t,dens,sw;uniform vec3 c0,c1;uniform vec2 off;
float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*ns(p);p=p*2.03+vec3(1.7,9.2,3.1);a*=.5;}return s;}
void main(){vec2 p=(uv-.5)*vec2(1.7778,1.)+off;vec3 q=vec3(p*2.2*sw,t*.22);float w=fb(q+3.);float f=fb(q+vec3(w*1.6,w*1.1,t*.1));f=smoothstep(.25,.85,f);
 vec3 c=mix(c0,c1,f)*dens*(.35+1.3*f*f)*(1.15-.55*dot(uv-.5,uv-.5)*2.);o=vec4(c,1);}''')
hs=tex(W//4,H//4);hsf=ctx.framebuffer([hs])
CP=Pass('uniform sampler2D s;uniform float k;void main(){o=vec4(texture(s,uv).rgb*k,0);}')
def fog(t,dens,c0,c1,sw=1.,off=(0,0)):
    if dens<=.0005:return
    ctx.disable(moderngl.BLEND);FOG(hsf,t=t,dens=dens,sw=sw,c0=c0,c1=c1,off=off);fb.use();ctx.enable(moderngl.BLEND);ctx.blend_func=(moderngl.ONE,moderngl.ONE);CP(fb,s=hs,k=1.);add()
IMG=Pass('uniform sampler2D s;uniform float k,z,ex;uniform vec2 c;void main(){vec2 u=c+(uv-.5)/z;if(u.x<0.||u.x>1.||u.y<0.||u.y>1.)discard;vec3 x=pow(texture(s,u).rgb,vec3(2.2));x=x/(1.12-x*.98)*ex;float a=k;o=vec4(x*a,a);}')
_im={}
def img(path,k,z=1.,c=(.5,.5),ex=1.):
    if k<=.002:return
    if path not in _im:
        im=Image.open(path).convert('RGB').transpose(Image.FLIP_TOP_BOTTOM);t=ctx.texture(im.size,3,im.tobytes());t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);_im[path]=t
    fb.use();add();IMG(fb,s=_im[path],k=float(k),z=float(z),c=c,ex=float(ex))
def begin(): fb.use();ctx.clear(0,0,0,0);add()
PR=np.array([1.,.40,.10]);NE=np.array([.16,.50,1.]);AP=np.array([.62,.14,1.]);LI=np.array([1.,.93,.78]);HOT=np.array([.42,.55,1.])
tP=(1.,.70,.42);tN=(.58,.80,1.);tA=(.80,.62,1.)
from eng import _tri
