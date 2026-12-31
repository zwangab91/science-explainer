"""Numbers and colours used in the film, from Planck's law."""
import numpy as np,json
h,c,k=6.62607015e-34,2.99792458e8,1.380649e-23;sig=5.670374e-8
def trap(y,x):return float(np.trapezoid(y,x))
B=lambda l,T:2*h*c*c/l**5/np.expm1(h*c/(l*k*T))          # W/m2/sr/m
RJ=lambda l,T:2*c*k*T/l**4
def M(f,T,a,b):l=np.geomspace(a,b,20001);return np.pi*trap(f(l,T),l)
print('Tea 338 K old rule: visible(400-700) %.2e  200-700 %.2e W/m2'%(M(RJ,338,4e-7,7e-7),M(RJ,338,2e-7,7e-7)))
print('Table 294 K old rule visible %.2e; body 306 K %.2e'%(M(RJ,294,4e-7,7e-7),M(RJ,306,4e-7,7e-7)))
print('Sun 5772 K: visible %.2e, total %.2e'%(M(B,5772,4e-7,7e-7),sig*5772**4))
print('Tea 338 K Planck: total %.0f, visible %.1e W/m2'%(sig*338**4,M(B,338,4e-7,7e-7)))
for T in(798,1100,1500,3000,5772):print(T,'K visible share %.2e'%(M(B,T,4e-7,7e-7)/(sig*T**4)),'UV(<400) %.1e'%(M(B,T,1e-7,4e-7)/(sig*T**4)),'red700/uv350 step in kT %.1f %.1f'%(h*c/7e-7/k/T,h*c/3.5e-7/k/T))
# CIE 1931 (Wyman, Sloan, Shirley 2013 multi-lobe fit)
g=lambda x,m,a,b:np.exp(-.5*((x-m)*np.where(x<m,a,b))**2)
def cmf(n):return np.array([1.056*g(n,599.8,.0264,.0323)+.362*g(n,442,.0624,.0374)-.065*g(n,501.1,.049,.0382),.821*g(n,568.8,.0213,.0247)+.286*g(n,530.9,.0613,.0322),1.217*g(n,437,.0845,.0278)+.681*g(n,459,.0385,.0725)])
X2R=np.array([[3.2406,-1.5372,-.4986],[-.9689,1.8758,.0415],[.0557,-.2040,1.0570]])
n=np.arange(380,781.);C=cmf(n)
def rgb(s):  # spectrum -> linear sRGB and luminance; desaturate out-of-gamut toward gray of same Y
    x=C@s;r=X2R@x;Y=x[1];m=r.min()
    if m<0:r=Y+(r-Y)*Y/(Y-m)
    return r/Y,Y
Ts=np.arange(500,40001,50);out=[]
for T in Ts:
    r,Y=rgb(B(n*1e-9,T));out.append([*np.round(r,4).tolist(),float(np.log10(Y*683*1e-9))])
r,_=rgb(n**-4.)
spec=[]
for l in range(380,781,5):
    s=np.exp(-.5*((n-l)/6)**2);x=C@s;q=X2R@x;q=q-min(0,q.min());spec.append(np.round(q,4).tolist())
json.dump(dict(T0=500,dT=50,bb=out,rj=r.tolist(),spec=spec),open('web/bb.json','w'))
for T in(800,1100,1500,2000,3500,5772,12100):i=int((T-500)/50);print(T,np.round(out[i],3))
print('old-rule colour',np.round(r,3))
# Rubens & Kurlbaum 51.2 um
T=np.array([85,193,293,523,773,1023,1273,1523,1773]);o=np.array([-20.6,-11.8,0,31,64.5,98.1,132,164.5,196.8]);x=h*c/51.2e-6/k
pl=1/np.expm1(x/T)-1/np.expm1(x/293);a=(pl@o)/(pl@pl);print('RK residuals vs Planck %',np.round(o-a*pl,1),'scale',a)
wi=np.exp(-x/T)-np.exp(-x/293);print('Wien scaled 194/inf',np.round(wi*194/(1-np.exp(-x/293)),1))
# marbles check: metropolis on a ladder
rg=np.random.default_rng(0)
for xx in(.3,.9,1.26,3.6):
    s=np.zeros(4000,int);acc=0;K=0
    for it in range(4000):
        up=rg.random(4000)<.5;hh=rg.exponential(1,4000);s=np.where(up,np.where(hh>=xx,s+1,s),np.maximum(s-1,0))
        if it>1500:acc+=s.mean();K+=1
    print('x',xx,'sim mean',round(acc/K,4),'Planck',round(1/np.expm1(xx),4))
