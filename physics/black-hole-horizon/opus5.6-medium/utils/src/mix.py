import sys;sys.path.insert(0,'/root/bh/src')
import numpy as np,soundfile as sf
from scipy import signal as sg
from tl import *
SR=48000;bed=np.load('/root/bh/out/bed.npy').astype(float);ir=np.load('/root/bh/out/ir.npy');N=len(bed);cut=int(T7*SR)
def lp(x,f,o=2):return sg.sosfilt(sg.butter(o,f,fs=SR,output='sos'),x,axis=0)
def hp(x,f,o=2):return sg.sosfilt(sg.butter(o,f,'high',fs=SR,output='sos'),x,axis=0)
rms=lambda x:np.sqrt((x**2).mean())
def envl(x,f):return np.sqrt(sg.sosfiltfilt(sg.butter(1,f,fs=SR,output='sos'),x**2).clip(1e-12))
vo=np.zeros(N)
for k,s in S.items():
    a,r=sf.read(VO+k+'.wav');a=sg.resample_poly(a,2,1);a=a/np.sqrt((a[np.abs(a)>.01]**2).mean())*.1
    j=int(s*SR);vo[j:j+len(a)]+=a[:N-j]
vo=hp(vo,75);vo=vo+.18*lp(vo,190)+.10*hp(vo,5000)
e=envl(vo,18);vo*=np.where(e>.06,(e/.06)**-.5,1)
e=envl(vo,18);on=e>.012;vo*=.11/rms(vo[on]);vo=np.tanh(vo*1.6)/1.6
vr=np.stack([sg.fftconvolve(vo,ir[:,c]*np.exp(-np.arange(len(ir))/SR*3))[:N] for c in(0,1)],1);vr[cut:int(S['g0']*SR)]=0
act=sg.sosfiltfilt(sg.butter(1,1.2,fs=SR,output='sos'),on.astype(float)).clip(0,1)
bed*=.052/rms(bed);duck=1-.5*act;bd=bed*duck[:,None]
print('voice',20*np.log10(rms(vo[on])),'bed under voice',20*np.log10(rms(bd[on])),'mid-band bed',20*np.log10(rms(hp(bd,250)[on])),'mid voice',20*np.log10(rms(hp(vo,250)[on])))
mix=bd+vo[:,None]+vr*.045
mix*=float(sys.argv[1]) if len(sys.argv)>1 else 1.6
a=np.abs(mix).max(1);w=int(.004*SR);from scipy.ndimage import maximum_filter1d,uniform_filter1d
g=np.minimum(1,.84/uniform_filter1d(maximum_filter1d(a,2*w+1),w).clip(1e-6));mix=np.clip(mix*g[:,None],-.86,.86)
sf.write('/root/bh/out/mix.wav',mix,SR,subtype='PCM_24')
