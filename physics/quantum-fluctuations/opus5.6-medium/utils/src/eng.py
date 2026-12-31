import os,numpy as np, moderngl as mg
from PIL import Image, ImageDraw, ImageFont
W,H=1920,1080
c=mg.create_context(standalone=True,backend='egl')
c.enable(mg.PROGRAM_POINT_SIZE)
def fbo(w,h,depth=False):
    t=c.texture((w,h),4,dtype='f2');t.filter=(mg.LINEAR,mg.LINEAR);t.repeat_x=t.repeat_y=False
    return c.framebuffer([t],c.depth_renderbuffer((w,h)) if depth else None)
S=fbo(W,H,True);ACC=fbo(W,H);B=[fbo(W//4,H//4),fbo(W//4,H//4),fbo(W//16,H//16),fbo(W//16,H//16)]
OUT=c.framebuffer([c.texture((W,H),3)])
VS='#version 330\nin vec2 p;out vec2 uv;void main(){uv=p*.5+.5;gl_Position=vec4(p,0,1);}'
quad=c.buffer(np.array([-1,-1,3,-1,-1,3],'f4'))
class FS:
    def __init__(s,src):
        s.p=c.program(vertex_shader=VS,fragment_shader='#version 330\nin vec2 uv;out vec4 o;\n'+src);s.v=c.vertex_array(s.p,[(quad,'2f','p')])
    def __call__(s,**k):
        setu(s.p,k);s.v.render(mg.TRIANGLES,vertices=3)
def setu(p,k):
    for a,b in k.items():
        if a in p:
            if isinstance(b,np.ndarray) and b.ndim==2:p[a].write(b.T.astype('f4').tobytes())
            else:p[a].value=tuple(map(float,b)) if hasattr(b,'__len__') else b
CAMG='''uniform vec3 eye,cr,cu,cf;uniform float tf;uniform mat4 VP;
vec3 ray(){vec2 q=(uv*2-1)*vec2(16./9.,1)*tf;return normalize(cf+cr*q.x+cu*q.y);}
void dep(vec3 p){vec4 q=VP*vec4(p,1);gl_FragDepth=clamp(q.z/q.w*.5+.5,0,1);}
float h1(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
'''
class Cam:
    def __init__(s,eye,tgt,fov=35,near=.05,far=200):
        e=np.array(eye,float);f=np.array(tgt,float)-e;f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
        s.e,s.f,s.r,s.u=e,f,r,u;s.tf=np.tan(np.radians(fov)/2)
        V=np.eye(4);V[0,:3]=r;V[1,:3]=u;V[2,:3]=-f;V[:3,3]=V[:3,:3]@-e
        P=np.zeros((4,4));P[0,0]=1/s.tf/(W/H);P[1,1]=1/s.tf;P[2,2]=-(far+near)/(far-near);P[2,3]=-2*far*near/(far-near);P[3,2]=-1
        s.VP=P@V
    def u_(s):return dict(eye=s.e,cr=s.r,cu=s.u,cf=s.f,tf=s.tf,VP=s.VP)
ID=np.eye(4)
PT=c.program(vertex_shader='''#version 330
in vec3 p;in vec4 cs;uniform mat4 VP;uniform float k,mn;uniform vec3 eye,cf;out vec4 col;out vec3 wp;
void main(){gl_Position=VP*vec4(p,1);float d=max(gl_Position.w,.01);float s=cs.w*k/d;float s2=max(s,mn);gl_PointSize=min(s2,250.);col=vec4(cs.rgb*(s/s2)*(s/s2),cs.w);wp=p;}''',
 fragment_shader='''#version 330
in vec4 col;in vec3 wp;out vec4 o;uniform int mode;uniform mat4 VP;uniform vec3 cr,cu,cf;
void main(){vec2 q=gl_PointCoord*2-1;q.y=-q.y;float r=dot(q,q);if(r>1)discard;
 if(mode==0){float g=exp(-r*4.5)-.011;o=vec4(col.rgb*g,0);gl_FragDepth=gl_FragCoord.z;}
 else{float z=sqrt(1-r);vec3 n=cr*q.x+cu*q.y-cf*z;vec3 L=normalize(vec3(-.5,.9,.45));float d=max(dot(n,L),0.);
  float s=pow(max(dot(n,normalize(L-cf)),0.),60.);float f=pow(1-z,3.);
  o=vec4(col.rgb*(.05+.95*d)+vec3(1,.96,.9)*s*.8+vec3(.25,.4,.6)*f*.5+col.rgb*f*.3,1);
  vec4 c=VP*vec4(wp-cf*z*col.w*.5,1);gl_FragDepth=c.z/c.w*.5+.5;}}''')
pbuf=c.buffer(reserve=64,dynamic=True)
def points(cam,P,C,size,mode=0,depth=True,mn=1.6):
    n=len(P);a=np.empty((n,7),'f4');a[:,:3]=P;a[:,3:6]=C;a[:,6]=size
    b=c.buffer(a.tobytes());v=c.vertex_array(PT,[(b,'3f 4f','p','cs')])
    vp=cam.VP if cam else ID;setu(PT,dict(VP=vp,k=float(H/cam.tf/2) if cam else 1.,mn=mn,mode=mode,cr=cam.r if cam else (1,0,0),cu=cam.u if cam else (0,1,0),cf=cam.f if cam else (0,0,-1)))
    state(mode==0,depth);v.render(mg.POINTS);v.release();b.release()
def state(add,depth,write=None):
    (c.enable if depth else c.disable)(mg.DEPTH_TEST)
    if add:c.enable(mg.BLEND);c.blend_func=mg.ONE,mg.ONE
    else:c.disable(mg.BLEND)
    S.depth_mask=(not add) if write is None else write
LN=c.program(vertex_shader='''#version 330
in vec4 p;in vec3 co;in float e;out vec3 col;out float s;void main(){gl_Position=p;col=co*1.;s=e;}''',fragment_shader='''#version 330
in vec3 col;in float s;out vec4 o;void main(){float a=exp(-s*s*5.)-.0067;o=vec4(col*a,0);}''')
def lines(A,Bp,col,w,cam=None,depth=False):
    """segments A->B (n,3) world or (n,2) in screen units (y in[-1,1], x in [-16/9,16/9]); w px"""
    A=np.asarray(A,float);Bp=np.asarray(Bp,float);n=len(A)
    if n==0:return
    if cam is None:
        q=lambda a:np.c_[a[:,0]*9/16,a[:,1],np.zeros(n),np.ones(n)];a,b=q(A),q(Bp)
    else:
        q=lambda a:np.c_[a,np.ones(n)]@cam.VP.T;a,b=q(A),q(Bp)
        ok=(a[:,3]>.05)&(b[:,3]>.05);a,b=a[ok],b[ok]
        col=np.broadcast_to(np.asarray(col,float),(n,3))[ok];n=len(a)
        if n==0:return
    col=np.broadcast_to(np.asarray(col,float),(n,3))
    sa=a[:,:2]/a[:,3:]*[W/2,H/2];sb=b[:,:2]/b[:,3:]*[W/2,H/2];d=sb-sa;d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9
    nn=np.c_[-d[:,1],d[:,0]]*w/[W/2,H/2]
    v=np.empty((n,6,8),'f4')
    for i,(e,s) in enumerate([(a,1),(a,-1),(b,1),(b,1),(a,-1),(b,-1)]):
        z=e.copy();z[:,:2]+=nn*s*e[:,3:];v[:,i,:4]=z;v[:,i,4:7]=col;v[:,i,7]=s
    bf=c.buffer(v.tobytes());va=c.vertex_array(LN,[(bf,'4f 3f 1f','p','co','e')]);state(True,depth);va.render(mg.TRIANGLES);va.release();bf.release()
def poly(P,col,w,cam=None,depth=False):
    P=np.asarray(P,float);col=np.asarray(col,float);lines(P[:-1],P[1:],col[:-1] if col.ndim==2 else col,w,cam,depth)
# text
FN=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fonts','Jost-wght.ttf');_f={};_t={}
def font(sz,wt):
    if (sz,wt) not in _f:
        f=ImageFont.truetype(FN,sz);f.set_variation_by_axes([wt]);_f[sz,wt]=f
    return _f[sz,wt]
def ttex(s,sz,wt,tr):
    k=(s,sz,wt,tr)
    if k not in _t:
        f=font(sz,wt);w=int(sum(f.getlength(x)+tr for x in s))+20;im=Image.new('L',(w,int(sz*1.6)));d=ImageDraw.Draw(im);x=10
        for ch in s:d.text((x,sz*.2),ch,font=f,fill=255);x+=f.getlength(ch)+tr
        t=c.texture(im.size,1,im.transpose(Image.FLIP_TOP_BOTTOM).tobytes(),alignment=1);t.filter=(mg.LINEAR,mg.LINEAR);_t[k]=t
    return _t[k]
TX=c.program(vertex_shader='#version 330\nin vec2 p;uniform vec4 r;out vec2 uv;void main(){uv=p;gl_Position=vec4(mix(r.xy,r.zw,p),0,1);}',
 fragment_shader='#version 330\nin vec2 uv;uniform sampler2D t;uniform vec4 col;out vec4 o;void main(){o=vec4(col.rgb,col.a*texture(t,uv).r);}')
txv=c.vertex_array(TX,[(c.buffer(np.array([0,0,1,0,0,1,1,1],'f4')),'2f','p')])
TEXT=[]
def text(s,x,y,sz=44,a=1,col=(.93,.93,.9),wt=350,tr=1,al='c'):
    sz=int(sz*1.25) if sz<62 else sz
    if a>.003:TEXT.append((s,x,y,sz,a,col,wt,tr,al))
def drawtext(sc):
    for s,x,y,sz,a,col,wt,tr,al in TEXT:
        t=ttex(s,int(sz),wt,tr);w,h=t.width*2/W,t.height*2/H;X=x*9/16;X-=w/2 if al=='c' else (w if al=='r' else 0)
        t.use(0);TX['t'].value=0;TX['r'].value=(X,y-h/2,X+w,y+h/2);TX['col'].value=(*col,float(a))
        c.disable(mg.DEPTH_TEST);c.enable(mg.BLEND);c.blend_func=mg.SRC_ALPHA,mg.ONE_MINUS_SRC_ALPHA;txv.render(mg.TRIANGLE_STRIP)
    TEXT.clear()
COPY=FS('uniform sampler2D t;uniform float a;void main(){o=vec4(texture(t,uv).rgb*a,1);}')
BR=FS('uniform sampler2D t;uniform float th;void main(){vec2 e=1.5/vec2(1920,1080);vec3 c=vec3(0);for(int i=0;i<4;i++)c+=min(texture(t,uv+e*vec2(i%2*2-1,i/2*2-1)).rgb,vec3(12))/4;float l=max(c.r,max(c.g,c.b));o=vec4(c*max(l-th,0)/max(l,1e-4),1);}')
BL=FS('uniform sampler2D t;uniform vec2 d;void main(){vec3 c=vec3(0);float w=0;for(int i=-9;i<=9;i++){float g=exp(-i*i/28.);c+=texture(t,uv+d*i).rgb*g;w+=g;}o=vec4(c/w,1);}')
FIN=FS('''uniform sampler2D t,b1,b2;uniform float seed,ex;
float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031+seed);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){vec3 c=texture(t,uv).rgb+texture(b1,uv).rgb*.35+texture(b2,uv).rgb*.30;vec2 q=uv*2-1;c*=ex*(1-.28*dot(q,q)*.6);
c=max(c,0.);c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);c=pow(clamp(c,0,1),vec3(1/2.2));
float g=h(gl_FragCoord.xy)+h(gl_FragCoord.yx+71.)-1;c+=g*.016;o=vec4(c+vec3(.012,.014,.018)*(1-c),1);}''')
def clear():
    S.use();S.depth_mask=True;S.clear(0,0,0,0,depth=1.0)
def compose(layers,seed,ex=1.):
    """layers: [(fn,weight)]"""
    ACC.use();ACC.clear();
    for fn,w in layers:
        clear();n=len(TEXT);fn()
        for i in range(n,len(TEXT)):
            q=list(TEXT[i]);q[4]*=w;TEXT[i]=tuple(q)
        ACC.use();c.disable(mg.DEPTH_TEST);c.enable(mg.BLEND);c.blend_func=mg.ONE,mg.ONE;S.color_attachments[0].use(0);COPY(t=0,a=float(w))
    c.disable(mg.BLEND);c.disable(mg.DEPTH_TEST)
    T=lambda f,i=0:f.color_attachments[0].use(i)
    B[0].use();T(ACC);BR(t=0,th=.35);B[1].use();T(B[0]);BL(t=0,d=(4/W,0));B[0].use();T(B[1]);BL(t=0,d=(0,4/H))
    B[2].use();T(B[0]);COPY(t=0,a=1.);B[3].use();T(B[2]);BL(t=0,d=(16/W,0));B[2].use();T(B[3]);BL(t=0,d=(0,16/H))
    OUT.use();T(ACC,0);T(B[0],1);T(B[2],2);FIN(t=0,b1=1,b2=2,seed=float(seed%97)*.137,ex=float(ex));drawtext(1)
    return OUT.read(components=3,alignment=1)
def ss(a,b,t):
    x=np.clip((t-a)/(b-a),0,1);return x*x*x*(x*(6*x-15)+10)
def env(t,a,b,f=.5,g=.5):return float(np.clip((t-a)/f,0,1)*np.clip((b-t)/g,0,1))
def key(t,ks):
    ks=[(k[0],np.array(k[1],float)) for k in ks]
    if t<=ks[0][0]:return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<b:return x+(y-x)*ss(a,b,t)
    return ks[-1][1]
