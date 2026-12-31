import moderngl,numpy as np,math,cairo
W,H=1920,1080
ctx=moderngl.create_context(standalone=True,backend='egl',require=410)
GOLD=np.array((1.0,.50,.07));BLUE=np.array((.03,.17,.95))
def norm(v):v=np.asarray(v,float);return v/np.linalg.norm(v)
def look(e,c,up=(0,0,1)):
    f=norm(np.subtract(c,e));s=norm(np.cross(f,up));u=np.cross(s,f)
    m=np.eye(4);m[0,:3]=s;m[1,:3]=u;m[2,:3]=-f;m[:3,3]=-m[:3,:3]@np.asarray(e,float);return m
def persp(fov,n=.3,f=200.,asp=W/H):
    t=1/math.tan(math.radians(fov)/2);m=np.zeros((4,4));m[0,0]=t/asp;m[1,1]=t;m[2,2]=(f+n)/(n-f);m[2,3]=2*f*n/(n-f);m[3,2]=-1;return m
def smooth(x):x=min(1.,max(0.,x));return x*x*(3-2*x)
def b(m):return np.asarray(m,'f4').T.tobytes()
VS='''#version 410
in vec3 p;in vec3 n;in vec4 q;in vec3 o;in vec4 col;in vec4 ex;
uniform mat4 VP;uniform mat4 LP;out vec3 wp;out vec3 wn;out vec3 lp;out vec3 ln;out vec4 c;out vec4 e;out vec4 sp;
vec3 rot(vec4 q,vec3 v){return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v);}
void main(){lp=p;ln=n;wp=rot(q,p*ex.w)+o;wn=rot(q,n);c=col;e=ex;gl_Position=VP*vec4(wp,1);sp=LP*vec4(wp,1);}'''
VSS=VS.replace('gl_Position=VP','gl_Position=LP')
LIB='''#version 410
in vec3 wp;in vec3 wn;in vec3 lp;in vec3 ln;in vec4 c;in vec4 e;in vec4 sp;out vec4 F;
uniform vec3 eye;uniform vec3 fogc;uniform float fogd;uniform float fog0;uniform float t;uniform float warm;uniform sampler2DShadow sh;uniform float shon;uniform vec3 L;
uniform sampler2D tex;
float box(vec3 d,vec3 c,vec3 u,vec2 s,float r){float k=dot(d,c);if(k<=0.)return 0.;vec3 v=cross(c,u);vec2 q=vec2(dot(d,u),dot(d,v))/k;
 vec2 a=smoothstep(s+r,s-r,abs(q));return a.x*a.y;}
vec3 env(vec3 d,float r){
 vec3 g=mix(vec3(.010,.013,.022),vec3(.05,.065,.10),smoothstep(-.4,1.,d.z));
 g+=vec3(1.,.83,.62)*3.2*box(d,normalize(vec3(-.75,-.45,.6)),normalize(vec3(.5,-.8,0.02)),vec2(.42,.55),.05+r*.9)/(1.+3.*r);
 g+=vec3(.35,.58,1.)*3.0*box(d,normalize(vec3(.85,.25,.35)),normalize(vec3(-.2,.95,.0)),vec2(.7,.22),.05+r*.9)/(1.+3.*r);
 g+=vec3(.9,.95,1.)*1.1*box(d,vec3(0,0,1),vec3(1,0,0),vec2(.5,.5),.1+r*.9)/(1.+3.*r);
 g+=vec3(1.,.22,.04)*warm*2.*smoothstep(.2,-.9,d.z);
 return g;}
float shadow(){if(shon<.5)return 1.;vec3 q=sp.xyz/sp.w*.5+.5;float s=0.;for(int i=0;i<4;i++)s+=texture(sh,vec3(q.xy+vec2(i&1,i>>1)*.0011-.0005,q.z-.0022));return s*.25;}
vec3 pbr(vec3 N,vec3 V,vec3 base,float metal,float rough,float ao){
 vec3 R=reflect(-V,N);float nv=max(dot(N,V),0.);vec3 f0=mix(vec3(.04),base,metal);vec3 fr=f0+(max(vec3(1.-rough),f0)-f0)*pow(1.-nv,5.);
 float s=shadow();vec3 h=normalize(L+V);float a=rough*rough;float nh=max(dot(N,h),0.);float D=a*a/(3.14*pow(nh*nh*(a*a-1.)+1.,2.));
 float nl=max(dot(N,L),0.)*s;
 vec3 col=env(R,rough)*fr*ao*(.45+.55*s);
 col+=(1.-metal)*base*(nl*vec3(1.7,1.45,1.15)+env(N,1.)*1.2*ao)+fr*min(D,12.)*.22*nl*vec3(1.3,1.1,.9);
 return col;}
vec4 fin(vec3 col){float d=length(eye-wp);float f=exp(-max(d-fog0,0.)*fogd);return vec4(mix(fogc,col,f),d);}
'''
class Prog:
    def __init__(s,fs):
        s.p=ctx.program(vertex_shader=VS,fragment_shader=LIB+fs)
        s.s=ctx.program(vertex_shader=VSS,fragment_shader='#version 410\nvoid main(){}')
class Inst:
    def __init__(s,prog,v,n,f,maxn):
        s.prog=prog;s.vb=ctx.buffer(np.hstack([v,n]).astype('f4').tobytes());s.ib=ctx.buffer(np.asarray(f,'i4').tobytes());s.in_=ctx.buffer(reserve=maxn*60)
        a=lambda p:ctx.vertex_array(p,[(s.vb,'3f 3f' if 'n' in p else '3f 12x','p',*(['n'] if 'n' in p else [])),(s.in_,'4f 3f 4f 4f/i' ,'q','o','col','ex')] if 'col' in p else
          [(s.vb,'3f 12x','p'),(s.in_,'4f 3f 16x 4f/i','q','o','ex')],s.ib)
        s.v=a(prog.p);s.vs=a(prog.s);s.n=0
    def set(s,q,o,col,ex):
        k=len(o);A=np.zeros((k,15),'f4');A[:,:4]=q;A[:,4:7]=o;A[:,7:11]=col;A[:,11:15]=ex;s.A=A;s.in_.write(A.tobytes());s.n=k
    def cull(s,VP):
        A=s.A;o=np.hstack([A[:,4:7],np.ones((len(A),1),'f4')])@VP.T;w=o[:,3];m=1.6*np.maximum(A[:,14],.01)
        k=(w>.2)&(np.abs(o[:,0])<w+m*3.2)&(np.abs(o[:,1])<w+m*4.5)&(A[:,14]>.01);B=A[k][np.argsort(w[k])];s.n=len(B)
        if s.n:s.in_.write(B.tobytes())
def setu(p,**k):
    for a,v in k.items():
        if a in p:
            if isinstance(v,(bytes,)):p[a].write(v)
            else:p[a].value=tuple(map(float,v)) if hasattr(v,'__len__') else v
_ms=ctx.framebuffer([ctx.renderbuffer((W,H),4,samples=4,dtype='f2')],ctx.depth_renderbuffer((W,H),samples=4))
_hdr=ctx.texture((W,H),4,dtype='f2');_hf=ctx.framebuffer([_hdr])
_sd=ctx.depth_texture((2048,2048));_sd.compare_func='<=';_sd.filter=(moderngl.LINEAR,moderngl.LINEAR);_sf=ctx.framebuffer(depth_attachment=_sd)
def scene(objs,eye,tgt,fov,light=(-.5,-.45,.75),fogc=(.004,.006,.014),fogd=.05,fog0=8,warm=0.,shc=None,shr=10,t=0,up=(0,0,1),**u):
    L=norm(light);VP=persp(fov)@look(eye,tgt,up);LP=np.eye(4)
    for i in objs:
        if len(i.A)>50:i.cull(VP)
    ctx.enable(moderngl.DEPTH_TEST);ctx.disable(moderngl.BLEND|moderngl.CULL_FACE)
    if shc is not None:
        o=np.diag([1/shr,1/shr,-1/60.,1.]);LP=o@look(np.add(shc,L*30),shc);LP=np.diag([1,1,1,1.])@LP;LP[2,3]+=-1.*0
        o=np.eye(4);o[0,0]=o[1,1]=1/shr;o[2,2]=-2/60;o[2,3]=-1;LP=o@look(np.add(shc,L*30),shc)
        _sf.use();_sf.clear(depth=1.)
        for i in objs:
            if i.n and getattr(i,'cast',True):setu(i.prog.s,LP=b(LP));i.vs.render(instances=i.n)
    _ms.use();_ms.clear(*fogc,60.)
    _sd.use(3)
    for i in objs:
        if not i.n:continue
        setu(i.prog.p,VP=b(VP),LP=b(LP),eye=eye,fogc=fogc,fogd=fogd,fog0=fog0,warm=warm,L=L,shon=1. if shc is not None else 0.,sh=3,tex=1,t=t,**u)
        if getattr(i,'tex',None):i.tex.use(1)
        i.v.render(instances=i.n)
    ctx.copy_framebuffer(_hf,_ms)
    return VP
def project(VP,p):
    q=VP@np.append(p,1.);return ((q[0]/q[3]*.5+.5)*W,(.5-.5*q[1]/q[3])*H)
QV='#version 410\nin vec2 p;out vec2 uv;void main(){uv=p*.5+.5;gl_Position=vec4(p,0,1);}'
_q=ctx.buffer(np.array([-1,-1,3,-1,-1,3],'f4').tobytes())
def quad(fs):p=ctx.program(vertex_shader=QV,fragment_shader='#version 410\nin vec2 uv;out vec4 F;uniform sampler2D a;uniform sampler2D b;uniform sampler2D ov;uniform vec4 k;uniform vec4 k2;\n'+fs);return p,ctx.vertex_array(p,[(_q,'2f','p')])
_dof=quad('''void main(){vec4 c=texture(a,uv);float cc=clamp(abs(c.a-k.x)/c.a*k.y,0.,k.z);vec3 s=c.rgb;float w=1.;vec2 px=1./vec2(textureSize(a,0));
 if(k.y>0.){for(int i=1;i<28;i++){float r=sqrt(float(i)/28.)*k.z;float th=float(i)*2.39996;vec2 o=vec2(cos(th),sin(th))*r;vec4 q=textureLod(a,uv+o*px,0.);
 float qc=clamp(abs(q.a-k.x)/q.a*k.y,0.,k.z);if(q.a>c.a)qc=min(qc,cc*1.5);float g=smoothstep(r-1.,r+1.,qc);s+=min(q.rgb,vec3(6.))*g;w+=g;}}F=vec4(s/w,1);}''')
_down=quad('''void main(){vec2 p=k.xy;vec3 s=vec3(0);for(int i=0;i<4;i++)s+=min(texture(a,uv+(vec2(i&1,i>>1)*2.-1.)*p).rgb,vec3(20.));s*=.25;if(k.z>0.)s=s*smoothstep(k.z,k.z*3.,max(s.r,max(s.g,s.b)));F=vec4(s,1);}''')
_up=quad('''void main(){vec2 p=k.xy;vec3 s=vec3(0);for(int x=-1;x<2;x++)for(int y=-1;y<2;y++)s+=texture(a,uv+vec2(x,y)*p).rgb*float((2-abs(x))*(2-abs(y)));F=vec4(s/16.+texture(b,uv).rgb,1);}''')
_fin=quad('''float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec3 c=texture(a,uv).rgb+texture(b,uv).rgb*k.x;vec2 q=uv-.5;c*=k.y*(1.-k.z*dot(q,q)*1.7);c=aces(c);c=pow(c,vec3(1./2.2));
 vec4 o=texture(ov,vec2(uv.x,1.-uv.y));c=c*(1.-o.a)+o.bgr*1.;c*=k2.y;c+=(h(uv*vec2(1920,1080)+k.w)-.5)*k2.x;F=vec4(c,1);}''')
_t1=ctx.texture((W,H),4,dtype='f2');_f1=ctx.framebuffer([_t1])
mips=[];w_,h_=W,H
for i in range(6):
    w_//=2;h_//=2;a=ctx.texture((w_,h_),3+1,dtype='f2');c=ctx.texture((w_,h_),4,dtype='f2')
    for x in(a,c):x.repeat_x=x.repeat_y=False
    mips.append((a,ctx.framebuffer([a]),c,ctx.framebuffer([c]),w_,h_))
for x in(_hdr,_t1):x.repeat_x=x.repeat_y=False
_out=ctx.framebuffer([ctx.texture((W,H),3)]);_ovt=ctx.texture((W,H),4)
def _run(q,fb,a,b_=None,**u):
    fb.use();a.use(0)
    if b_ is not None:b_.use(1)
    setu(q[0],a=0,b=1,ov=2,**u);q[1].render()
def post(focus=0,dof=0.,maxr=14,bloom=.06,thr=0.,expo=1.,vig=.6,grain=.022,ov=None,fade=1.,seed=0,src=None):
    """dof: blur strength in px; returns uint8 HxWx3"""
    ctx.disable(moderngl.DEPTH_TEST|moderngl.BLEND)
    s=src or _hdr
    if dof>0:_run(_dof,_f1,_hdr,k=(focus,dof,maxr,0));s=_t1
    p=s;px=(.5/W,.5/H)
    for i,(a,fa,c,fc,w,h) in enumerate(mips):
        _run(_down,fa,p,k=(.5/w,.5/h,thr if i==0 else 0,0));p=a
    prev=mips[-1][0]
    for i in range(len(mips)-2,-1,-1):
        a,fa,c,fc,w,h=mips[i];_run(_up,fc,prev,a,k=(1./w,1./h,0,0));prev=c
    _ovt.write(ov.tobytes() if ov is not None else bytes(W*H*4));_ovt.use(2)
    _run(_fin,_out,s,mips[0][2],k=(bloom,expo,vig,(seed%97)*.37),k2=(grain,fade,0,0))
    return np.frombuffer(_out.read(components=3,alignment=1),np.uint8).reshape(H,W,3)[::-1]
def post_np(img,**k):
    """img HxWx3 linear float, top row first"""
    a=np.ones((H,W,4),'f2');a[...,:3]=img[::-1];_hdr.write(a.tobytes());return post(**k)
# ---------- geometry
def lathe(prof,n=32,sharp=35):
    v=[];N=[];f=[];pr=np.array(prof,float)
    for j in range(len(pr)-1):
        d=pr[j+1]-pr[j]
        if np.hypot(*d)<1e-9:continue
        nn=np.array([d[1],-d[0]])/np.hypot(*d);k=len(v)
        for e in(j,j+1):
            o=nn
            m=j-1 if e==j else j+1
            if 0<=m<len(pr)-1:
                d2=pr[m+1]-pr[m];n2=np.array([d2[1],-d2[0]])/max(1e-9,np.hypot(*d2))
                if n2@nn>math.cos(math.radians(sharp)):o=nn+n2;o=o/np.hypot(*o)
            for i in range(n+1):
                a=2*math.pi*i/n;v.append((pr[e,0]*math.cos(a),pr[e,0]*math.sin(a),pr[e,1]));N.append((o[0]*math.cos(a),o[0]*math.sin(a),o[1]))
        for i in range(n):f+=[(k+i,k+i+1,k+n+2+i),(k+i,k+n+2+i,k+n+1+i)]
    return np.array(v),np.array(N),np.array(f)
def ball(r,n=24):return lathe([(r*math.sin(a),-r*math.cos(a)) for a in np.linspace(0,math.pi,n)],n*2)
def plane(s,z=0):return np.array([(-s,-s,z),(s,-s,z),(s,s,z),(-s,s,z)],float),np.array([(0,0,1.)]*4),np.array([(0,1,2),(0,2,3)])
def zto(d):
    """quaternions rotating +z to unit vectors d (N,3)"""
    q=np.stack([-d[:,1],d[:,0],0*d[:,0],1+d[:,2]],1);bad=q[:,3]<1e-5;q[bad]=(1,0,0,0);return q/np.linalg.norm(q,axis=1,keepdims=True)
# ---------- overlay
class Ov:
    def __init__(s):s.a=np.zeros((H,W,4),np.uint8);s.sf=cairo.ImageSurface.create_for_data(s.a,cairo.FORMAT_ARGB32,W,H);s.c=cairo.Context(s.sf)
    def clear(s):s.c.set_operator(cairo.OPERATOR_CLEAR);s.c.paint();s.c.set_operator(cairo.OPERATOR_OVER)
    def text(s,x,y,t,size=40,col=(1,1,1),al=1.,anchor=.5,face='Inter Display',bold=False,track=0):
        if al<=0:return 0
        c=s.c;c.select_font_face(face,0,1 if bold else 0);c.set_font_size(size)
        w=sum(c.text_extents(ch).x_advance+track for ch in t)-track if track else c.text_extents(t).x_advance
        x-=w*anchor;c.set_source_rgba(*col,al)
        if track:
            for ch in t:c.move_to(x,y);c.show_text(ch);x+=c.text_extents(ch).x_advance+track
        else:c.move_to(x,y);c.show_text(t)
        return w
    def line(s,pts,w,col,al=1.,dash=None):
        c=s.c;c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);c.set_dash(dash or []);c.set_source_rgba(*col,al)
        c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.stroke();c.set_dash([])
    def dot(s,x,y,r,col,al=1.):s.c.new_path();s.c.set_source_rgba(*col,al);s.c.arc(x,y,r,0,7);s.c.fill()
    def rrect(s,x,y,w,h,r,col,al=1.,lw=None):
        c=s.c;c.new_sub_path();c.arc(x+w-r,y+r,r,-1.5708,0);c.arc(x+w-r,y+h-r,r,0,1.5708);c.arc(x+r,y+h-r,r,1.5708,3.1416);c.arc(x+r,y+r,r,3.1416,4.7124);c.close_path();c.set_source_rgba(*col,al)
        if lw:c.set_line_width(lw);c.stroke()
        else:c.fill()
    def done(s):s.sf.flush();return s.a
def win(t,a,b,f=.5):return smooth((t-a)/f)*smooth((b-t)/f)
UIG=(1,.74,.30);UIB=(.42,.62,1.);UIW=(.93,.95,1.);UID=(.60,.66,.78)
