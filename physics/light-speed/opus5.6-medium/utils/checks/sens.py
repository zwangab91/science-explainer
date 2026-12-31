import os;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys;sys.path.insert(0,ROOT+'/src')
from phys import *
import healpy as hp
ns=64;m=hp.nside2npix(ns);v=np.array(hp.pix2vec(ns,np.arange(m))).T
G=np.array([[-.0548755604,-.8734370902,-.4838350155],[.4941094279,-.4448296300,.7469822445],[-.8676661490,-.1980763734,.4559837762]])
lon,lat=np.arctan2(v[:,1],v[:,0]),np.arcsin(v[:,2]);e=np.zeros(m)
for nm,s in(('ngp',1),('sgp',-1)):
    d=fits.getdata(ROOT+f'/dl/sfd/{nm}.fits');k=(lat*s)>=0;r=2048*np.sqrt(1-s*np.sin(lat[k]));e[k]=d[np.clip(np.rint(-s*r*np.sin(lon[k])+2047.5),0,4095).astype(int),np.clip(np.rint(r*np.cos(lon[k])+2047.5),0,4095).astype(int)]
ra,de=5.6*np.pi/12,np.radians(-1.);cw=v@(G@np.array([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)]));dO=4*np.pi/m
def mags(g,T):
    b1=1/(g*g*(1+np.sqrt(1-1/g**2)));D=dop(cw,b1,g)[:,None];sr=dO/D[:,0]**2;f=lambda L:-2.5*np.log10((L*sr).sum()/2.54e-6)
    return f(cdm2(D**3*I_dust(nu/D,e[:,None],T))),f(cdm2(Bnu(nu,2.72548*D)))
gs=np.geomspace(25,1200,60)
for T in(17.,19.7,22.):
    a=np.array([mags(g,T) for g in gs]);x=lambda c:(lambda g:'g=%.0f v=%.5f%%'%(g,100*np.sqrt(1-1/g**2)))(gs[np.argmax(c)])
    print(T,'dust>stars(-6.6)',x(a[:,0]<-6.6),'| dust>full Moon(-12.7)',x(a[:,0]<-12.7),'| CMB>dust',x(a[:,1]<a[:,0]),'| peak dust',a[:,0].min().round(1))
