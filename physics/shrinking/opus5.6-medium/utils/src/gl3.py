from eng import *
import numpy as np,moderngl
CD=1.6   # camera distance in field widths: everything on screen is true to scale at the target plane
MRT='layout(location=0) out vec4 g0;layout(location=1) out vec4 g1;\n'
DITH='float ign(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}\n'
g0=ctx.texture((W,H),4,dtype='f2');g1=ctx.texture((W,H),4,dtype='f4');gd=ctx.depth_renderbuffer((W,H));gb=ctx.framebuffer([g0,g1],gd);g1.filter=g0.filter=(moderngl.LINEAR,)*2
PJ='''uniform mat3 R;uniform vec3 C;uniform float s;
vec3 view(vec3 p){vec3 q=R*((p-C)*s);q.z-=1.6;return q;}
vec4 proj(vec3 v){float n=.012,f=60.;return vec4(v.x*3.2,v.y*3.2*16./9.,(-v.z*(f+n)-2.*f*n)/(f-n),-v.z);}\n'''
# spheres: p,r,col,mode(alpha)
SPH=ctx.program(vertex_shader='#version 330\n'+PJ+'''in vec2 k;in vec4 pr;in vec4 col;uniform float rs;out vec2 e;flat out vec3 c;flat out float r;flat out vec4 cl;flat out float nf;
void main(){c=view(pr.xyz);r=pr.w*s*rs;cl=col;e=k;float d=-c.z;nf=smoothstep(.10,.42,d-r);if(d<.02||nf<=0.||r*3.2/max(d,.01)<.0004){gl_Position=vec4(9);return;}
vec3 v=c;float g=r*d/sqrt(max(d*d-r*r,1e-6))*1.02;v.xy+=k*g*(1.+.35*length(c.xy)/d);gl_Position=proj(v);e=v.xy;}''',
fragment_shader='#version 330\n'+MRT+DITH+'''in vec2 e;flat in vec3 c;flat in float r;flat in vec4 cl;flat in float nf;uniform float seed,soft;
void main(){float D=-c.z;vec3 d=normalize(vec3(e,c.z));float b=dot(d,c);float h=b*b-dot(c,c)+r*r;if(h<0.)discard;float t=b-sqrt(h);vec3 p=d*t;vec3 n=(p-c)/r;if(ign(gl_FragCoord.xy+seed*5.588)>nf*(soft>.5?1.:cl.a))discard;
g0=vec4(cl.rgb,cl.a);g1=vec4(n,-p.z);float N=.012,F=60.;gl_FragDepth=clamp(.5*((-p.z*0.+(F+N)/(F-N))-2.*F*N/((F-N)*-p.z))+.5,0.,1.);}''')
qk=ctx.buffer(np.array([-1,-1,1,-1,-1,1,1,1],'f4').tobytes())
class Sph:
    def __init__(s,p,r,c,a=1.):
        n=len(p);s.p=np.asarray(p,'f8');d=np.zeros((n,8),'f4');d[:,:3]=p;d[:,3]=r;d[:,4:7]=c;d[:,7]=a;s.d=d;s.n=n;s.b=ctx.buffer(d.tobytes(),dynamic=True);s.va=ctx.vertex_array(SPH,[(qk,'2f','k'),(s.b,'4f 4f/i','pr','col')])
    def up(s,p=None,c=None,a=None,r=None):
        if p is not None: s.d[:,:3]=p
        if c is not None: s.d[:,4:7]=c
        if a is not None: s.d[:,7]=a
        if r is not None: s.d[:,3]=r
        s.b.write(s.d.tobytes())
    def draw(s,V,rs=1.,seed=0,soft=0.): V.set(SPH);SPH['soft']=soft;SPH['rs']=rs;SPH['seed']=float(seed);s.va.render(moderngl.TRIANGLE_STRIP,4,instances=s.n)
class View:
    def __init__(v,Wn,C=(0,0,0),yaw=0,pitch=0,roll=0):  # Wn field width in the scene's unit
        a,b,c=yaw,pitch,roll;Ry=np.array([[np.cos(a),0,-np.sin(a)],[0,1,0],[np.sin(a),0,np.cos(a)]]);Rx=np.array([[1,0,0],[0,np.cos(b),np.sin(b)],[0,-np.sin(b),np.cos(b)]]);Rz=np.array([[np.cos(c),np.sin(c),0],[-np.sin(c),np.cos(c),0],[0,0,1]])
        v.R=Rz@Rx@Ry;v.C=np.array(C,float);v.s=1/Wn;v.W=Wn
    def set(v,p): p['R']=tuple(v.R.T.ravel().astype('f4'));p['C']=tuple(v.C);p['s']=float(v.s)
    def px(v,P):
        q=((np.asarray(P,float)-v.C)*v.s)@v.R.T;d=np.maximum(1.6-q[...,2],.02);return np.stack([960+q[...,0]/d*1.6*1920,540-q[...,1]/d*1.6*1920],-1),d
# solid mesh
MSH=ctx.program(vertex_shader='#version 330\n'+PJ+'in vec3 p;in vec3 n;in float c;out vec3 v,N,q;out float k;void main(){v=view(p);N=R*n;k=c;q=p;gl_Position=proj(v);}',
fragment_shader='#version 330\n'+MRT+DITH+'in vec3 v,N,q;in float k;uniform vec3 ca,cb;uniform float seed;float w3(vec3 p){return sin(p.x+2.1*sin(p.y*.7+k*40.))*sin(p.y*1.1+1.7*sin(p.x*.8+k*17.));}void main(){float nf=smoothstep(.06,.3,-v.z);if(ign(gl_FragCoord.xy+seed*5.588)>nf)discard;vec3 n=normalize(N);if(dot(n,v)>0.)n=-n;float A=w3(q*.0011),B=w3(q.yxz*.0031+4.),D=w3(q*.0087);vec3 g=dFdx(v)*0.;vec2 bp=vec2(A*.5+B*.35+D*.25,w3(q.yxz*.0013+9.)*.5+w3(q*.0035+2.)*.35+w3(q.yxz*.0091)*.25);n=normalize(n+vec3(bp*.22,0.));g0=vec4(mix(ca,cb,k)*(1.+.10*A+.07*B+.05*D),1);g1=vec4(n,-v.z);}')
# translucent membrane (premultiplied, fresnel)
MEM=ctx.program(vertex_shader='#version 330\n'+PJ+'in vec3 p;in vec3 n;in float c;out vec3 v,N,q;out float k;void main(){v=view(p);N=R*n;k=c;q=p;gl_Position=proj(v);}',
fragment_shader='#version 330\nout vec4 o;in vec3 v,N,q;in float k;uniform sampler2D g1;uniform vec3 col;uniform float a,ctr,lim;void main(){float z=-v.z;float dz=texelFetch(g1,ivec2(gl_FragCoord.xy),0).w;if(dz>0.&&dz<z)discard;vec3 n=normalize(N);float f=1.-abs(dot(n,normalize(v)));float b=.5+.5*sin(q.x*.011+2.*sin(q.y*.007))*sin(q.y*.013+2.*sin(q.z*.009));f=pow(f,2.4)*(1.)+.05+.03*b;f*=smoothstep(.08,.5,z)*exp(-max(z-1.6,0.)*lim);f*=mix(1.,ctr,k);float l=.55+.45*dot(n,normalize(vec3(-.5,.7,.5)));vec3 c=col*l*f*a;o=vec4(c,clamp(f*a*.35,0.,.9));}')
def mesh(prog,p,n,c,f):
    d=np.zeros((len(p),7),'f4');d[:,:3]=p;d[:,3:6]=n;d[:,6]=c;return ctx.vertex_array(prog,[(ctx.buffer(d.tobytes()),'3f 3f 1f','p','n','c')],ctx.buffer(np.asarray(f,'i4').tobytes()))
aow,aoh=W//2,H//2
ao_t=ctx.texture((aow,aoh),1,dtype='f2');ao_t.filter=(moderngl.LINEAR,)*2;ao_f=ctx.framebuffer([ao_t]);ao2=ctx.texture((aow,aoh),1,dtype='f2');ao2.filter=(moderngl.LINEAR,)*2;ao2f=ctx.framebuffer([ao2])
AO=Pass(DITH+'''uniform sampler2D g1;uniform float rad,seed;void main(){vec4 g=texture(g1,uv);if(g.w<=0.){o=vec4(1);return;}
vec3 P=vec3((uv-.5)*vec2(1,9./16.)/1.6*g.w,-g.w);float a=0.;float ph=ign(gl_FragCoord.xy+seed*3.)*6.283;float R=rad*g.w;
for(int i=0;i<14;i++){float f=(float(i)+.5)/14.;float t=ph+float(i)*2.39996;vec2 d=vec2(cos(t),sin(t)*16./9.)*f*rad*1.6;vec4 q=textureLod(g1,uv+d,0.);if(q.w<=0.)continue;vec3 Q=vec3((uv+d-.5)*vec2(1,9./16.)/1.6*q.w,-q.w)-P;float L=length(Q)+1e-5;a+=max(dot(Q/L,g.xyz)-.08,0.)*smoothstep(3.*R,.3*R,L);}
o=vec4(clamp(1.-a/14.*2.6,0.,1.));}''')
ABL=Pass('''uniform sampler2D a,g1;uniform vec2 d;void main(){float z=texture(g1,uv).w,s=0.,w=0.;for(int i=-3;i<=3;i++){vec2 q=uv+d*float(i);float k=exp(-abs(texture(g1,q).w-z)*30./max(z,.1));s+=texture(a,q).r*k;w+=k;}o=vec4(s/w);}''')
SH=Pass('''uniform sampler2D g0,g1,ao;uniform vec3 bg,bg2,kc,rc;uniform float fz,fd,amb,spec,sat;
void main(){vec4 g=texelFetch(g1,ivec2(gl_FragCoord.xy),0);vec2 q=uv-.5;vec3 B=mix(bg2,bg,smoothstep(0.,.62,length(q)));if(g.w<=0.){o=vec4(B,1);return;}
vec3 a=texelFetch(g0,ivec2(gl_FragCoord.xy),0).rgb;float A=texture(ao,uv).r;vec3 n=normalize(g.xyz);vec3 v=normalize(vec3(-q.x/1.6,-q.y*9./16./1.6,1.));vec3 L=normalize(vec3(-.55,.65,.62));float d=dot(n,L);float w=clamp((d+.25)/1.25,0.,1.);
float r=pow(1.-max(dot(n,v),0.),3.);vec3 h=normalize(L+v);float sp=pow(max(dot(n,h),0.),42.)*spec;
vec3 c=a*(kc*w*w*mix(.35,1.,A)+amb*A*A*vec3(.55,.68,1.)*(.6+.4*n.y))+a*r*rc*A+sp*A*kc*.5;
float f=1.-exp(-max(g.w-fz,0.)/fd);o=vec4(mix(c,B,f),1);}''')
def begin(): gb.use();ctx.disable(moderngl.BLEND);ctx.enable(moderngl.DEPTH_TEST);gb.clear(0,0,0,0)
def shade(t=0,bg=(.01,.012,.03),bg2=(.03,.03,.07),kc=(1.9,1.7,1.45),rc=(.5,.8,1.6),fz=1.7,fd=1.2,amb=.55,spec=.35,rad=.045,aok=1):
    ctx.disable(moderngl.DEPTH_TEST);AO(ao_f,g1=g1,rad=rad,seed=float(int(t*30)%64));ABL(ao2f,a=ao_t,g1=g1,d=(1/aow,0.));ABL(ao_f,a=ao2,g1=g1,d=(0.,1/aoh))
    SH(fb,g0=g0,g1=g1,ao=ao_t,bg=bg,bg2=bg2,kc=kc,rc=rc,fz=fz,fd=fd,amb=amb,spec=spec,sat=1.);fb.use();add()
# colour grade / diffraction blur of the finished linear frame
q1=[tex(480,270),tex(480,270)];q1f=[ctx.framebuffer([t]) for t in q1];hd2=tex(W,H);hd2f=ctx.framebuffer([hd2]);md=tex(960,540);mdf=ctx.framebuffer([md])
GA=Pass('uniform sampler2D s;uniform vec2 d;uniform float sg;void main(){vec4 c=vec4(0);float w=0.;for(int i=-24;i<=24;i++){float x=float(i)/24.*2.6;float k=exp(-.5*x*x);c+=texture(s,uv+d*x*sg)*k;w+=k;}o=c/w;}')
MIX=Pass('uniform sampler2D s,b;uniform float k,sat;uniform vec3 tint;void main(){vec3 c=mix(texture(s,uv).rgb,texture(b,uv).rgb,k);float l=dot(c,vec3(.3,.5,.2));o=vec4(mix(vec3(l)*tint,c,sat),1);}')
def post(sig=0.,sat=1.,tint=(1,1,1)): # sig: gaussian sigma in px
    ctx.disable(moderngl.BLEND);k=0.
    if sig>.7:
        sig=min(sig,120)
        down(mdf,s=hdr,px=(.5/W,.5/H));down(q1f[0],s=md,px=(.5/960,.5/540));e=max(sig*sig-6.,.1)**.5;GA(q1f[1],s=q1[0],d=(1/W,0.),sg=e);GA(q1f[0],s=q1[1],d=(0.,1/H),sg=e)
        if sig>60: GA(q1f[1],s=q1[0],d=(1/W,0.),sg=e*.62);GA(q1f[0],s=q1[1],d=(0.,1/H),sg=e*.62)
        sig=min(sig,120);k=float(ss(.7,9,sig))
    MIX(hd2f,s=hdr,b=q1[0],k=k,sat=float(sat),tint=tint);ident(fb,s=hd2);fb.use();add()
ident=Pass('uniform sampler2D s;void main(){o=texture(s,uv);}')
over=Pass('uniform sampler2D s;uniform float k;void main(){o=vec4(texture(s,uv).rgb*k,k);}')
ldr=ctx.texture((W,H),3);ldr.filter=(moderngl.LINEAR,)*2;ldrf=ctx.framebuffer([ldr]);FX=Pass('''uniform sampler2D s;float L(vec2 p){return dot(texture(s,p).rgb,vec3(.3,.59,.11));}
void main(){vec2 p=1./vec2(1920,1080);float a=L(uv+p*vec2(-1,-1)),b=L(uv+p*vec2(1,-1)),c=L(uv+p*vec2(-1,1)),d=L(uv+p*vec2(1,1)),m=L(uv);float lo=min(m,min(min(a,b),min(c,d))),hi=max(m,max(max(a,b),max(c,d)));vec3 C=texture(s,uv).rgb;if(hi-lo<max(.03,hi*.1)){o=vec4(C,1);return;}
vec2 g=vec2(-((a+b)-(c+d)),((a+c)-(b+d)));float r=max((a+b+c+d)*.03,.008);g=clamp(g/(min(abs(g.x),abs(g.y))+r),-8.,8.)*p;vec3 A=.5*(texture(s,uv+g*(1./3.-.5)).rgb+texture(s,uv+g*(2./3.-.5)).rgb);vec3 B=A*.5+.25*(texture(s,uv-g*.5).rgb+texture(s,uv+g*.5).rgb);float l=dot(B,vec3(.3,.59,.11));o=vec4(l<lo||l>hi?A:B,1);}''')
def fxaa(): ctx.disable(moderngl.BLEND);ident(ldrf,s=out_t);FX(out,s=ldr)
