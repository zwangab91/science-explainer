# Blender pictures (o/*.exr, 16-bit float) -> arrays the film reads (np/*.npy). Run in src/plates/.
import glob,os,numpy as np
from view import rd
os.makedirs('np',exist_ok=True)
for f in sorted(glob.glob('o/*.exr')): np.save('np/'+os.path.basename(f)[:-4]+'.npy',np.clip(rd(f),0,60).astype('f2'))
