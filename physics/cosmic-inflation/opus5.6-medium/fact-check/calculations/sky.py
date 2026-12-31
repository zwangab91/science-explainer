# Which place on Earth has the film's star field overhead? (film frame: y is up)
import numpy as np, math
M=np.array([[-0.0548755604,-0.8734370902,-0.4838350155],[0.4941094279,-0.4448296300,0.7469822445],[-0.8676661490,-0.1980763734,0.4559837762]])
def rot(ax,a):
    a=math.radians(a);c,s=math.cos(a),math.sin(a)
    return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
G=rot('y',42)@rot('x',14)@rot('z',58)@np.array([[0,-1,0],[0,0,1],[-1,0,0]],float)
F=G@M
print('film frame determinant',round(np.linalg.det(F),6))
z=F.T@np.array([0,1,0]); print('zenith declination = latitude of the place: %.1f deg'%math.degrees(math.asin(z[2])))
gc=G@np.array([1,0,0]); print('galactic centre altitude in film %.1f deg'%math.degrees(math.asin(gc[1])))
sp=F@np.array([0,0,-1]); print('south celestial pole altitude in film %.1f deg (must be 90 at the South Pole)'%math.degrees(math.asin(sp[1])))
print('galactic centre altitude at the South Pole %.1f deg'%(-math.degrees(math.asin((M.T@np.array([1,0,0]))[2]))))
gn=G@np.array([0,0,1]); print('angle between Milky Way plane and horizon: film %.0f deg, South Pole %.0f deg'%(math.degrees(math.acos(abs(gn[1]))),math.degrees(math.acos(abs((M.T@np.array([0,0,1]))[2])))))
