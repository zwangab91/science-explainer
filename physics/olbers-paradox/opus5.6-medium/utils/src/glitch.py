# one-frame jumps: a frame that differs from both neighbours while they agree with each other; frozen frames too
import subprocess,numpy as np,sys
f=sys.argv[1];w,h=96,54;p=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout;F=np.frombuffer(p,np.uint8).reshape(-1,h,w).astype('f4');print('frames',len(F));fz=0
for i in range(1,len(F)-1):
    a,b,c=F[i-1],F[i],F[i+1];d1,d2=b-a,b-c;s=np.where(np.sign(d1)==np.sign(d2),np.minimum(abs(d1),abs(d2)),0)-1.5*abs(a-c)
    if s.max()>9 and (s>9).sum()>2:print('jump',i,round(i/24,2),round(float(s.max()),1),int((s>9).sum()))
    st=abs(d2).mean()
    if st>9:print('cut?',round(i/24,2),round(float(st),1))
