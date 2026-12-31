import os,sys;os.environ.setdefault('Q','0.375')
sys.path.insert(0,'/root/bh/src')
from film import *
from multiprocessing import Pool
import time
out=sys.argv[1];ts=[eval(x) for x in sys.argv[2:]]
def f(t):
    try:
        a=frame_at(t)
    except Exception as e:
        import traceback;traceback.print_exc();a=black()
    c=Cv(a);c.text(20,60,f'{t:.1f}',50,(120,255,120),1,500,'l');return c.out()
if __name__=='__main__':
    if any(T4<=t<Td8 or t>T8 for t in ts):tab()
    with Pool(4) as p:o=p.map(f,ts,1)
    n=3;o+= [black()]*(-len(o)%n);Image.fromarray(np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)])).resize((1920,-(-len(ts)//n)*360)).save(out,quality=86)
