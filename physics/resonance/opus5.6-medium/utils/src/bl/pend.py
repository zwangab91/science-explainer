# row of pendulums on a shaken bar (metres). exact response of each to the bar's motion, solved in sim()
from lib import *
n=21;g_=9.81;Q=40.
f0=np.linspace(1.02,.46,n)          # Hz, short to long
Ls=g_/(2*np.pi*f0)**2
def sim(prog,T,dt=1/960,fps=24,speed=3.):
    # prog(t)->(freq, amp of bar in m); small-angle driven damped oscillator, RK-free symplectic
    x=np.zeros(n);v=np.zeros(n);w=2*np.pi*f0;ph=0;out=[];k=0;t=0;ub=0
    while t<=T:
        if t>=k*speed/fps-1e-9:out.append((x.copy(),ub));k+=1
        f,a=prog(t);ph+=2*np.pi*f*dt;ub=a*np.sin(ph);v+=(-w*w*Ls*np.sin((x-ub)/Ls)-w/Q*v)*dt;x+=v*dt;t+=dt
    return out
if __name__=='__main__':
    O=ROOT+'src/o/pend/';os.makedirs(O,exist_ok=True)
    i1,i2=10,4  # which answer first / second
    sw=46.8   # film time 105.6 s; bar starts at film time 90.0 s; shown 3x faster than real
    def prog(t):return (f0[i1]*.992 if t<sw else f0[i2]*.985),.005*min(1,t/1.5)
    S=sim(prog,79.9)
    if 'info' in A:
        X=np.array([s[0] for s in S]);print('L',Ls.round(3));[print(q,(np.abs(X[q-12:q+12]).max(0)*100).round(1)) for q in(168,300,360,450,530,620)];print(len(S));sys.exit()
    c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=3
    sp=.075;xs=(np.arange(n)-(n-1)/2)*sp;Hb=1.28
    oak=mat('oak',r=.35,noise=(4,(.16,.075,.03),(.36,.19,.085),(.6,6,6)),bump=(6,.1,.01,(.6,8,8)),coat=.2);steel=mat('st',(.6,.6,.62),.22,1);thr=mat('th',(.75,.72,.66),.7)
    bar=cube((0,0,Hb),(n*sp+.12,.05,.04),oak,bv=.006)
    mv=[bar]
    for s in(-1,1):
        X=s*(n*sp/2+.16);cube((X,0,.66),(.05,.05,1.3),oak,bv=.006);cube((X,0,.012),(.09,.7,.025),oak,bv=.006);rod((X,0,Hb),(s*(n*sp/2+.03),0,Hb),.008,steel)
    balls=[];thl=[]
    import colorsys
    for i in range(n):
        u=i/(n-1);h=colorsys.hsv_to_rgb(.02+.60*u,.80,.80);M=mat(f'b{i}',tuple(q**2.2 for q in h),.16,coat=.6)
        b=sph((xs[i],0,Hb-Ls[i]),.030,M,40);balls.append(b)
        t=rod((0,0,0),(0,0,-1),.0014,thr,8);t.rotation_mode='QUATERNION';thl.append(t)
        # t mesh is centred at -0.5
    floor=mat('fl',(.045,.05,.065),.22,bump=(2,.05,.02,(1,1,1)));bpy.ops.mesh.primitive_plane_add(size=60);bpy.context.object.data.materials.append(floor)
    wall=mat('wa',(.10,.12,.17),.9);cube((0,3.2,3),(30,.1,8),wall)
    area((-2.2,-1.6,3.4),(0,0,.8),1.2,1.2,(1,.80,.58),95);area((3,-1,2.2),(0,0,.7),.6,2.4,(.5,.68,1),45);area((0,2.9,.3),(0,3.2,2.4),4,.3,(.35,.5,1),28);bg((.012,.015,.025))
    rg=range(len(S));st=int(A.get('k',0));N=int(A.get('N',1))
    # balls swing toward/away from the viewer: camera 3/4
    look((-2.35,-2.15,1.62),(0.03,0,.80),42,None,None)
    sc.render.use_border=True;sc.render.use_crop_to_border=False;sc.render.border_min_x=.14;sc.render.border_max_x=.80;sc.render.border_min_y=.12;sc.render.border_max_y=.90
    if 'full' in A:sc.render.use_border=False
    fr=[int(q) for q in A['f'].split(',')] if 'f' in A else [i for i in rg if i%N==st]
    for i in fr:
        x,ub=S[i];ubx=ub
        bar.location.y=ubx
        for j in range(n):
            y=x[j];d=np.clip((y-ubx)/Ls[j],-.95,.95);p=V((xs[j],ubx,Hb-.02));q=V((xs[j],ubx+Ls[j]*d,Hb-Ls[j]*math.sqrt(1-d*d)));balls[j].location=q
            thl[j].location=(p+q)/2;thl[j].rotation_quaternion=(q-p).to_track_quat('Z','Y');thl[j].scale=(1,1,(q-p).length)
        render(O+f'{i:04d}.jpg')
