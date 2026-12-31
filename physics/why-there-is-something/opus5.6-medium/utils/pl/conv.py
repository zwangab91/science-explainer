import sys,glob,os,numpy as np;sys.path.insert(0,'/home/user/film/pl')
from view import rd
os.makedirs('pl/np',exist_ok=True)
def put(src,n):
    o=f'pl/np/{n}.npy'
    if os.path.exists(src) and (not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(src)): np.save(o,np.clip(rd(src),0,60).astype('f2'));print(n)
for f in glob.glob('pl/o/b_*.exr')+glob.glob('pl/o/f_*.exr')+glob.glob('pl/o/bal_*.exr'): put(f,os.path.basename(f)[:-4])
for a,b,c in(('person','p1','person'),('grains','g1','grains'),('field','x1','field')): put(f'pl/o/{a}.exr' if os.path.exists(f'pl/o/{a}.exr') else f'pl/o/{b}.exr',c)
