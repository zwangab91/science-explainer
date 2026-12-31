import gas,time,numpy as np
from PIL import Image
t=time.time();R=[]
for inc in(17,70,88):
    a=gas.render(300,inc);print(inc,a.max(),'ring',np.percentile(a,99),'centre',a[540,960],'far',a[540,100],round(time.time()-t,2));R.append(a)
def f(a,e=.35):
    c=np.stack([a*1.,a*.36,a*.075],-1)*e;x=c*.9;return np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)
Image.fromarray((np.vstack([f(a,.45*3/np.percentile(a,97))[60:1020,300:1620] for a in R])**(1/2.2)*255).astype('u1')).resize((880,1920)).save('/tmp/g.png')
