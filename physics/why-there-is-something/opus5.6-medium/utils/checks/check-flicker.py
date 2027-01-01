import subprocess,numpy as np,sys
for f in sys.argv[1:]:
    b=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-vf','scale=96:54,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(b,'u1').reshape(-1,54,96).astype(float);d=a[2:]-2*a[1:-1]+a[:-2];m=np.abs(d).mean((1,2));i=np.argsort(-m)[:3];print(f,a.shape[0],[(int(x)+1,round(float(m[x]),1)) for x in i])
