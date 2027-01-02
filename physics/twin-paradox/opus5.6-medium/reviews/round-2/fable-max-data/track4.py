import sys, json, numpy as np
from PIL import Image, ImageFilter
D='/tmp/tp2/full/f%05d.jpg'
def peak(s,x0,y0,r=5):
    yy,xx=np.unravel_index(np.argmax(s),s.shape)
    ya,yb=max(0,yy-r),min(s.shape[0],yy+r+1); xa,xb=max(0,xx-r),min(s.shape[1],xx+r+1)
    w=s[ya:yb,xa:xb]; w=np.clip(w-0.6*s[yy,xx],0,None)
    if w.sum()<=0: return (x0+xx,y0+yy,float(s[yy,xx]))
    Y,X=np.mgrid[ya:yb,xa:xb]
    return (x0+float((X*w).sum()/w.sum()), y0+float((Y*w).sum()/w.sum()), float(s[yy,xx]))
def scores(im,roi,blur):
    c=im.crop(roi).filter(ImageFilter.GaussianBlur(blur))
    a=np.asarray(c).astype(np.float32); R,G,B=a[...,0],a[...,1],a[...,2]
    flash=(R+G)/2-B + 0.25*(R+G+B)/3      # yellow glow, favour the bright head
    ball=B-2.5*np.clip(R-B,0,None)          # neutral / bluish white, punish yellow
    return flash,ball
def run(a,b):
    res=[]
    Lroi=(100,153,160,283); Rroi=(240,153,960,283)
    for i in range(a,b+1):
        im=Image.open(D%i).convert('RGB')
        fl,bl=scores(im,Lroi,2.5); lf=peak(fl,Lroi[0],Lroi[1]); lb=peak(bl,Lroi[0],Lroi[1])
        fr,br=scores(im,Rroi,2.5); rf=peak(fr,Rroi[0],Rroi[1]); rb=peak(br,Rroi[0],Rroi[1])
        res.append([i,*lf,*lb,*rf,*rb])
    return np.array(res)
if __name__=='__main__':
    a=run(7158,7500); np.save('/tmp/tp2/trk_race1.npy',a)
    print('frame | ship flash x y s | ship ball x y s | Ben flash x y s | Ben ball x y s')
    for r in a[::6]:
        print('%5d | %5.1f %5.1f %4.0f | %5.1f %5.1f %4.0f | %5.1f %5.1f %4.0f | %5.1f %5.1f %4.0f'%tuple(r))
