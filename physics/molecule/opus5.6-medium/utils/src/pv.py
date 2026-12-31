import sys; sys.path.insert(0,'src'); import film,zoom,comp,time; from PIL import Image; import numpy as np
film.W,film.H,film.NS=960,540,2; zoom.W,zoom.H=960,540; frame=comp.frame
def go(items,out='out/t.png',cols=2):
    ims=[]
    for f,t in items:
        s=time.time(); a=getattr(comp,f)(t); a=np.asarray(a); a=(np.clip(a,0,1)*255).astype(np.uint8) if a.dtype!=np.uint8 else a; ims.append(Image.fromarray(a).resize((800,450))); print(f,t,round(time.time()-s,2))
    r=(len(ims)+cols-1)//cols; b=Image.new('RGB',(800*cols,450*r)); [b.paste(x,(800*(i%cols),450*(i//cols))) for i,x in enumerate(ims)]; b.save(out)
if __name__=='__main__': go([(a.split('@')[0],float(a.split('@')[1])) for a in sys.argv[1:]])
