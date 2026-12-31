import sys
from eng import *;import film
a,b,d,o=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
T=np.arange(a,b,d);n=len(T);S=Image.new('RGB',(1920,270*((n+3)//4)))
for i,t in enumerate(T): film.frame(t);S.paste(Image.fromarray(read()).resize((478,269),3),(i%4*480,i//4*270))
S.save(o,quality=85)
