import sys,numpy as np
from PIL import Image
# mont.py out w name[+name..] ...
o=[];w=int(sys.argv[2])
for s in sys.argv[3:]:
    a=sum(np.load(f'a/{n.split("*")[0]}.npy').astype('f4')*(float(n.split("*")[1]) if '*' in n else 1) for n in s.split('+'));a*=.9
    a=np.clip((a*(2.51*a+.03))/(a*(2.43*a+.59)+.14),0,1)**(1/2.2);im=Image.fromarray((a*255).astype('u1'));o.append(im.resize((w,int(w*im.height/im.width))))
c=max(1,1920//w);h=o[0].height;R=Image.new('RGB',(w*min(c,len(o)),h*-(-len(o)//c)))
for i,m in enumerate(o):R.paste(m,(i%c*w,i//c*h))
R.save(sys.argv[1],quality=90)
