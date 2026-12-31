import subprocess,numpy as np
p=subprocess.Popen('ffmpeg -v error -f concat -safe 0 -i out/list.txt -vf scale=160:90 -pix_fmt gray -f rawvideo -'.split(),stdout=subprocess.PIPE); q=None;d=[];m=[]
while True:
    b=p.stdout.read(14400)
    if len(b)<14400: break
    a=np.frombuffer(b,np.uint8).astype(float); m.append(a.mean()); d.append(0 if q is None else abs(a-q).mean()); q=a
d=np.array(d); print(len(d),len(d)/24)
for i in range(3,len(d)-3):
    r=np.median(np.r_[d[max(0,i-6):i],d[i+1:i+7]])
    if d[i]>4 and d[i]>2.2*r+1: print(round(i/24,2),round(d[i],1),round(r,1))
fz=[i for i in range(1,len(d)) if d[i]<.02 and m[i]>5]; print('frozen',[round(i/24,2) for i in fz][:20])
