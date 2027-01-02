# Measures how fast the light moves across the finished picture, in pixels a second along its path.
#   python checks/check-light-speed.py twin-paradox.mp4      (needs numpy, and ffmpeg on the path)
import sys,subprocess as S,numpy as np
F=sys.argv[1]
def track(t0,t1,x0,y0,w,h):
    n=int(round((t1-t0)*30));b=S.run(['ffmpeg','-v','error','-ss',f'{t0:.3f}','-i',F,'-frames:v',str(n),'-vf',f'crop={w}:{h}:{x0}:{y0}','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=S.PIPE).stdout
    X=np.frombuffer(b,np.uint8).reshape(-1,h,w,3).astype(float);P=[]
    for f in X:
        m=f.min(2);q=np.where(m>=max(150,m.max()-25),m-max(150,m.max()-25)+1,0)
        i,j=np.unravel_index(m.argmax(),m.shape);yy,xx=np.mgrid[:h,:w];q=q*((yy-i)**2+(xx-j)**2<22**2)
        P.append((x0+(q*xx).sum()/q.sum(),y0+(q*yy).sum()/q.sum()) if q.sum()>0 else (np.nan,np.nan))
    return np.array(P)
def front(t0,t1,x0,y0,w,h,to):   # the leading edge of a flash that runs sideways: the outermost warm, bright column
    n=int(round((t1-t0)*30));b=S.run(['ffmpeg','-v','error','-ss',f'{t0:.3f}','-i',F,'-frames:v',str(n),'-vf',f'crop={w}:{h}:{x0}:{y0}','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=S.PIPE).stdout
    X=np.frombuffer(b,np.uint8).reshape(-1,h,w,3).astype(float);q=((X[...,0]>200)&(X[...,0]-X[...,2]>45)).sum(1)>2;x=[(np.where(c)[0][-1 if to>0 else 0] if c.any() else np.nan) for c in q]
    t=np.arange(len(x))/30;x=np.array(x);k=~np.isnan(x);return abs(np.polyfit(t[k],x[k],1)[0])
def speed(P,k=6,ax=1):   # median over stretches without a turn; ax: 1 = up and down, 0 = sideways
    d=P[k:]-P[:-k];v=np.hypot(*d.T)/k*30;ok=[i for i in range(len(v)) if np.all(np.diff(P[i:i+k+1,ax])>.2) or np.all(np.diff(P[i:i+k+1,ax])<-.2)];return float(np.median(v[ok])),len(ok)
def pair(nm,A,B):
    a,na=speed(track(*A));b,nb=speed(track(*B));print(f'{nm}: Ben {a:.1f}, Ada {b:.1f} pixels a second, ratio {b/a:.4f} ({na}, {nb} samples)');return b/a
r=[pair('five against three, first run',(103.6,112.6,270,456,120,238),(103.6,112.6,620,456,1200,238)),
   pair('five against three, second run',(114.6,119.1,270,456,120,238),(114.6,119.1,620,456,1200,238))]
a,_=speed(track(204.3,211.4,900,310,120,212));b,_=speed(track(222,234,300,310,1400,212));print(f'ball and light: on her ship {a:.1f}, for Ben {b:.1f} pixels a second, ratio {b/a:.4f}');r.append(b/a)
a,_=speed(track(88.2,92.3,300,456,200,220));b,_=speed(track(95,102.3,380,456,1500,220));print(f'one clock: on her ship {a:.1f}, seen from Earth {b:.1f}, ratio {b/a:.4f}');r.append(b/a)
a,_=speed(track(174.8,176.7,240,440,120,344));b,_=speed(track(174.9,178,720,440,560,344));print(f'one tick, step by step: on her ship {a:.1f}, for Ben {b:.1f}, ratio {b/a:.4f}');r.append(b/a)
# light against the moving clocks (or Ada), whose speed on the same picture is 0.8 of light speed
for nm,T,px in(('two clocks, Ben\'s map',(535.4,536.8,970,415,200,30,1),600/(544.175-537.585)/.8),('two clocks, her map out',(554.6,560,300,415,1300,30,-1),150*6/(561.724-552.777)),('two clocks, her map home',(607.9,610,500,415,700,30,1),200*6/(613.226-607.317))):
    a=front(*T);print(f'{nm}: light {a:.1f}, should be {px:.1f}, ratio {a/px:.4f}');r.append(a/px)
assert all(abs(q-1)<.015 for q in r),'light at two speeds';print('the same speed of light everywhere, within 1.5%')
