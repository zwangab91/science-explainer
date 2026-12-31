import sys;from eng import *;import film
T=[float(x) for x in sys.argv[2:]];S=Image.new('RGB',(960*2,540*(-(-len(T)//2))))
for k,t in enumerate(T): film.frame(t);S.paste(Image.fromarray(read()).resize((960,540),Image.LANCZOS),((k%2)*960,(k//2)*540))
S.save(sys.argv[1],quality=88)
