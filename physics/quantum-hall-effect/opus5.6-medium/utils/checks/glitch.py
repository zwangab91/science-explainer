import sys,subprocess,numpy as np
p=subprocess.run('ffmpeg -v error -threads 2 -i "'+sys.argv[1]+'" -vf scale=160:90 -pix_fmt gray -f rawvideo -',shell=True,capture_output=True).stdout
a=np.frombuffer(p,np.uint8).reshape(-1,90,160).astype('f4');print(len(a))
# one-frame flashes: differs from both neighbours while neighbours agree
m=a[1:-1];s=(np.minimum(abs(m-a[:-2]),abs(m-a[2:]))*(abs(a[2:]-a[:-2])<6)).max((1,2))
d=abs(a[1:]-a[:-1]).mean((1,2));i=np.argsort(-s)[:6]+1;print('flash',[(round(k/24,2),float(s[k-1])) for k in i]);i=np.argsort(-d)[:6];print('jump',[(round(k/24,2),round(float(d[k]),1)) for k in i])
r=0;b=[]
for k,x in enumerate(d):
    r=r+1 if x<.01 else 0
    if r==24:b.append(k/24)
print('frozen 1s',b)
