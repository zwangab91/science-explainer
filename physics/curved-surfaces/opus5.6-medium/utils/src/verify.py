# Checks of the geometry shown on screen
import sys;sys.argv=['x']
from scenes import *
U,V=np.meshgrid(np.linspace(-3,3,241),np.linspace(-1.35,1.35,121),indexing='ij');du,dv=U[1,0]-U[0,0],V[0,1]-V[0,0]
def forms(th):
    p,n=assoc(U,V,th);a=np.gradient(p,du,axis=0,edge_order=2);b=np.gradient(p,dv,axis=1,edge_order=2);N=norm(np.cross(a,b));f=lambda x,y:(x*y).sum(-1);E,F_,G=f(a,a),f(a,b),f(b,b)
    na=np.gradient(N,du,axis=0,edge_order=2);nb=np.gradient(N,dv,axis=1,edge_order=2);e,ff,g=-f(a,na),-f(a,nb)/2-f(b,na)/2,-f(b,nb);K=(e*g-ff*ff)/(E*G-F_*F_)*.045**2;s=(slice(5,-5),)*2;return E[s],F_[s],G[s],K[s]
r0=forms(0.);print('bending surface: K against -1/cosh^4: max error %.1e'%abs(r0[3]+1/np.cosh(V[5:-5,5:-5])**4).max())
for th in(.5,1.,np.pi/2):r=forms(th);print(' angle %.2f: lengths change by at most %.1e, K by %.1e'%(th,max(abs(r[i]-r0[i]).max()/r0[0].max() for i in range(3)),abs(r[3]-r0[3]).max()))
uv=np.stack([np.linspace(TRI[0,0],TRI[1,0],4000),np.linspace(TRI[0,1],TRI[1,1],4000)],1);L=lambda k:np.linalg.norm(np.diff(roll(uv,k)[0],axis=0),axis=1).sum();print('triangle side on flat paper %.5f m, on the tube %.5f m'%(L(0),L(1/RT)),'angles',ANG,sum(ANG))
GM=1.32712e20;c=2.99792e8;Rs=6.957e8
for b in(1,1.75):d=2*GM/c**2/(b*Rs)*2*np.cos(np.pi/6);print('light triangle, sides passing %.2f Sun radii: extra angle %.2f arcsec = %.5f deg'%(b,3*np.degrees(d)*3600,3*np.degrees(d)))
print('straight distances: walk on the ball, each leg',np.degrees(np.arccos([VA@VB,VB@VC,VC@VA])))
la=np.radians(np.array([0,30,60]));print('equal-area map: area scale at 0, 30, 60 deg',(1/np.cos(la))*(2*np.cos(la)))
for n in'AB':z=np.load(HERE+'/../data/'+n+'.npz');print('slice',n,'tip lowest %.1f cm, final %.1f cm, largest stretch %.1f %%'%(z['X'][:,0,1].min()*100,z['X'][-1,0,1]*100,z['e'].max()*100))
