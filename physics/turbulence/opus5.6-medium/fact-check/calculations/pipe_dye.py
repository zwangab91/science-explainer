# Reads the dye clouds written by the film's pipe solver and measures how wide the dye thread is along the pipe.
# Usage: python pipe_dye.py FOLDER [FOLDER ...]   (folders sim/pipeslow and sim/pipe made by the film's sims.sh)
# A straight thread keeps the same small width all along; a broken-up one grows toward the full pipe.
# Dye spread evenly over a round pipe would have a spread of 0.354 pipe widths.
import numpy as np, gzip, sys, glob
def vol(f):
    b=gzip.open(f).read(); h=np.frombuffer(b[:12],'i4'); return (np.frombuffer(b[12:],'u1').reshape(h[2],h[1],h[0]).astype(float)/255)**2
for d in sys.argv[1:]:
    for f in sorted(glob.glob(d+'/*.gz'))[-3:]:
        v=vol(f); nz,ny,nx=v.shape; c=(ny-1)/2; z,y=np.mgrid[0:nz,0:ny]; r=[]
        D=nx/9.                                              # the pipe is 9 widths long
        for i in range(8):
            s=v[:,:,int(nx*i/8):int(nx*(i+1)/8)].sum(2); m=s.sum()
            if m==0: r.append((float('nan'),)*2); continue
            my,mz=(s*y).sum()/m,(s*z).sum()/m
            r.append((np.hypot(my-c,mz-c)/D, np.sqrt((s*((y-my)**2+(z-mz)**2)).sum()/m)/D))
        print(d.rstrip('/').split('/')[-1],f.split('/')[-1],'spread, eight pieces along the pipe:',' '.join(f'{b:.3f}' for a,b in r),'| centre off axis:',' '.join(f'{a:.3f}' for a,b in r))
