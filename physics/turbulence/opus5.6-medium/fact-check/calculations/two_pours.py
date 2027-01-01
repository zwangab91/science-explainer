# Compares the milk clouds of the film's two pours, 0.22 mm apart, and draws them for comparison with the film at 2:26 to 2:28.
# Usage: python two_pours.py FOLDER1 FOLDER2 OUTPUT_PICTURE FRAME [FRAME ...]   (folders sim/pour and sim/pour2; 288 frames a second)
# Needs numpy and pillow. Milk fraction differences: 0 = same cloud, 1 = no overlap at all.
import numpy as np, gzip, sys
from PIL import Image
def vol(f):
    b=gzip.open(f).read(); h=np.frombuffer(b[:12],'i4'); return (np.frombuffer(b[12:],'u1').reshape(h[2],h[1],h[0]).astype(float)/255)**2
a,b,out=sys.argv[1:4]; rows=[]
for n in map(int,sys.argv[4:]):
    p,q=(vol(f'{d}/{n:04d}.gz') for d in(a,b))
    nz=p.shape[0]; z=np.arange(nz)
    dep=lambda v:1-(v.sum((1,2))*z).sum()/v.sum()/nz
    print(f'frame {n} ({n/288:.2f} s): share of milk in different places {np.abs(p-q).sum()/(p+q).sum():.2f}; milk in pour 2 / pour 1 {q.sum()/p.sum():.3f}; mean depth {dep(p):.3f} and {dep(q):.3f} of the tea')
    rows.append(np.hstack([1-np.exp(-v.sum(1)[::-1]*.25) for v in(p,q)]))
Image.fromarray((np.vstack(rows)*255).astype('u1')).save(out)
