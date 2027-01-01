"""Independent check: brute-force retarded-time picture of a moving die, versus an ordinary die turned by arcsin(v)."""
import numpy as np
def seen(v,D,squash=True,delay=True):
    """corners of a 1 m cube at the moment-of-arrival chosen so that the near face is broadside; camera at distance D on the z axis. returns image x (metres at the near face)"""
    g=1/np.sqrt(1-v*v) if squash else 1.; X=np.array([[x,y,z] for x in(-.5,.5) for y in(-.5,.5) for z in(0.,1.)]) # z depth away from the near face
    T=D # arrival time (c=1): light leaving the middle of the near face at t=0
    out=[]
    for x,y,z in X:
        t=0.
        for _ in range(200): # solve t = T - distance(t) by iteration
            px=x/g+v*t; t=(T-np.sqrt(px**2+y**2+(D+z)**2)) if delay else 0.
        px=x/g+v*t; out.append([px*D/(D+z),y*D/(D+z)])
    return X,np.array(out)
for v in(.5,.8,.9,.99,.999):
    X,p=seen(v,1e5); near=X[:,2]==0; L=X[:,0]<0
    nw=p[near&~L,0].mean()-p[near&L,0].mean(); tw=p[near&L,0].mean()-p[~near&L,0].mean(); a=np.arcsin(v)
    R=X-[0,0,.5]; q=R[:,0]*np.cos(a)+R[:,2]*(-np.sin(a)); q2=p[:,0]; err=np.ptp(q-q2)
    print(f'v={v}: near {nw:.4f} tail {tw:.4f} sum of squares {nw**2+tw**2:.6f} angle {np.degrees(a):.2f} deg, worst corner mismatch with a turned die {err:.1e} m')
X,p=seen(.8,1e5,squash=False);print('no squash: total width',np.ptp(p[:,0]))
X,p=seen(.8,5.);print('close (5 m):',np.round(p,3).tolist())
c=299792458;print('extra metre takes',1e9/c,'ns; energy for 1 kg at .8c',(1/.6-1)*c*c,'J =',(1/.6-1)*c*c/4.184e15,'Mt'); print('slices: 400 ps ->',c*400e-12/2*100,'cm depth; shift at .8c',.8*c*400e-12/2*100,'cm; 300 ps gate ->',c*300e-12/2*100,'cm; film light speed',c*400e-12/2*30,'m/s')
