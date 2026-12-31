# every number in the film, worked out from first principles, plus a plain random simulation
import numpy as np
def ppv(p,se,sp):return p*se/(p*se+(1-p)*(1-sp))
p=.001;a=ppv(p,.99,.99)
print('10,000 people: sick',1e4*p,'found',1e4*p*.99,'healthy',1e4*(1-p),'false alarms',1e4*(1-p)*.01)
print('after one positive %.4f = 1 in %.2f; rounded picture 10/110 = %.4f; times higher %.1f'%(a,1/a,10/110,a/p))
n=p*.01/(p*.01+(1-p)*.99);print('after a negative 1 in %.0f'%(1/n))
b=ppv(a,.99,.99);print('after two positives %.4f; 10/11 = %.4f; sick again %.2f healthy again %.2f'%(b,10/11,9.9*.99,99.9*.01))
c=ppv(.1,.99,.99);print('prior 1 in 10: %.4f; per 10,000: %.0f sick found, %.0f healthy flagged, 990/1080 = %.4f'%(c,990,90,990/1080))
print('1978 puzzle (perfect sensitivity, 5%% false alarms): %.4f'%ppv(.001,1,.95))
print('mammograms: called back 116 per 1000, cancers 5.1 per 1000 -> %.3f (paper PPV1 4.4%%)'%(5.1/116))
L=lambda q:np.log10(q/(1-q));print('odds steps',L(a)-L(p),L(b)-L(a),L(c)-L(.1),'log10(99)',np.log10(99))
r=np.random.default_rng(1);N=4_000_000;s=r.random(N)<p;t=np.where(s,r.random(N)<.99,r.random(N)<.01);t2=np.where(s,r.random(N)<.99,r.random(N)<.01)
print('simulated 4 million: P(sick|+)=%.4f  P(sick|++)=%.4f  positives per 10,000 = %.1f'%(s[t].mean(),s[t&t2].mean(),t.mean()*1e4))
