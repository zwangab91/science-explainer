"""Twin Paradox: every frame of the corrected 11:44 cut against the same frame of the first 11:44 cut, at 480 x 270.
Prints each stretch where more than 6 points differ by more than 24 of 255 brightness steps, and the box they lie in (1920 x 1080).
Run: python3 compare_versions.py FIRST.mp4 CORRECTED.mp4 (needs numpy and ffmpeg; about three minutes)."""
import sys,subprocess,numpy as np
W,H=480,270
def op(p): return subprocess.Popen(['ffmpeg','-v','error','-i',p,'-an','-sn','-vf',f'scale={W}:{H}:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=10**8)
a=op(sys.argv[1]);b=op(sys.argv[2]);N=W*H*3;r=[];i=0
while 1:
    x=a.stdout.read(N);y=b.stdout.read(N)
    if len(y)<N: break
    Y=np.frombuffer(y,np.uint8).reshape(H,W,3)
    if len(x)==N:
        d=np.abs(np.frombuffer(x,np.uint8).astype(np.int16).reshape(H,W,3)-Y).max(2)
        m=d>24;ys,xs=np.nonzero(m)
        r.append((d.max(),d.mean(),m.sum(),*( (xs.min()*4,ys.min()*4,xs.max()*4,ys.max()*4) if len(xs) else (0,0,0,0))))
    i+=1
print('frames in the corrected cut',i,'compared',len(r))
r=np.array(r);m=(r[:,2]>6)
f=np.nonzero(m)[0];g=[]
for i in f:
    if g and i-g[-1][1]<=15:g[-1][1]=i
    else:g.append([i,i])
T=lambda i:'%d:%05.2f'%(i//1800,i/30%60)
for a,b in g:
    k=r[a:b+1];k=k[k[:,2]>6]
    print(T(a),T(b),'frames',len(k),'max %d mean %.2f px %d'%(k[:,0].max(),k[:,1].max(),k[:,2].max()),'box',*(int(q) for q in(k[:,3].min(),k[:,4].min(),k[:,5].max(),k[:,6].max())))
o=r[~m];print('other frames',len(o),'max diff',int(o[:,0].max()),'mean %.2f'%o[:,1].max())
