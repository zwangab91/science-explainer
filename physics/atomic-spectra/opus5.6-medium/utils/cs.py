import subprocess,sys,numpy as np
from PIL import Image
o=[]
for a in sys.argv[2:]:
    t=float(a);k=int(t//8);b=subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{t-k*8:.3f}','-i',f'seg/{k:03d}.mp4','-frames:v','1','-vf','scale=640:360','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
    o.append(np.frombuffer(b,'u1').reshape(360,640,3))
while len(o)%3:o.append(o[0]*0)
Image.fromarray(np.concatenate([np.concatenate(o[i:i+3],1) for i in range(0,len(o),3)])).save(sys.argv[1])
