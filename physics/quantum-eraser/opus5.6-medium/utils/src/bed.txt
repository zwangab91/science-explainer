# ---- reverb, voice, mix ----
L=int(3.4*SR);ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.1)[:,None];ir=flt(flt(ir,5200),180,'high');ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,s0=sf.read('vo/af_heart.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N]
v=flt(v,75,'high');e=np.sqrt(sosfiltfilt(butter(2,12/(SR/2),output='sos'),v**2).clip(1e-9));thr=.07;gain=np.where(e>thr,(e/thr)**(-.4),1);v=v*gain;v/=np.abs(v).max();
pres=flt(v,[2500,6500],'band');v=v+.18*pres
sd=fftconvolve(v,ir[:int(1.2*SR),0]*np.exp(-np.arange(int(1.2*SR))/SR*3))[:N]
a=np.clip(sosfiltfilt(butter(1,2.0/(SR/2),output='sos'),(e>.012).astype(float)),0,1);duck=(1-.50*a)[:,None]
f_=np.clip((T-np.arange(N)/SR)/1.2,0,1)[:,None]
bed=((mus*1.15+wet*.62)*(1-.42*a)[:,None]+fx*(1-.45*a)[:,None])*.62
def rms(q): return 20*np.log10(np.sqrt((q[q!=0]**2).mean()))
print('voice',rms(v[a>.9]),'bed under voice',rms(bed[a>.9]),'bed alone',rms(bed[a<.1]))
mix=(bed*1.0+(v*1.0+sd*.035)[:,None])*f_
mix=np.tanh(mix*1.02)/1.02
sf.write('cache/mix.wav',mix.astype(np.float32),SR,subtype='FLOAT');sf.write('cache/bed.wav',bed.astype(np.float32),SR,subtype='FLOAT')
