"""Dice tumbling on a table (MuJoCo rigid bodies, 1.6 cm dice). Writes poses 48 times a second in film time."""
import mujoco,numpy as np,json,sys
C={(c['id'],c['i']):(c['t0'],c['t1']) for c in json.load(open('cues.json'))['cues']}
q=lambda a,i=0:C[(a,i)][0]
S=.8
def sim(name,throws,t0,t1,seed):
    N=sum(n for _,n in throws);g=np.random.default_rng(seed)
    xml=f'<mujoco><option timestep=".0005" gravity="0 0 -981" iterations="60"/><default><geom solref=".003 .55" solimp=".95 .99 .01" friction=".45 .01 .005"/></default><worldbody><geom type="plane" size="60 60 1"/>'
    # invisible fence: x in +-15, y (towards viewer = -y) in -11..1.5
    for p,s in(((-16.5,-5,5),(.5,20,40)),((16.5,-5,5),(.5,20,40)),((0,-2.,5),(30,.5,40)),((0,-14.5,5),(30,.5,40))): xml+=f'<geom type="box" pos="{p[0]} {p[1]} {p[2]}" size="{s[0]} {s[1]} {s[2]}" friction=".1" rgba="0 0 0 0"/>'
    for i in range(N): xml+=f'<body name="d{i}" pos="{(i%10)*4} 200 {5+4*(i//10)}"><freejoint/><geom type="box" size="{S-.12} {S-.12} {S-.12}" margin="0" mass=".005" /></body>'.replace(f'size="{S-.12} {S-.12} {S-.12}"',f'size="{S} {S} {S}"')
    m=mujoco.MjModel.from_xml_string(xml+'</worldbody></mujoco>');d=mujoco.MjData(m)
    m.opt.enableflags|=0;rel=np.full(N,1e9);k=0;ini={}
    for t,n in throws:
        for j in range(n):
            rel[k]=t+(j/max(n,1))*min(.45,.05*n);side=1 if n<30 else (1 if j%2 else -1)
            ini[k]=(np.array([side*g.uniform(9,14),g.uniform(-12,-5) if n>1 else -7.,g.uniform(9,14)+(j%5)*1.8]),np.array([-side*g.uniform(18,48),g.uniform(-14,14) if n>1 else 0,g.uniform(-50,-10)]),g.uniform(-28,28,3),g.normal(size=4));k+=1
    F=int((t1-t0)*48);out=np.zeros((F,N,7),'f4');on=np.zeros(N,bool);h=m.opt.timestep;st=round(1/48/h)
    for f in range(F):
        t=t0+f/48
        for i in np.where(~on&(rel<=t))[0]:
            p,v,w,qq=ini[i];d.qpos[7*i:7*i+3]=p;d.qpos[7*i+3:7*i+7]=qq/np.linalg.norm(qq);d.qvel[6*i:6*i+3]=v;d.qvel[6*i+3:6*i+6]=w;on[i]=True
        out[f]=d.qpos.reshape(N,7);out[f,~on,1]=1e4
        for _ in range(st if True else 1):
            for i in np.where(~on)[0]: d.qvel[6*i:6*i+6]=0;d.qpos[7*i+2]=5+4*(i//10)
            mujoco.mj_step(m,d)
    np.savez(f'cache/{name}.npz',p=out,t0=t0);z=out[-1,:,2];print(name,'rest z',z.min(),z.max(),'motion',abs(out[-1]-out[-20]).max())
if __name__=='__main__':
    a={'A':lambda:sim('diceA',[(q('e1',2)-.25,1),(q('e3')-.4,1),(q('e4')-.45,1),(q('e4',1)-.45,2),(q('e4',2)-.45,5)],q('e1',2)-1,q('e5')+1,3),
       'B':lambda:sim('diceB',[(q('e5',1)-.3,1),(q('e6')-.3,2),(q('e6',1)-.45,7),(q('e6',2)-.6,40)],q('e5')-.5,q('e7')+1,5)}
    a[sys.argv[1]]()
