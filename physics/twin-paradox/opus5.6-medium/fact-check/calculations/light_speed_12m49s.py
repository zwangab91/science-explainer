"""Twin Paradox, the 12:49 cut: speed of the light and the ball in the race (3:59 to 4:11), in pixels a second at 1920 wide.
Run: python3 light_speed_12m49s.py FILM.mp4 (needs numpy and ffmpeg)."""
import sys,subprocess,numpy as np
W,H=960,200
def seg(a,d):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(d),'-i',sys.argv[1],'-vf','scale=960:540:flags=area,crop=960:200:0:130','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,H,W,3).astype(np.float32)
def light(f,x0,x1):  # warm bright dot: red high, blue clearly lower
    g=f[14:158,x0:x1];s=np.clip(g[...,0]-g[...,2]-12,0,None)*(g[...,0]>150);
    if s.sum()<50:return None
    # core: weight steeply
    s=s*(g[...,0]/255)**8; y,x=np.mgrid[14:158,x0:x1];return (s*x).sum()/s.sum(),(s*y).sum()/s.sum()
def ball(f,x0,x1):  # blue-grey ball
    g=f[14:158,x0:x1];s=(g.min(2)>120)*(np.abs(g[...,0]-g[...,2])<60)*(g[...,2]>=g[...,0]-5)*1.
    if s.sum()<8:return None
    y,x=np.mgrid[14:158,x0:x1];return (s*x).sum()/s.sum(),(s*y).sum()/s.sum()
def fit(T,P,a,b,i):
    q=[(t,p[i]) for t,p in zip(T,P) if p and a<t<b];t,p=np.array(q).T;c=np.polyfit(t,p,1);r=p-np.polyval(c,t);return c[0],np.abs(r).max(),len(q)
t0=238.0;F=seg(t0,13);T=t0+np.arange(len(F))/30
LA=[light(f,80,180) for f in F];BA=[ball(f,80,180) for f in F]
LB=[light(f,262,958) for f in F];BB=[ball(f,262,958) for f in F]
bcr=1.966;B=238.58
k=2 # to 1920 px
va=fit(T,LA,B+.3,B+bcr-.2,1);print('Ada light up px/s %.1f (fit err %.1f, %d frames)'%(-va[0]*k,va[1]*k,va[2]))
va=fit(T,BA,B+.3,B+3*bcr-.3,1);print('Ada ball up %.1f (err %.1f, n %d)'%(-va[0]*k,va[1]*k,va[2]))
x=fit(T,LB,B+.4,B+bcr/.6-.3,0);y=fit(T,LB,B+.4,B+bcr/.6-.3,1);print('Ben light x %.1f y %.1f total %.1f'%(x[0]*k,-y[0]*k,k*np.hypot(x[0],y[0])),x[1:],y[1:])
x=fit(T,BB,B+.4,B+5*bcr-.5,0);y=fit(T,BB,B+.4,B+5*bcr-.5,1);print('Ben ball x %.1f y %.1f'%(x[0]*k,-y[0]*k),x[1:],y[1:])
