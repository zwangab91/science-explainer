import sys;from eng import *;import film
ts=[eval(a,dict(Q=q,B=film.B,D=DUR)) for a in sys.argv[2:]];n=len(ts);c=3;W_=Image.new('RGB',(960*c,540*((n+c-1)//c)))
for i,t in enumerate(ts): film.frame(t);W_.paste(Image.fromarray(read()).resize((960,540),3),(i%c*960,i//c*540));
W_.resize((W_.width*2//3,W_.height*2//3),3).save(sys.argv[1])
