"""Follows the flash of light across the finished film and measures its speed on screen.
Used by light_speed_first_version.py and light_speed_corrected.py. Needs numpy, and ffmpeg on the path.
The flash is the brightest spot after smoothing. A straight line is fitted through its places, one for each frame.
"off line" is the largest distance from that line, in pixels: it is large if a window crosses a turn or catches something else."""
import subprocess,numpy as np
FILM=None                                   # set by the script that uses this
def clip(t0,n,x,y,w,h):                     # n frames from t0 seconds, cut to the box x,y,w,h at 1920 x 1080
    b=subprocess.run(['ffmpeg','-v','error','-ss','%.4f'%(t0-.005),'-i',FILM,'-frames:v',str(n),'-vf',f'crop={w}:{h}:{x}:{y}','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,h,w,3).astype(float)
def uniform_filter(a,k):
    r=k//2;c=np.pad(a,((r+1,r),(r+1,r)),mode='edge').cumsum(0).cumsum(1);return (c[k:,k:]-c[:-k,k:]-c[k:,:-k]+c[:-k,:-k])/k/k
def pos(f):
    g=f.sum(2);b=uniform_filter(np.minimum(g,720),23);y,x=np.unravel_index(b.argmax(),b.shape)
    m=b>b.max()*.985;ys,xs=np.nonzero(m);return xs.mean(),ys.mean()
def go(nm,t0,n,bx):
    P=np.array([pos(f) for f in clip(t0,n,*bx)]);i=np.arange(len(P));ax=np.polyfit(i/30,P[:,0],1);ay=np.polyfit(i/30,P[:,1],1)
    r=np.hypot(P[:,0]-np.polyval(ax,i/30),P[:,1]-np.polyval(ay,i/30)).max();s=np.hypot(ax[0],ay[0]);print('%-28s across %.1f up %.1f speed %.1f (off line %.1f, n %d)'%(nm,ax[0],ay[0],s,r,len(P)));return s
