from gfx import *
D=dict(np.load('sim/nail.npz'));FO=int(D['f0'])
tex=ctx.texture((320,84),1);tex.filter=(moderngl.LINEAR,moderngl.LINEAR);tex.repeat_y=True;tex.repeat_x=False
_n=Prog('''uniform float hot;uniform float xr;
void main(){vec3 V=normalize(eye-wp),N=normalize(wn);float u=clamp(-lp.z/9.,0.,1.);float v=atan(lp.y,lp.x)/6.28318+.5;
 float m=textureLod(tex,vec2(u,v),0.).r;float k=smoothstep(.35,.65,m);
 vec3 g=mix(vec3(.02,.13,.85),vec3(1.,.46,.075),k);float seam=4.*k*(1.-k);
 vec3 metal=pbr(N,V,vec3(.45,.46,.5),1.,.3,1.);
 vec3 cc=pbr(N,V,g,.55,.28,1.)*1.1+g*.16;cc*=1.-.5*seam;
 float up=smoothstep(.2,.6,-lp.z);
 vec3 col=mix(metal,cc,xr*up);col+=.5*hot*vec3(1.,.13,.015)*(.55+.45*(1.-max(dot(N,V),0.)))*.75;F=fin(col*e.z);}''')
_g=Prog('''uniform float hot;void main(){vec3 V=normalize(eye-wp),N=normalize(wn);bool tip=lp.x<-2.4;vec3 b_=tip?vec3(.6,.61,.64):vec3(.22,.006,.008);
 vec3 col=pbr(N,V,b_,tip?1.:0.,tip?.25:.3,1.);if(!tip)col+=env(reflect(-V,N),.08)*.06;F=fin(col*e.z);}''')
L_=9.;r=.62
pr=[(0,0),(1.25,0),(1.38,-.05),(1.42,-.17),(1.36,-.30),(.85,-.42),(r+.04,-.55),(r,-.75)]
for g in range(4):
    z=-1.0-.26*g;pr+=[(r,z),(r-.05,z-.04),(r-.05,z-.11),(r,z-.15)]
pr+=[(r,-2.2),(r,-L_+1.7),(r*.93,-L_+1.5),(.03,-L_+.03),(0,-L_)]
na=Inst(_n,*(lambda v,n,f:(v,-n if n[np.argmax(v[:,0])][0]<0 else n,f))(*lathe(pr,72,32)),1);na.tex=tex
def rbox(sx,sy,sz,rr=.16):
    # rounded box through superellipsoid-like grid per face
    V=[];N=[];F=[];n=14
    for ax in range(3):
        for sg in(-1,1):
            k=len(V)
            for i in range(n+1):
                for j in range(n+1):
                    f=lambda q:-1+2*q/n
                    p=np.zeros(3);p[ax]=sg;p[(ax+1)%3]=f(i);p[(ax+2)%3]=f(j)
                    s_=np.array((sx,sy,sz));e=lambda q,s0:np.sign(q)*(s0-rr*(1-abs(q))/ (2/n) if abs(q)>1-2/n else s0-rr) if False else 0
                    P=p*s_;I=np.clip(P,-(s_-rr),s_-rr)
                    # remap border samples onto rounded corners
                    d=P-I;l=np.linalg.norm(d);nn=d/l;V.append(I+nn*rr);N.append(nn)
            for i in range(n):
                for j in range(n):a=k+i*(n+1)+j;F+=[(a,a+1,a+n+2),(a,a+n+2,a+n+1)]
    return np.array(V),np.array(N),np.array(F)
def grid_box(sx,sy,sz,rr=.16):
    V=[];N=[];F=[];s_=np.array((sx,sy,sz));cs=[-1,-.0]
    for ax in range(3):
        o=[(ax+1)%3,(ax+2)%3];A=[]
        for a in o:
            q=s_[a]-rr;A.append(np.concatenate([-q-rr*np.sin(np.linspace(math.pi/4,0,6)),q+rr*np.sin(np.linspace(0,math.pi/4,6))]))
        for sg in(-1,1):
            k=len(V);nb=len(A[1])
            for x in A[0]:
                for y in A[1]:
                    ex=max(0,abs(x)-(s_[o[0]]-rr))/rr;ey=max(0,abs(y)-(s_[o[1]]-rr))/rr
                    nn=np.zeros(3);nn[o[0]]=np.sign(x)*ex;nn[o[1]]=np.sign(y)*ey;nn[ax]=sg*math.sqrt(max(.0,1-ex*ex-ey*ey));nn/=np.linalg.norm(nn)
                    p=np.zeros(3);p[o[0]]=x if ex==0 else np.sign(x)*(s_[o[0]]-rr)+nn[o[0]]*rr;p[o[1]]=y if ey==0 else np.sign(y)*(s_[o[1]]-rr)+nn[o[1]]*rr;p[ax]=sg*(s_[ax]-rr)+nn[ax]*rr;V.append(p);N.append(nn)
            for i in range(len(A[0])-1):
                for j in range(nb-1):a=k+i*nb+j;F+=[(a,a+1,a+nb+1),(a,a+nb+1,a+nb)]
    return np.array(V),np.array(N),np.array(F)
mg=Inst(_g,*grid_box(3.4,1.15,1.15,.2),1);ov=Ov()
def frame(t):
    i=int(np.clip(round(t*24)-FO,0,len(D['o'])-1));tex.write(D['o'][i].tobytes())
    xr=smooth((t-137.2)/1.6);hot=smooth((t-147.2)/2.2)*(1-.0)
    # nail axis along world -x (head at right side of the magnet): local -z -> world -x
    # magnet arrives from the right and the head snaps on
    mx=6.2+9.*(1-smooth((t-141.7)/1.9)); gap=max(0,mx-3.4)
    sn=smooth((t-143.35)/.22);nx=2.35+.45*sn
    td=t-150.0;fall=0 if td<0 else 11*td*td
    rot=0 if td<0 else .9*td*td
    a=math.pi/2;q0=np.array((0,math.sin(a/2),0,math.cos(a/2)))  # z->x
    qs=np.array((0,-math.sin(rot/2),0,math.cos(rot/2)))
    def mul(p,q):return np.array((p[3]*q[0]+p[0]*q[3]+p[1]*q[2]-p[2]*q[1],p[3]*q[1]-p[0]*q[2]+p[1]*q[3]+p[2]*q[0],p[3]*q[2]+p[0]*q[1]-p[1]*q[0]+p[2]*q[3],p[3]*q[3]-p[0]*q[0]-p[1]*q[1]-p[2]*q[2]))
    rl=.10*(t-134);qr=np.array((0,0,math.sin(rl/2),math.cos(rl/2)))
    na.set(mul(qs,mul(q0,qr)),[(nx,0,-fall)],(1,1,1,1),(1,1,1,1));mg.set((0,0,0,1),[(mx,0,0)],(1,1,1,1),(1,1,1,1))
    d=17.8-1.5*smooth((t-133.8)/9)+1.0*smooth((t-142)/3);sx=-1.9+1.7*smooth((t-141.7)/2)
    eye=np.array((sx-2.2+.12*(t-134),-d,3.4));tg=(sx,0,-.1)
    VP=scene([na,mg],eye,tg,34,shc=(0,0,0),shr=11,fogc=(.004,.006,.014),fogd=.03,fog0=20,warm=hot*.5,t=t,hot=hot,xr=xr);ov.clear()
    f=win(t,138.4,141.9,.5)
    if f>0:ov.text(W/2,930,'patches cancel',40,UIW,f,.5);ov.text(W/2,980,'magnetic domains, enlarged',28,UID,f,.5)
    f=win(t,143.8,147.0,.4)
    if f>0:ov.text(W/2,930,'patches in line',40,UIG,f,.5)
    return post(focus=d,dof=8,maxr=8,bloom=.05,expo=.95,ov=ov.done(),seed=int(t*24))
