from eng import *
import chip as C
RP=ctx.program(vertex_shader='''#version 330
in vec3 p;in vec3 n;in vec2 u;out vec3 P,N;out vec2 U;uniform vec3 cp;uniform mat3 R;uniform float foc,sh;
void main(){P=p;if(sh>.5){vec3 l=normalize(vec3(-.35,1.,.25));P=p-l*(p.y-FY)/l.y;}N=n;U=u;vec3 q=R*(P-cp);float zn=.05,zf=40.;gl_Position=vec4(q.x*foc/960.,q.y*foc/540.,(zf+zn)/(zf-zn)*q.z-2.*zf*zn/(zf-zn),q.z);}'''.replace('FY','(-1.05)'),
fragment_shader='#version 330\n'+C.LIT.replace('in vec4 C;','in vec2 U;')+'''uniform float sh,rim;void main(){if(sh>.5){o=vec4(1);return;}vec3 v=normalize(cp-P),n=normalize(N);bool g=dot(n,v)>0.;if(!g)n=-n;
 float w=sin(U.x*900.)*.5+.5;vec3 c=g?lit(n,v,vec3(.42,.25,.06),vec3(.95,.66,.26)*.8,.33+.04*w):lit(n,v,vec3(.012,.10,.42),vec3(.10,.20,.45),.36+.04*w);c*=1.15;
 float e=smoothstep(.90,.97,abs(U.y));c=mix(c,c*1.5+(g?vec3(.10,.07,.02):vec3(.01,.04,.12)),e*.6);
 float d=min(U.x,1.-U.x);c+=rim*vec3(1.,.85,.6)*exp(-d*d/(.0035*.0035))*1.2;o=vec4(c,1);}''')
FL2=Pass('''uniform vec3 cp;uniform mat3 R;uniform float foc,wt;uniform sampler2D s;
void main(){vec3 rd=normalize(vec3((gl_FragCoord.xy-vec2(1920.,1080.))/foc,1.)*R);vec3 c=vec3(.007,.009,.016)*(1.+rd.y);float th=(-1.05-cp.y)/rd.y;if(th>0.&&th<40.){vec3 p=cp+rd*th;float r=length(p.xz);c+=vec3(.060,.066,.092)*exp(-r*r*.05)*(1.-.75*texture(s,uv).r);}o=vec4(c*wt,1.);}''')
shT=[ctx.texture((480,270),4,dtype='f2') for _ in range(2)];[setattr(t_,'filter',(moderngl.LINEAR,)*2) for t_ in shT];shF=[ctx.framebuffer([t_]) for t_ in shT]
g1=Pass('uniform sampler2D s;uniform vec2 d;void main(){vec4 c=vec4(0);float W_=0.;for(int i=-8;i<=8;i++){float w=exp(-float(i*i)/28.);c+=w*texture(s,uv+d*float(i));W_+=w;}o=c/W_;}')
rb=ctx.buffer(reserve=16<<20,dynamic=True);rva=ctx.vertex_array(RP,[(rb,'3f 3f 2f','p','n','u')])
N=420;WD=.36;R0=1.55
_r=np.random.default_rng(4);_h=np.arange(2,6);_am=_r.normal(size=(3,4))/_h**.8;_ph=_r.uniform(0,6.28,(3,4))
def curve(bend=1.,gap=0.,cr=0.,t=0.):
    """bend 1 = full circle (gap toward the viewer); cr = crumple"""
    u=np.linspace(0,1,N);L=2*np.pi*R0-gap;K=max(bend,1e-3)*2*np.pi/L*(1-gap/(2*np.pi*R0));s=(u-.5)*L
    P=np.stack([np.sin(K*s)/K,0*s,-(np.cos(K*s))/K],1);P[:,2]+=1/K-R0
    if cr:
        th=2*np.pi*u[:,None];D=np.stack([(_am[i]*(np.sin(_h*th+_ph[i]+t*.5*(i+1)*.35))).sum(1) for i in range(3)],1);rad=np.stack([np.sin(K*s),0*s,-np.cos(K*s)],1);tan=np.stack([np.cos(K*s),0*s,np.sin(K*s)],1)
        P=P+cr*(rad*D[:,:1]*.62+np.array([0,1.,0])*D[:,1:2]*.55+tan*D[:,2:]*.45)
    return P
def frame(P,tw,closed,m=1,roll=0.):
    """width direction: carried along without turning, plus an even twist; closed loops end exactly where they began"""
    T=np.gradient(P,axis=0)
    if closed: T[0]=T[-1]=P[1]-P[-2]
    T/=np.linalg.norm(T,axis=1)[:,None];w=np.array([0,1.,0]);w-=T[0]*(w@T[0]);w/=np.linalg.norm(w);W=[w]
    for i in range(1,len(P)):
        a=np.cross(T[i-1],T[i]);c=T[i-1]@T[i];w=w*c+np.cross(a,w)+a*(a@w)/(1+c);w-=T[i]*(w@T[i]);w/=np.linalg.norm(w);W.append(w)
    W=np.array(W);B=np.cross(T,W);ds=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=ds/ds[-1]
    if closed: d=np.arctan2(W[-1]@B[0],W[-1]@W[0]);tw=2*np.pi*m-d
    a=(roll+tw*u)[:,None];return W*np.cos(a)+B*np.sin(a),T
def link(P,W,e=.06):
    """Gauss linking number of the centre line with one edge"""
    A,B=P[:-1],(P+W*e)[:-1];dA=np.roll(A,-1,0)-A;dB=np.roll(B,-1,0)-B;a=A+dA/2;b=B+dB/2;r=a[:,None]-b[None];return float((np.einsum('ijk,ijk->ij',np.cross(dA[:,None],dB[None]),r)/np.linalg.norm(r,axis=2)**3).sum()/4/np.pi)
def draw(cam,P,W,w=1.,rim=0.):
    if w<.003: return
    v=np.linspace(-1,1,7);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];n=-np.cross(T,W);G=np.zeros((len(P),7,8));G[...,:3]=P[:,None]+W[:,None]*(v*WD)[None,:,None];G[...,3:6]=n[:,None]+W[:,None]*(v*.22)[None,:,None];G[...,6]=np.linspace(0,1,len(P))[:,None];G[...,7]=v
    q=np.stack([G[:-1,:-1],G[1:,:-1],G[:-1,1:],G[:-1,1:],G[1:,:-1],G[1:,1:]],2).reshape(-1,8).astype('f4');rb.write(q.tobytes())
    RP['cp']=tuple(cam.pos);RP['R']=tuple(cam.R.astype('f4').T.ravel());RP['foc']=float(cam.f);RP['rim']=float(rim)
    ctx.disable(moderngl.BLEND|moderngl.DEPTH_TEST);shF[0].use();ctx.clear(0,0,0,0);RP['sh']=1.;rva.render(moderngl.TRIANGLES,len(q));g1(shF[1],s=shT[0],d=(1.5/480,0));g1(shF[0],s=shT[1],d=(0,1.5/270))
    C.ssF.use();ctx.clear(0,0,0,0,depth=1.);FL2(C.ssF,cp=cam.pos,R=cam.R,foc=cam.f*2,wt=1.,s=shT[0]);C.ssF.use();ctx.enable(moderngl.DEPTH_TEST);RP['sh']=0.;rva.render(moderngl.TRIANGLES,len(q));ctx.disable(moderngl.DEPTH_TEST);fb.use();add();C.blit(fb,s=C.ssT,w=float(w))
