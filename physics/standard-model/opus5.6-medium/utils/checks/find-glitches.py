# one-frame glitch detector: frame differs from both neighbours while neighbours agree
import subprocess,numpy as np,sys
p=subprocess.run(f'ffmpeg -v error -i "{sys.argv[1]}" -vf scale=160:90 -pix_fmt gray -f rawvideo -',shell=True,capture_output=True).stdout
f=np.frombuffer(p,np.uint8).reshape(-1,90,160).astype(float);d=lambda a,b:np.abs(a-b).mean((1,2))
a,b,c=d(f[1:-1],f[:-2]),d(f[1:-1],f[2:]),d(f[:-2],f[2:]);s=np.minimum(a,b)-c
print(len(f));[print(i+1,round((i+1)/24,2),round(s[i],2)) for i in np.argsort(-s)[:10]]
