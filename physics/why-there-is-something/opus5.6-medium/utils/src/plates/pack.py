# Stores the pictures of np/*.npy without loss as FFV1 video (the 16 bits of every half-float number, as if they were integers), or gets them back.
#   pack.py pack      np/*.npy -> *.mkv
#   pack.py unpack    *.mkv -> np/*.npy
import numpy as np,subprocess,sys,os
G={'boxes-base':(1280,720,['b_%02d'%i for i in range(1,24)]),'boxes-flash':(960,540,['f_%02d'%i for i in range(25)]),'balance':(1280,720,['bal_%02d'%i for i in range(24)]),
   'large':(1920,1080,['b_00','b_full','person','field']),'grains':(2400,1350,['grains'])}
os.makedirs('np',exist_ok=True)
for g,(w,h,ns) in G.items():
    if sys.argv[1]=='pack':
        raw=b''.join(np.load(f'np/{n}.npy').view('u2')[...,[1,2,0]].transpose(2,0,1).tobytes() for n in ns)
        subprocess.run(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','gbrp16le','-s',f'{w}x{h}','-r','1','-i','-','-c:v','ffv1','-level','3','-coder','1','-g','1','-slices','4','-slicecrc','1','-context','0',g+'.mkv'],input=raw,check=True)
    else:
        raw=subprocess.run(['ffmpeg','-v','error','-i',g+'.mkv','-f','rawvideo','-pix_fmt','gbrp16le','-'],capture_output=True,check=True).stdout
        a=np.frombuffer(raw,'u2').reshape(len(ns),3,h,w)[:,[2,0,1]].transpose(0,2,3,1)
        for n,x in zip(ns,a): np.save(f'np/{n}.npy',np.ascontiguousarray(x).view('f2'))
