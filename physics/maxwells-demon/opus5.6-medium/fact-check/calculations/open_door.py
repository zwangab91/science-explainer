import numpy as np,sys
S=sys.argv[1].rstrip('/')+'/web/sim/';S0=3.2
for f in('open','open2'):
    a=np.fromfile(S+f+'.bin','<f4').reshape(-1,242);x=a[:,2::3];v2=a[:,4::3]**2;h=x>0
    T=lambda m:293.15*(v2*m).sum(1)/m.sum(1)/(2*S0*S0)-273.15
    L,R=T(~h),T(h);print(f,'secs',len(a)/60)
    for s in(46.2,48,50,52,54,56,58.2,58.6,62,66,69.9):
        if s*60<len(a):print('  %.1f L %.0f R %.0f'%(s,L[int(s*60)],R[int(s*60)]))
    q=slice(int(56*60),None);d=L-R;k=q.start+int(np.abs(d[q]).argmax());print('  after 56 s: widest gap at %.1f s: L %.0f R %.0f; sd L %.0f R %.0f'%(k/60,L[k],R[k],L[q].std(),R[q].std()))
