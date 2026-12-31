"""Checks the calculated stripes. Run from the main folder: venv/bin/python checks/check-stripes.py (after STEP=simulate)"""
import numpy as np

X=(np.arange(1024)+.5)/80-6.4;Z=(np.arange(976)+.5)/80-2;iz=int(10.4*80);m=abs(X)<4.8;L=lambda a:np.load(f'src/cache/st_{a:.3f}.npy')
S={a:L(a) for a in(0.,.1,.2,.3,.4,.5,.7)};I={a:abs(S[a][iz])**2 for a in S};pk=I[0.].max()
print('independent run at .7 vs symmetry image of .3: max diff/peak',abs(I[.7]-I[.3][::-1])[m].max()/pk)
print('run .5 mirror symmetric: ',abs(I[.5]-I[.5][::-1])[m].max()/pk)
for a in(.6,.8,.9,1.): I[a]=I[round(1-a,1)][::-1]
x=0
for a in sorted(I):
    s=abs(X-x-.04)<.2;j=np.argmax(np.where(s,I[a],0));x=X[j];p=I[a]/I[a][m].sum();print(f'{a:.1f} followed stripe x={x:+.3f} centroid {(X*p)[m].sum():+.4f} width {np.sqrt((X**2*p)[m].sum()):.3f} total {I[a][m].sum()/I[0.][m].sum():.4f}')
