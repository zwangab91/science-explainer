import numpy as np,sys
D=np.load('sim/liquid.npy',mmap_mode='r'); F=int(sys.argv[1]); z=D[:F:10,:,0,2]  # nm
z=np.unwrap(z,period=10.,axis=0); mid=5.0; dz=z-mid; hist=[]
esc=np.where(np.abs(dz).max(0)>3.3)[0]
for i in esc:
    a=np.abs(dz[:,i]); f=np.argmax(a>3.3); b=f
    while b>0 and a[b]>2.45: b-=1
    print(i,'side',np.sign(dz[f,i]),'escape frame',f*10,'left surface',b*10,'max depth before',a[:f].min().round(2),'at',a[:f].argmin()*10,'z trace',a[max(0,b-300):f+60:40].round(1), 'end',a[-1].round(1))
prof=np.histogram(np.abs(dz[-1]),np.arange(0,4,.2))[0]; print(prof)
