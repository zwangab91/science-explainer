# lossless storage of the skin plates: python pack_plates.py pack 0 1 .. | python pack_plates.py unpack
# A plate is 7 grey 16-bit pictures (red, green, blue, coverage under the warm light; red, green, blue under the cool light), the raw bits of half floats.
import numpy as np,subprocess,sys,glob,os
SH=(2,1080,1920,4);D='../plates/'
if sys.argv[1]=='pack':
    for i in map(int,sys.argv[2:]):
        a=np.load(f'cache/plate{i:02d}.npy');u=a.view('u2');assert a.shape==SH and a.dtype=='f2' and np.array_equal(u[0,...,3],u[1,...,3])
        p=np.stack([u[0,...,k] for k in range(4)]+[u[1,...,k] for k in range(3)])
        subprocess.run(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','gray16le','-s','1920x1080','-i','-','-c:v','ffv1','-level','3','-coder','1','-context','1','-slices','4',f'{D}plate{i:02d}.mkv'],input=p.tobytes(),check=True)
else:
    for f in sorted(glob.glob(D+'plate*.mkv')):
        o='cache/'+os.path.basename(f)[:-4]+'.npy'
        if os.path.exists(o): continue
        b=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','gray16le','-'],stdout=subprocess.PIPE,check=True).stdout
        p=np.frombuffer(b,'<u2').reshape(7,1080,1920);u=np.empty(SH,'u2')
        for k in range(3): u[0,...,k]=p[k];u[1,...,k]=p[4+k]
        u[...,3]=p[3];np.save(o,u.view('f2'))
