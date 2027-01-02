import numpy as np, sys
sys.path.insert(0,'WORK_FOLDER')
from track4 import run
b=run(7512,7830); np.save('/tmp/tp2/trk_race2.npy',b)
def fit(a,c,f0,f1):
    m=(a[:,0]>=f0)&(a[:,0]<=f1); p=np.polyfit(a[m,0],a[m,c],1); return p[0]
# second run: columns: 0 frame, 1 lfx,2 lfy,3 s, 4 lbx,5 lby,6 s, 7 rfx,8 rfy,9 s, 10 rbx,11 rby,12 s
print('second run (restart f7512)')
for r in b[::12][:8]:
    print('%5d | %5.1f %5.1f | %5.1f %5.1f | %5.1f %5.1f | %5.1f %5.1f'%(r[0],r[1],r[2],r[4],r[5],r[7],r[8],r[10],r[11]))
s_lf=fit(b,2,7522,7562); s_lb=fit(b,5,7522,7680); s_rfx=fit(b,7,7522,7600); s_rfy=fit(b,8,7522,7600); s_rbx=fit(b,10,7522,7780); s_rby=fit(b,11,7522,7780)
print('ship light vy %.3f px/f ; ship ball vy %.3f (ratio %.3f)'%(s_lf,s_lb,s_lb/s_lf))
print('Ben light vx %.3f vy %.3f speed %.3f (ratio to ship light %.3f) ; vy/ship light %.3f ; vx/ship light %.3f'%(s_rfx,s_rfy,(s_rfx**2+s_rfy**2)**.5,(s_rfx**2+s_rfy**2)**.5/abs(s_lf),abs(s_rfy/s_lf),abs(s_rfx/s_lf)))
print('Ben ball vx %.3f vy %.3f ; vy ratio to ship ball %.3f'%(s_rbx,s_rby,s_rby/s_lb))
c=run(7836,7990); np.save('/tmp/tp2/trk_race3.npy',c)
print('third run (faster ball)')
for r in c[::5]:
    print('%5d | %5.1f %5.1f | %5.1f %5.1f | %5.1f %5.1f | %5.1f %5.1f'%(r[0],r[1],r[2],r[4],r[5],r[7],r[8],r[10],r[11]))
