import numpy as np,sys
a=np.fromfile(sys.argv[1].rstrip('/')+'/web/sim/sort.bin','<f4').reshape(-1,242)
for s in np.arange(41,47,.75):
    r=a[int(s*60)];x=r[2::3];v=r[4::3];md=np.median(v);h=x>0
    print(s,'fast half right %.2f slow half left %.2f'%((x[v>md]>0).mean(),(x[v<=md]<0).mean()),'L %.0f R %.0f'%tuple(293.15*(v[m]**2).mean()/(2*3.2**2)-273.15 for m in(~h,h)))
