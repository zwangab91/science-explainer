import subprocess,sys,numpy as np
for f in sys.argv[1:]:
    b=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-vf','scale=320:180,format=gray','-f','rawvideo','-'],capture_output=True).stdout;a=np.frombuffer(b,'u1').reshape(-1,180,320).astype('f4')
    d=np.abs(np.diff(a,axis=0)).mean((1,2));m=np.array([np.median(d[max(0,i-6):i+7]) for i in range(len(d))]);k=np.where(d>4*m+.8)[0];print(f,len(a),'max',d.max().round(2),'mean lum',a.mean().round(1),'jumps',[(int(i+1),float(d[i].round(2))) for i in k])
