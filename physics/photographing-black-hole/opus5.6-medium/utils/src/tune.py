import gas,numpy as np,cv2,ctypes as C,sys
def meas(I,half):  # ring diameter after blurring to 15 uas, 1M=3.8uas ; and depth
    s=I.shape[0];p=s/(2*half*3.8);B=cv2.GaussianBlur(I,(0,0),15/2.355*p);c=(s-1)/2;best=None
    from scipy.ndimage import map_coordinates
    th=np.linspace(0,6.283,90);r=np.linspace(5,45,100)
    for cy in range(-8,9,2):
        for cx in range(-8,9,2):
            P=map_coordinates(B,[c+(cy+np.outer(r,np.sin(th)))*p,c+(cx+np.outer(r,np.cos(th)))*p],order=1);q=r[P.argmax(0)];k=q.std()/q.mean()
            if best is None or k<best[0]: best=(k,2*q.mean(),B[int(c+cy*p),int(c+cx*p)]/P.max(0).mean(),P.max(0).max()/P.max(0).min())
    return [round(float(x),2) for x in best]
for pw,rin in((5,3.6),(6,3.8),(6.5,4.2),(7,4.2)):
    gas._l.flow(*map(C.c_double,(.95,.92,.86,pw,rin)));M=np.mean([gas.render(t,163,18,roll=-90,W=540,H=540,q=2) for t in(0,60,120,180)],0)
    print(pw,rin,'scatter,diam,centre,bright/dim',meas(M,18))
