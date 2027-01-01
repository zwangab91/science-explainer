# writes kern.inc: one D3Q19 recursive-regularized collision (Hermite moments to 3rd order), as flat code
import itertools,re,numpy as np
C=[c for c in itertools.product((-1,0,1),repeat=3) if sum(map(abs,c))<=2]
C.sort(key=lambda c:(sum(map(abs,c)),c)); W=[{0:1/3,1:1/18,2:1/36}[sum(map(abs,c))] for c in C]
C_=np.array(C,float);w=np.array(W);x,y,z=C_.T;s=1/3
B={'1':x*0+1,'jx':x,'jy':y,'jz':z,'pxx':x*x-s,'pyy':y*y-s,'pzz':z*z-s,'pxy':x*y,'pxz':x*z,'pyz':y*z}
H=lambda a,b:(a*a-s)*b
T={'t1':H(x,y)+H(z,y),'t2':H(z,x)+H(y,x),'t3':H(y,z)+H(x,z),'t4':H(x,y)-H(z,y),'t5':H(z,x)-H(y,x),'t6':H(y,z)-H(x,z)}
o=[]
o.append('static const int CX[19]={%s},CY[19]={%s},CZ[19]={%s};'%tuple(','.join(str(int(v)) for v in a) for a in(x,y,z)))
o.append('static const int OPP[19]={%s};'%','.join(str(C.index(tuple(-v for v in c))) for c in C))
o.append('static const int MIRZ[19]={%s};'%','.join(str(C.index((c[0],c[1],-c[2]))) for c in C))
o.append('static const float WT[19]={%s};'%','.join('%.9gf'%v for v in w))
def lin(v,p): return '+'.join(('%.9gf*%s%d'%(a,p,i) if a!=1 else '%s%d'%(p,i)) for i,a in enumerate(v) if abs(a)>1e-12).replace('+-','-')
o.append('#define MOMENTS \\\n'+' \\\n'.join(['float r=%s;'%lin(B['1'],'f')]+['float %s=%s;'%(k,lin(B[k],'f')) for k in list(B)[1:]]))
def nrm(h): return (w*h*h).sum()
def rhs(i):
    t=['r'] 
    for k in('jx','jy','jz'): t.append((B[k][i]/nrm(B[k]),k+'n'))
    # second order: H2:a2/(2cs4)
    for k in('pxx','pyy','pzz'): t.append((4.5*B[k][i],k.replace('p','a')))
    for k in('pxy','pxz','pyz'): t.append((9*B[k][i],k.replace('p','a')))
    for k in T: t.append((T[k][i]/nrm(T[k]),k))
    return '%.9gf*(r'%w[i]+''.join('%+.9gf*%s'%a for a in t[1:] if abs(a[0])>1e-12)+')'
o.append('#define OUTPUTS \\\n'+' \\\n'.join('float g%d=%s;'%(i,rhs(i)) for i in range(19)))
# checks: orthogonality of the third-order basis to everything kept
for k in T:
    for b in B: assert abs((w*T[k]*B[b]).sum())<1e-12,(k,b)
    for q in T: assert k==q or abs((w*T[k]*T[q]).sum())<1e-12,(k,q)
open('kern.inc','w').write(re.sub(r'(?<![\w.])(\d+)f\b',r'\1.0f','\n'.join(o))+'\n')
