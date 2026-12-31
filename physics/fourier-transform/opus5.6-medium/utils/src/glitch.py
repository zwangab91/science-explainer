import subprocess,numpy as np,sys
p=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','scale=160:90,format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(p,'u1').reshape(-1,90,160).astype(float);d=np.abs(np.diff(a,axis=0)).mean((1,2));print(len(a),'frames; mean level min',a.mean((1,2))[30:-20].min())
s=np.abs(a[2:]-a[:-2]).mean((1,2));g=(np.minimum(d[1:],d[:-1])-s);print('one-frame flashes',[(round((i+1)/24,2),round(g[i],1)) for i in np.where(g>1.5)[0]]);print('jumps',[(round((i+1)/24,2),round(d[i],1)) for i in np.where(d>5)[0]])
