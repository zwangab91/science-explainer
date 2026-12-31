import subprocess,numpy as np
p=subprocess.run('ffmpeg -loglevel error -i final.mp4 -vf scale=160:90 -pix_fmt gray -f rawvideo -',shell=True,capture_output=True).stdout
a=np.frombuffer(p,'u1').reshape(-1,90,160).astype('f4');d=np.abs(a[1:]-a[:-1]).mean((1,2));print(len(a))
m=np.array([np.median(d[max(0,i-6):i+7]) for i in range(len(d))]);j=np.where(d>3*m+1.2)[0];print('jumps',[(round((i+1)/24,2),round(float(d[i]),1)) for i in j])
z=np.where(d<.002)[0];print('still frames',len(z),z[:5]/24)
# single-frame flashes
s=np.abs(a[2:]-a[:-2]).mean((1,2));f=np.where((d[:-1]>2)&(d[1:]>2)&(s<.4*np.minimum(d[:-1],d[1:])))[0];print('blips',f/24)
