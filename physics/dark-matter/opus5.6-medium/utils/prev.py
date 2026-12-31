import sys;from eng import *;import film
i0=int(sys.argv[1]);import os;os.makedirs('pv',exist_ok=True)
for n in range(i0,int(DUR/.8)+1,3): film.frame(n*.8);Image.fromarray(read()).resize((480,270),1).save(f'pv/full/{n:03d}.png')
