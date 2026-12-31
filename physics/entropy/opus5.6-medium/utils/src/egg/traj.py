import numpy as np
R=2.2;g=981.;v0=7.;FPS=24
# roll off a bench edge as a solid cylinder: pivot about the edge until the normal force vanishes, then free fall
th=0.;w=v0/R;t=0;dt=1e-5;TH=[0.];
while g*np.cos(th)>R*w*w: w+=2*g/3/R*np.sin(th)*dt;th+=w*dt;t+=dt;TH.append(th)
TH=np.array(TH);Tp=t;V=R*w;vx,vz=V*np.cos(th),-V*np.sin(th);wl=w
vi=215.;Ta=(vi+vz)/g;drop=(vi*vi-vz*vz)/2/g;ZB=2.26+drop-R*np.cos(th);XE=12-vx*Ta-R*np.sin(th);Tl=-Ta;T0=-Ta-Tp
ROT=T0*0
def pose(tau): # centre x,z and rotation (about +y) relative to impact pose
    end=th+wl*Ta
    if tau>=Tl: s=tau-Tl;return XE+R*np.sin(th)+vx*s,ZB+R*np.cos(th)+vz*s-g*s*s/2,th+wl*s-end
    if tau>=T0: a=TH[min(int((tau-T0)/dt),len(TH)-1)];return XE+R*np.sin(a),ZB+R*np.cos(a),a-end
    return XE+v0*(tau-T0),ZB+R,v0/R*(tau-T0)-end
# clip frame -> physical time; slow motion ramps: 1x on the bench, 6x slow in the fall, 30x slow at the break
def clip():
    ts=[T0-.55];
    while ts[-1]<.31:
        x=ts[-1];s=lambda a,b:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
        l=np.log(1.)*(1)+np.log(1/6.)*s(T0+.1,Tl+.01)+(np.log(1/30.)-np.log(1/6.))*s(-.05,0)+(np.log(1/4.)-np.log(1/30.))*s(.05,.2)
        ts.append(x+np.exp(l)/FPS)
    return np.array(ts)
C=clip()
if __name__=='__main__':print('v leave',vx,vz,'spin',wl,'bench',ZB,'edge',XE,'Tp',Tp,'Ta',Ta,'frames',len(C),'impact at',np.searchsorted(C,0),'fall at',np.searchsorted(C,Tl))
