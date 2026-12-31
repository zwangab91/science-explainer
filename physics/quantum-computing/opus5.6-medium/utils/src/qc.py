# python qc.py film.mp4 : looks for dark frames, one-frame glitches and lists the cuts
import subprocess,sys,numpy as np
p=subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-vf','scale=160:90,format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(p,np.uint8).reshape(-1,90,160).astype(float);d=np.abs(np.diff(a,axis=0)).mean((1,2));m=a.mean((1,2))
print(len(a),'dark frames',[(round(i/24,2)) for i in range(len(m)) if m[i]<2][::12])
# isolated spikes: frame differs from both neighbours, while neighbours agree
s=[round(i/24,2) for i in range(1,len(a)-1) if d[i-1]>2.5 and d[i]>2.5 and np.abs(a[i+1]-a[i-1]).mean()<.4*min(d[i-1],d[i])];print('one-frame glitches',s)
print('cuts',[round((i+1)/24,2) for i in range(len(d)) if d[i]>9])
