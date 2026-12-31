# writes the list of rendered pieces in film order (the first four are the ones with the title)
from paths import WORK
from table import FR
with open(WORK+'list.txt','w') as o:
    for n,a,b in FR:
        for s in range(a,b,60): o.write(f"file '{'title' if s in (0,60,120,180) else 'seg3'}/{s:05d}.mp4'\n")
