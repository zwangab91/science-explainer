import sys, json, numpy as np
from PIL import Image, ImageFilter
D='/tmp/tp2/full/f%05d.jpg'
def blob(im, roi, blur=5.0):
    x0,y0,x1,y1=roi
    c=im.crop(roi).convert('L').filter(ImageFilter.GaussianBlur(blur))
    s=np.asarray(c).astype(np.float32)
    yy,xx=np.unravel_index(np.argmax(s),s.shape); r=6
    ya,yb=max(0,yy-r),min(s.shape[0],yy+r+1); xa,xb=max(0,xx-r),min(s.shape[1],xx+r+1)
    w=s[ya:yb,xa:xb]; w=np.clip(w-0.7*s[yy,xx],0,None)
    Y,X=np.mgrid[ya:yb,xa:xb]
    return (x0+float((X*w).sum()/w.sum()), y0+float((Y*w).sum()/w.sum()), float(s[yy,xx]))
def run(a,b,rois,blur=5.0):
    res=[]
    for i in range(a,b+1):
        im=Image.open(D%i).convert('RGB'); row=[i]
        for roi in rois: row+=list(blob(im,tuple(roi),blur))
        res.append(row)
    return np.array(res)
if __name__=='__main__':
    a=run(3430,3800,[[95,216,160,388],[250,216,640,388]])
    np.save('/tmp/tp2/trk_giant1.npy',a)
    print('frame   Ly    Ls |   Rx    Ry   Rs')
    for r in a[::5]:
        print('%5d %5.1f %4.0f | %5.1f %5.1f %4.0f'%(r[0],r[2],r[3],r[4],r[5],r[6]))
    b=run(4940,5060,[[95,216,160,388]])
    np.save('/tmp/tp2/trk_giant2.npy',b)
    print('second solo climb')
    for r in b[::4]:
        print('%5d %5.1f %4.0f'%(r[0],r[2],r[3]))
