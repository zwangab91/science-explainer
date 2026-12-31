import numpy as np
X=(np.arange(1024)+.5)/80-6.4;iz=int((8.4+2)*80);A=np.arange(0,1.01,.1)
I=np.array([(abs(np.load(f'cache/st_{a:.3f}.npy')[iz])**2) for a in A]);m=abs(X)<4.8
print('return to start at one flux quantum: max |I(1)-I(0)|/peak',abs(I[10]-I[0])[m].max()/I[0].max())
F=lambda i:(I[:10]*np.exp(2j*np.pi*A[:10])[:,None]).mean(0)
c1=F(0);print('left-right: fit I=a+b cos(phase-2pi alpha): residual/peak',abs(I[:10]-(I[:10].mean(0)+2*np.real(c1*np.exp(-2j*np.pi*A[:10])[:,None])))[:,m].max()/I[0].max())
for i,a in enumerate(A):
    p=I[i]/I[i][m].sum();q=X>-.35+.72*a
    lo=.72*a-.36;s=(X>lo)&(X<lo+.75);pk=X[s][np.argmax(I[i][s])];print(f'{a:.1f} brightest stripe near centre x={pk:+.3f}  centroid of whole patch {(X*p)[m].sum():+.4f}  total {I[i][m].sum()/I[0][m].sum():.4f}')
i0=I[0];pks=[X[j] for j in range(1,1023) if i0[j]>i0[j-1] and i0[j]>i0[j+1] and m[j] and i0[j]>.05*i0.max()];print('stripes at',np.round(pks,2));print('two-path estimate of spacing',.2*8.4/2.4)
print('width of patch',np.sqrt((X**2*I[0])[m].sum()/I[0][m].sum()),np.sqrt((X**2*I[5])[m].sum()/I[5][m].sum()))
print('inside shield |psi|max',0.)
