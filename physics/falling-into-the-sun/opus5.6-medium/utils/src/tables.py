# lookup tables from Model S: opacity and temperature against height; black-body colour against temperature
import numpy as np
d=np.load('model.npz');R=695989.4677
def height():
    h=(d['r']-1)*R;H=np.linspace(-8000,600,4096);lk=np.log(1/(d['l']/1e5));lT=np.log(d['T'])
    k=np.interp(H,h,lk);t=np.interp(H,h,lT);top=h[-1];m=H>top;k[m]=lk[-1]-(H[m]-top)/70.;return H,k,t,top
def bb(T):
    w=np.arange(380,781,5)*1e-9;wn=w*1e9;gs=lambda x,m,a,b:np.exp(-.5*((x-m)*np.where(x<m,a,b))**2)
    X=1.056*gs(wn,599.8,.0264,.0323)+.362*gs(wn,442,.0624,.0374)-.065*gs(wn,501.1,.049,.0382);Y=.821*gs(wn,568.8,.0213,.0247)+.286*gs(wn,530.9,.0613,.0322);Z=1.217*gs(wn,437,.0845,.0278)+.681*gs(wn,459,.0385,.0725)
    B=1/(w**5*np.expm1(1.43878e-2/(w*np.asarray(T,float)[...,None])));M=np.array([[3.2406,-1.5372,-.4986],[-.9689,1.8758,.0415],[.0557,-.2040,1.0570]])
    return np.stack([(B*z).sum(-1) for z in(X,Y,Z)],-1)@M.T
REF=bb(np.array(5772.))/np.array([1.,.965,.90]) # eye adapted to sunlight: the disc reads as white
def col(T): return np.maximum(bb(T)/REF,0)
lum=lambda T:(col(T)*[.2126,.7152,.0722]).sum(-1)
at=lambda x,n:np.interp(x,d['r'],d[n])
if __name__=='__main__':
    H,k,t,top=height();print('top',top,np.exp(t[-1]));print(col(np.array([4400,5772,8000,2e4,1e6,1.5e7])))
