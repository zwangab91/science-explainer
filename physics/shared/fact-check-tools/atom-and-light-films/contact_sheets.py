import sys
from PIL import Image
from concurrent.futures import ProcessPoolExecutor as P
import glob
def go(n):
    fs=sorted(glob.glob(f'f/{n}/*.jpg'))[::2]
    for k in range(0,len(fs),9):
        im=Image.new('RGB',(1920,1080))
        for i,f in enumerate(fs[k:k+9]): im.paste(Image.open(f).resize((640,360),Image.LANCZOS),((i%3)*640,(i//3)*360))
        im.save(f'sh/{n}_{k//9+1}.jpg',quality=85)
    return n,len(fs)
with P(4) as p: print(list(p.map(go,sys.argv[1:])))
