import numpy as np,json,os
from PIL import Image
M={}
for n in('sand','phone','end','chipm','chipw'):
    p=f'pl/{n}_z.png'
    if not os.path.exists(p):continue
    import subprocess;w,h=Image.open(p).size;a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-pix_fmt','rgb48le','-f','rawvideo','-'],capture_output=True).stdout,np.uint16).reshape(h,w,3)[...,0]/65535;a=np.where(a<1e-3,a.max(),a);print(n,a.min(),a.max(),len(np.unique(a)))
    z0=np.percentile(a[a>0],.2);d=np.clip(z0/np.maximum(a,1e-4),0,1);np.save(f'pl/{n}_d.npy',d) if 0 else None
    # 16 bits split over two channels would break filtering, so dither the 8-bit picture lightly instead
    q=d*255+np.random.default_rng(1).uniform(-.5,.5,d.shape);Image.fromarray(np.clip(np.round(q),0,255).astype(np.uint8)).save(f'pl/{n}_v.png');M[n]=z0
json.dump(M,open('pl/z0.json','w'))
