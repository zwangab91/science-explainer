import numpy as np
D=np.load('sim/gas.npy',mmap_mode='r');k=np.array([2]*30+[0]*525);F=int(__import__('sys').argv[1])
w=np.where(k==2)[0]
for i in w:
    x=np.asarray(D[:F,i,0],float); s=6; v=(x[s:]-x[:-s])/(s*.05)   # nm/ps
    d=np.linalg.norm(v[12:]-v[:-12],axis=1); hits=[];f=0
    while f<len(d):
        if d[f]>.12:
            j=f+int(np.argmax(d[f:f+20]));hits.append((j+9,round(d[j],2)));f=j+20
        else: f+=1
    h=[0]+[a for a,_ in hits]+[F]
    for a,b in zip(hits,[0]+[q for q,_ in hits]):
        if a[0]-b>1300: print('water',i,'flight',b,'->',a[0],'dv',a[1],'speed',np.linalg.norm(v[a[0]-40]).round(2),'after',np.linalg.norm(v[min(a[0]+20,len(v)-1)]).round(2),'cos',(v[a[0]-30]@v[min(a[0]+25,len(v)-1)]/np.linalg.norm(v[a[0]-30])/np.linalg.norm(v[min(a[0]+25,len(v)-1)])).round(2),'next',min([q for q in h if q>a[0]]))
