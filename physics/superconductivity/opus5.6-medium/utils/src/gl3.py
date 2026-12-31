from eng import *
dep=ctx.depth_renderbuffer((W,H));fb3=ctx.framebuffer([hdr],dep)
def mvp(c,near=.05,far=400.):
    R=c.R;V=np.eye(4);V[0,:3],V[1,:3],V[2,:3]=R[0],R[1],-R[2];V[:3,3]=-V[:3,:3]@c.pos;f=c.f/540;P=np.array([[f*9/16,0,0,0],[0,f,0,0],[0,0,-(far+near)/(far-near),-2*far*near/(far-near)],[0,0,-1,0]]);return P@V
_g={}
def grid(n):
    if n not in _g:
        i=np.arange(n*n).reshape(n,n);q=np.stack([i[:-1,:-1],i[1:,:-1],i[:-1,1:],i[:-1,1:],i[1:,:-1],i[1:,1:]],-1).astype('i4');_g[n]=ctx.buffer(q.tobytes())
    return _g[n]
SV='''#version 330
uniform sampler2D ht;uniform mat4 M;uniform int n;uniform vec2 hf;uniform float hs;out vec3 P;out vec2 U;
void main(){int i=gl_VertexID%n,j=gl_VertexID/n;U=vec2(i,j)/float(n-1);vec4 q=texelFetch(ht,ivec2(i,j),0);P=vec3((U.x*2.-1.)*hf.x,q.r*hs,(U.y*2.-1.)*hf.y);gl_Position=M*vec4(P,1);}'''
SF='''#version 330
in vec3 P;in vec2 U;out vec4 o;uniform sampler2D ht;uniform vec2 hf;uniform float hs,mode,fadeR,gain;uniform int n;uniform vec3 eye;
vec3 env(vec3 d){float u=d.y*.5+.5;vec3 c=mix(vec3(.004,.007,.014),vec3(.02,.04,.075),u);c+=vec3(.9,1.05,1.25)*pow(max(dot(d,normalize(vec3(-.55,.5,-.67))),0.),26.)*1.3;c+=vec3(1.1,.72,.42)*pow(max(dot(d,normalize(vec3(.8,.33,-.45))),0.),18.)*.55;return c;}
vec3 ramp(float x){vec3 a=vec3(.0025,.008,.028),b=vec3(.01,.16,.42),c=vec3(.10,.62,.85),d=vec3(1.,.62,.20),e=vec3(1.3,1.05,.72);return x<.25?mix(a,b,x/.25):x<.5?mix(b,c,(x-.25)/.25):x<.78?mix(c,d,(x-.5)/.28):mix(d,e,min((x-.78)/.22,1.));}
void main(){float d=1./float(n-1);float hx=(texture(ht,U+vec2(d,0)).r-texture(ht,U-vec2(d,0)).r)*hs/(4.*hf.x*d),hz=(texture(ht,U+vec2(0,d)).r-texture(ht,U-vec2(0,d)).r)*hs/(4.*hf.y*d);
vec3 N=normalize(vec3(-hx,1,-hz)),V=normalize(eye-P);vec4 q=texture(ht,U);float v=q.r,k=q.g;vec3 c;float cv=max(dot(N,V),0.),F=.03+.97*pow(1.-cv,5.);vec3 R=reflect(-V,N);R.y=abs(R.y);
float dif=max(dot(N,normalize(vec3(-.5,.75,-.35))),0.);
if(mode<.5){ // sea: blue = scattered atoms, gold = shared state
 vec3 deep=mix(vec3(.004,.022,.055),vec3(.16,.062,.012),k),cr=mix(vec3(.03,.30,.52),vec3(1.25,.60,.17),k);float up=smoothstep(-.6,1.,v);c=deep*(.5+.8*dif)+cr*(pow(up,2.2)*(.30+.45*dif));c+=env(R)*(F*.8+.05);}
else{ float x=clamp(q.b,0.,1.);c=ramp(x)*(.35+.75*dif)+env(R)*(F*.7+.035);float gx=0.;}
vec2 pq=abs(P.xz/hf);float r=max(pq.x,pq.y);c*=1.-smoothstep(fadeR,1.,r);o=vec4(c*gain,1);}'''
SP3=ctx.program(vertex_shader=SV,fragment_shader=SF)
_ht={}
def surf(h,k,c,hf,hs,mode=0,fadeR=.7,gain=1.,b=None,clear=True):
    n=h.shape[0]
    if n not in _ht: t=ctx.texture((n,n),4,dtype='f4');t.filter=(moderngl.LINEAR,)*2;t.repeat_x=t.repeat_y=False;_ht[n]=(t,ctx.vertex_array(SP3,[],grid(n)))
    t,v=_ht[n];t.write(np.stack([h,k,h if b is None else b,h*0],-1).astype('f4').tobytes());fb3.use()
    if clear: fb3.clear(0,0,0,1,depth=1.)
    ctx.disable(moderngl.BLEND);ctx.enable(moderngl.DEPTH_TEST);t.use(0)
    for a,b_ in dict(ht=0,M=tuple(mvp(c).T.ravel()),n=n,hf=hf,hs=hs,mode=float(mode),fadeR=fadeR,gain=float(gain),eye=tuple(c.pos)).items():
        if a in SP3: SP3[a]=b_
    v.render(moderngl.TRIANGLES);ctx.disable(moderngl.DEPTH_TEST);fb.use();add()
# wave packets: a gaussian patch of waves, seen side on
WP_=ctx.program(vertex_shader='''#version 330
in vec2 p;in float s;in vec3 kp;in vec3 col;in float coh;uniform float smx;out vec2 E;flat out vec3 K;flat out vec3 C;flat out float Q;void main(){vec2 q=vec2(gl_VertexID%2,gl_VertexID/2)*2.-1.;E=q*3.6;K=vec3(kp.xy*s,kp.z);C=col;Q=coh;vec2 u=p+q*3.6*s;gl_Position=vec4(u.x/960.-1.,1.-u.y/540.,0,1);}''',fragment_shader='''#version 330
in vec2 E;flat in vec3 K;flat in vec3 C;flat in float Q;out vec4 o;void main(){float g=exp(-.5*dot(E,E));if(g<.0016)discard;float w=.5+.5*cos(dot(K.xy,E)-K.z)*Q;w=mix(w,w*w*1.35,Q);o=vec4(C*(g-.0016)*w,0);}''')
wb=ctx.buffer(reserve=4<<20,dynamic=True);wv=ctx.vertex_array(WP_,[(wb,'2f 1f 3f 3f 1f /i','p','s','kp','col','coh')])
def packets(p,s,k,ph,col,coh=1.):
    p=np.atleast_2d(p).astype(float);n=len(p);f=lambda v,d:np.broadcast_to(np.asarray(v,float),(n,d) if d>1 else (n,)).reshape(n,d)
    a=np.concatenate([p,f(s,1),f(k,2),f(ph,1),f(col,3),f(coh,1)],1).astype('f4');wb.orphan();wb.write(a.tobytes());wv.render(moderngl.TRIANGLE_STRIP,4,instances=n)
def ball(x,y,r,col=(.35,.55,.85),a=1.):
    """soft lit atom"""
    q=np.array([[-1,-1],[1,-1],[-1,1],[-1,1],[1,-1],[1,1]],float);BP['c']=tuple(np.asarray(col,float));BP['a']=float(a);BP['p']=(float(x),float(y),float(r));bv.render(moderngl.TRIANGLE_STRIP,4)
BP=ctx.program(vertex_shader='#version 330\nuniform vec3 p;out vec2 E;void main(){E=vec2(gl_VertexID%2,gl_VertexID/2)*2.-1.;vec2 u=p.xy+E*p.z;gl_Position=vec4(u.x/960.-1.,1.-u.y/540.,0,1);}',fragment_shader='''#version 330
in vec2 E;out vec4 o;uniform vec3 c;uniform float a;void main(){float r=length(E);if(r>1.)discard;float z=sqrt(1.-r*r);vec3 N=vec3(E.x,-E.y,z);float d=max(dot(N,normalize(vec3(-.5,.65,.6))),0.);float rim=pow(1.-z,2.5);float A=smoothstep(1.,.93,r);vec3 k=c*(.05+.22*d)+c*rim*.55+vec3(1)*pow(max(dot(reflect(vec3(0,0,-1),N),normalize(vec3(-.5,.65,.6))),0.),40.)*.35;o=vec4(k*a*A,A*a*.75);}''')
bv=ctx.vertex_array(BP,[])
def put(a,z=1.):
    if 1:
        t=ctx.texture((a.shape[1],a.shape[0]),3,a[::-1].astype('f4').tobytes(),dtype='f4');t.filter=(moderngl.LINEAR,)*2;ctx.disable(moderngl.BLEND);up(fb,s=t,z0=float(z));t.release()
    else: hdr.write(np.concatenate([a,np.ones(a.shape[:2]+(1,),'f4')],-1)[::-1].astype('f2').tobytes())
up=Pass('uniform sampler2D s;uniform float z0;void main(){vec2 uv0=uv;vec2 uv=(uv0-.5)/z0+.5;vec2 z=vec2(textureSize(s,0));vec4 c=texture(s,uv);vec4 b=(texture(s,uv+vec2(1,0)/z)+texture(s,uv-vec2(1,0)/z)+texture(s,uv+vec2(0,1)/z)+texture(s,uv-vec2(0,1)/z))*.25;o=vec4(max(c+(c-b)*.35,0.).rgb,1);}')
def clear(c=(0,0,0)): fb.clear(*c,1.);fb.use();add()
