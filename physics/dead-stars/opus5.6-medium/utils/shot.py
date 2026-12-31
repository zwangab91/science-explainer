import sys,time
from eng import *;import film
ts=[]
for a in sys.argv[2:]:
    if ':' in a: n,o=a.split(':');st=[s for s,f in film.SC_ if f.__name__=='s_'+n][0];ts.append(st+float(o))
    else: ts.append(float(a))
im=[]
for t in ts:
    q0=time.time();film.frame(t);im.append(Image.fromarray(read()).resize((960,540),3));print(f'{t:.2f} {time.time()-q0:.2f}s')
n=len(im);S=Image.new('RGB',(1920,540*((n+1)//2)))
for i,m in enumerate(im): S.paste(m,(i%2*960,i//2*540))
S.save(sys.argv[1],quality=88)
