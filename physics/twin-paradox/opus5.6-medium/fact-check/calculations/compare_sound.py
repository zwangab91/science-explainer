"""Twin Paradox: the soundtrack of the corrected 11:44 cut against the first 11:44 cut, in windows of 2 seconds.
For each window: the shift in milliseconds that fits best, and how much is left after that shift (0 = the same sound).
Prints the windows with a shift above 0.8 ms or more than 0.12 left.
Run: python3 compare_sound.py FIRST.mp4 CORRECTED.mp4 (needs numpy and ffmpeg)."""
import sys,subprocess,numpy as np
from numpy.fft import rfft,irfft,rfftfreq
s=24000
load=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-ac','1','-ar',str(s),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768
a=load(sys.argv[1]);b=load(sys.argv[2])
# lag per 2 s window and residual after aligning with sub-sample shift
def al(t,w=2.):
    n=int(w*s);i=int(t*s);x=a[i:i+n];y=b[i:i+n]
    if x.std()<1e-3:return None
    X,Y=rfft(x),rfft(y);c=irfft(np.pad(X.conj()*Y,(0,n*4-n//2)),n*8);k=c.argmax();k=k-n*8 if k>n*4 else k;lag=k/8
    z=irfft(X*np.exp(-2j*np.pi*rfftfreq(n)*lag),n);m=slice(200,-200)
    return lag/s*1000,np.sqrt(((z-y)[m]**2).mean()/(y[m]**2).mean())
out=[]
for t in np.arange(0,702,2.):
    r=al(t)
    if r: out.append((t,)+r)
o=np.array(out);bad=o[(np.abs(o[:,1])>.8)|(o[:,2]>.12)]
print(len(o),'windows; lag range of the good ones %.2f to %.2f ms'%(o[:,1][o[:,2]<.12].min(),o[:,1][o[:,2]<.12].max()))
for t,l,r in bad:print('%d:%04.1f lag %.2f ms resid %.2f'%(t//60,t%60,l,r))
