import os as _os;_ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# star list for the sky at a real place and time, blackbody colours, Milky Way glow from star counts
import numpy as np,csv,math
from scipy import ndimage as nd
l=np.arange(380,781,5.);G=lambda x,m,a,b:np.exp(-.5*((x-m)*np.where(x<m,a,b))**2)
X=.362*G(l,442,.0624,.0374)+1.056*G(l,599.8,.0264,.0323)-.065*G(l,501.1,.049,.0382)
Y=.821*G(l,568.8,.0213,.0247)+.286*G(l,530.9,.0613,.0322);Z=1.217*G(l,437,.0845,.0278)+.681*G(l,459,.0385,.0725)
T=np.exp(np.linspace(np.log(400),np.log(4e4),1024))[:,None];B=1/(l/550)**5/np.expm1(1.4388e7/(l*T));xyz=np.stack([(B*c).sum(1) for c in(X,Y,Z)],1);xyz/=xyz[:,1:2]
M=np.array([[3.2406,-1.5372,-.4986],[-.9689,1.8758,.0415],[.0557,-.2040,1.0570]]);rgb=np.maximum(xyz@M.T,0);np.savez(_ROOT+'/a/bb.npz',T=T[:,0],rgb=rgb)
# sky: latitude 46 N, camera looks to azimuth az (from N through E); local sidereal time LST
lat=math.radians(46);LST=math.radians(9.0*15);AZ=math.radians(252)
S=[]
for r in csv.DictReader(open(_ROOT+'/a/hyg_hygdata_v41.csv')):
    if r['proper']=='Sol':continue
    m=float(r['mag'])
    if m>9.5:continue
    ra=float(r['rarad']);de=float(r['decrad']);H=LST-ra
    up=math.sin(de)*math.sin(lat)+math.cos(de)*math.cos(lat)*math.cos(H);n=math.sin(de)*math.cos(lat)-math.cos(de)*math.sin(lat)*math.cos(H);e=-math.cos(de)*math.sin(H)
    fwd=n*math.cos(AZ)+e*math.sin(AZ);rt=e*math.cos(AZ)-n*math.sin(AZ)
    try:bv=float(r['ci'])
    except:bv=.6
    bv=min(max(bv,-.3),1.9);Tt=4600*(1/(.92*bv+1.7)+1/(.92*bv+.62));S.append((rt,fwd,up,m,Tt))
S=np.array(S);np.save(_ROOT+'/a/stars.npy',S);print(len(S),(S[:,2]>0).sum())
# galactic direction basis in the same local frame, for the Milky Way glow
def loc(ra,de):
    H=LST-ra;up=math.sin(de)*math.sin(lat)+math.cos(de)*math.cos(lat)*math.cos(H);n=math.sin(de)*math.cos(lat)-math.cos(de)*math.sin(lat)*math.cos(H);e=-math.cos(de)*math.sin(H);return np.array([e*math.cos(AZ)-n*math.sin(AZ),n*math.cos(AZ)+e*math.sin(AZ),up])
P=loc(math.radians(192.859),math.radians(27.128));C=loc(math.radians(266.405),math.radians(-28.936));np.savez(_ROOT+'/a/gal.npz',P=P,C=C,Q=np.cross(P,C));print(P,C)
