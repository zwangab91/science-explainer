import sys,cv2,numpy as np,OpenEXR
def rd(p):
    c=OpenEXR.File(p).channels();k=list(c)[0]
    if k in('RGB','RGBA'): return c[k].pixels.astype('f4')
    return np.stack([c[x].pixels for x in 'RGBA' if x in c],-1).astype('f4')
def tm(x,e=1.):
    x=np.maximum(x[...,:3]*e*.9,0);return (np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)**(1/2.2)*255).astype('u1')[...,::-1]
if __name__=='__main__':
    for a in sys.argv[2:]: cv2.imwrite(a[:-3]+'jpg',tm(rd(a),float(sys.argv[1])))
