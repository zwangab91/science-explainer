# every number in the film, recomputed
hb=6.582119569e-22;c=2.99792458e8;mp=938.27208943
print('X(2370) combined 2359 MeV ->',2359/mp,'protons;  2395 (2024 fit) ->',2395/mp)
print('predictions 2.3-3.0 GeV ->',2300/mp,3000/mp,'; 2395(14) ->',2395/mp,'; 2.56 ->',2560/mp)
for G in(141,170,214): print('width',G,'MeV: lifetime',hb/G,'s, light goes',hb/G*c*1e15,'fm; proton width 2 x 0.841 =',1.682,'fm')
s=dict(p=1189.37,z=1192.642,m=1197.449);print('Sigma pairs',2*s['p'],2*s['z'],2*s['m'],'MeV')
print('shine ratios',3.57/.11,3.37/.11)
print('lattice box',24*.0931,'fm =',24*.0931/1.682,'proton widths')
import numpy as np,json
d=np.array(json.load(open('../data/dots.json')));d=d[abs(d[:,0]-131.55)>.05] # drop the legend's sample point
m=2+(d[:,0]-80.87)/(163.92-80.87);n=(521.15-d[:,1])/(521.15-435.44)*120
k=np.rint(n);print('bins',len(m),'step',np.diff(m).mean(),'largest distance from a whole number',abs(n-k).max(),'total',k.sum());print(dict(zip(np.round(m,4).tolist(),k.astype(int).tolist())))
json.dump(dict(m=np.round(m,4).tolist(),n=k.astype(int).tolist()),open('../data/bes3_kketa.json','w'))
