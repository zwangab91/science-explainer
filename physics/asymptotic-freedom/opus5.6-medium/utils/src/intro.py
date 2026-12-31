import re
src=open('score.py').read();exec(src[:src.index('# chords:')])
I=3.2;n=int(I*SR)
x,_=sf.read('audio/final.wav')
N=int((I+7)*SR);dry=np.zeros((N,2));wet=np.zeros((N,2))
for m in(50,57,62,65,69):put(wet,0,pad(m,3.0,.25),.6)
put(dry,0,bass(38,3.0),.5)
exec(src[src.index('def noise'):src.index('def boom')]);exec(src[src.index('def boom'):src.index('def whoosh')]);put(dry,.35,boom(.8,4),.4)
exec(src[src.index('def piano'):src.index('def bass')])
for t,m in((.45,81),(.85,77),(1.25,74),(2.05,69)):put(wet,t,piano(m,.7),.8)
L=int(3.4*SR);tt=np.arange(L)/SR
ir=np.stack([lp(rng.standard_normal(L)*np.exp(-tt*2.0),5200) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
y=dry+wet*.75+np.stack([fftconvolve(wet[:,i],ir[:,i])[:N] for i in(0,1)],1)*.6
ref=np.sqrt((x[int(5.1*SR):int(5.5*SR)]**2).mean());y*=ref*1.15/np.sqrt((y[int(.6*SR):n]**2).mean())
y*=np.clip((N/SR-np.arange(N)/SR)/3.5,0,1)[:,None]**1.5
out=np.zeros((n+len(x),2));out[n:]+=x;out[:N]+=y
print('peak',abs(out[:N]).max(),'rms intro',20*np.log10(np.sqrt((out[:n]**2).mean())),'next pause',20*np.log10(ref))
out=np.clip(out,-.98,.98);sf.write('audio/final2.wav',out,SR,subtype='PCM_24')
