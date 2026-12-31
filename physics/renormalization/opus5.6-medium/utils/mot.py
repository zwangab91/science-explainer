import subprocess,sys,numpy as np
for k in sys.argv[1:]:
    b=subprocess.run(['ffmpeg','-loglevel','error','-i',f'seg/{int(k):03d}.mp4','-vf','fps=2,scale=320:180:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(b,'u1').reshape(-1,180,320).astype(float);print(k,'motion',np.abs(np.diff(a,axis=0)).mean((1,2)).round(1).tolist(),'mean',a.mean((1,2)).round().astype(int).tolist())
