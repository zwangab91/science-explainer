# frame-to-frame jumps per segment: flags cuts, flashes, frozen runs
import subprocess,sys,numpy as np
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=160:90,format=gray','-f','rawvideo','-'],capture_output=True).stdout,'u1').reshape(-1,90,160).astype(float)
    d=abs(np.diff(a,axis=0)).mean((1,2));k=int(f.split('/')[-1][:3])*8
    print(f,'frames',len(a),'jumps',[(round(k+(i+1)/30,2),round(d[i],1)) for i in np.where(d>np.median(d)*12+2)[0]][:8],'frozen',int((d<.004).sum()))
