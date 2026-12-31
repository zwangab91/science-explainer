# Fact-check calculations for the film "light-speed". Needs numpy. Run: python3 calc.py
import numpy as np
c=299792458.;yr=3.15576e7;h=6.62607015e-34;kB=1.380649e-23
print("== light")
for B in(.24,.5,.6,.9,.95,.99,.993,.998,.999,.9992,.9996,.9997,1-1.25e-5,1-5e-7):
    g=1/np.sqrt((1-B)*(1+B));D=g*(1+B);print('b=%.7f g=%.2f Dfwd=%.1f  500nm-> %.2f nm  shrink %.3f  Tcmb %.0f  dust %.0f'%(B,g,D,500/D,1/D,2.72548*D,19.7*D))
def vec(ra,de):r,d=np.radians(ra*15),np.radians(de);return np.array([np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)])
F=vec(5.6,-1)
for n,ra,de in(('Dubhe',11.06,61.75),('Alkaid',13.79,49.3),('Megrez',12.257,57.03),('Antares',16.49,-26.43),('Shaula',17.56,-37.1)):
    th=np.degrees(np.arccos(vec(ra,de)@F));o=[np.degrees(2*np.arctan(np.tan(np.radians(th/2))*np.sqrt((1-B)/(1+B)))) for B in(.5,.9,.999)];print(n,'rest angle %.0f'%th,'at .5,.9,.999:',np.round(o,1))
print('city: apparent 45 deg at .9c = street angle',np.degrees(2*np.arctan(np.tan(np.radians(22.5))*np.sqrt(1.9/.1))),' first behind(90deg) appears at',np.degrees(np.arccos(.9)))
print('1000yr',[1000*np.sqrt(1-x*x) for x in(.9,.99)],1000*np.sqrt((5e-7)*(2-5e-7)))
# photometry
lam=np.arange(380,781,5)*1e-9;l=lam*1e9
gg=lambda x,m,a,b:np.exp(-.5*((x-m)/np.where(x<m,a,b))**2);V=.821*gg(l,568.8,46.9,40.5)+.286*gg(l,530.9,16.3,31.1);nu=c/lam
B_=lambda n,T:2*h*n**3/c**2/np.expm1(np.minimum(h*n/kB/T,600))
cd=lambda I:683*np.sum(I*c/lam**2*V*5e-9)
print('check BB 2045K',cd(B_(nu,2045)))
E0=2.54e-6;starE=E0*10**(.4*6.5) # integrated starlight V~-6.5
for g in(10,22.4,30,40,60,80,100,200,300,500,1000):
    b=np.sqrt(1-1/g**2);mu=np.linspace(-1,1,40001);mu=(mu[1:]+mu[:-1])/2;D=g*(1+b*mu);D=D[D>.02];w=1/len(mu)
    T=5800;s=0
    idx=np.linspace(0,len(D)-1,400).astype(int);f=np.array([cd(B_(nu,T*d))/cd(B_(nu,T))/d**2 for d in D[idx]]);s=starE*f.mean()
    ebv=.1;dust=np.array([cd(d**3*(ebv/1.49e4)*(nu/d/353e9)**1.62*B_(nu/d,19.7))/d**2 for d in D[idx]]).mean()*4*np.pi
    cm=np.array([cd(B_(nu,2.72548*d))/d**2 for d in D[idx]]).mean()*4*np.pi
    m=lambda E:-2.5*np.log10(E/E0+1e-99);print('g=%5.0f v=%.5f%% mag stars %.1f dust %.1f cmb %.1f'%(g,100*b,m(s),m(dust),m(cm)))
