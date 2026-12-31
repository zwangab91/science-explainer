import sys;from eng import *;import film
i0,n=int(sys.argv[1]),int(sys.argv[2]);w=384;S=Image.new('RGB',(w*5,216*5));st=float(sys.argv[3]) if len(sys.argv)>3 else 1.7
for k in range(25):
    t=(i0+k)*st
    if t>DUR:break
    film.frame(t);S.paste(Image.fromarray(read()).resize((w,216),Image.LANCZOS),((k%5)*w,(k//5)*216))
S.save(f'/tmp/sh{i0}.jpg',quality=88)
