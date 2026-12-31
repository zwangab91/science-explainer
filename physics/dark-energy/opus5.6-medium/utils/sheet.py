import sys,subprocess
from PIL import Image
ts=[float(x) for x in sys.argv[2:]];ps=[subprocess.Popen(['python3','still.py']+[str(x) for x in ts[i::4]]) for i in range(4) if ts[i::4]];[p.wait() for p in ps]
n=3;w,h=800,450;S=Image.new('RGB',(n*w,-(-len(ts)//n)*h))
for i,t in enumerate(ts):S.paste(Image.open(f'st/{t:06.1f}.jpg').resize((w,h)),(i%n*w,i//n*h))
S.save(sys.argv[1])
