import sys;from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor as P
a,b=int(sys.argv[1]),int(sys.argv[2]);I=list(range(a,b,36))
def g(i):
    m=Image.open(f'/root/w/film/fr/{i:06d}.jpg');m.draft('RGB',(480,270));return m.resize((384,216))
for p in range(0,len(I),45):
    J=I[p:p+45];S=Image.new('RGB',(1920,1944));d=ImageDraw.Draw(S)
    for k,m in enumerate(P(4).map(g,J)):S.paste(m,(k%5*384,k//5*216));d.text((k%5*384+4,k//5*216+3),f'{J[k]/24:.1f}',fill=(255,255,0))
    S.save(f'/root/w/film/{sys.argv[3]}{p//45}.jpg',quality=88)
