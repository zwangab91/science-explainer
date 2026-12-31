import sys;sys.path.insert(0,'/home/user/hr/src')
import numpy as np,soundfile as sf,re
from scipy import signal as sg
src=open('/home/user/ref/bh/src/audio.py').read();i=src.index('SR=48000');j=src.index('Dm=[38')
from tl import *
exec(src[i:j]);TF_=TF
Dm=[38,50,57,62,65];Bb=[34,46,53,62,65];F=[41,48,53,60,65];C_=[36,48,55,60,64];Gm=[31,43,55,58,62];D5=[26,38,45,50];Am=[33,45,57,60,64];Dma=[38,50,57,62,66]
def swell(d,lo,hi,p=3):return noise(d,lo,hi)*(np.linspace(0,1,int(d*SR))**p)[:,None]
section(0,TB,[D5,Dm,Gm,Dm],700,1.35,1.5,3);put(mu,0,noise(TB,30,140)*env(int(TB*SR),2,3)[:,None],.16)
put(fx,TT+.15,boom(5.5,58,28),.8)
for k,m in enumerate((62,69,74,77)):put(mu,TT+.3+k*.17,pluck(m+12,3),.45,.4*(-1)**k)
# still lake: water + thin chords
w=noise(TI-TB,250,1500);t=np.arange(len(w))/SR;f=np.interp(t+TB,[TB,S['b3']+2,S['b3']+7,TC+2,TC+5,TF,TF+.6,TF3,TF3+.6,TG,TH_-.4,TH_+.4],[.05,.12,.4,.5,1,.8,0,0,.5,.8,.8,0]);w*=((1+.35*np.sin(2*np.pi*.17*t)+.25*np.sin(2*np.pi*.41*t+1))*f)[:,None];put(fx,TB,w,.075)
section(TB,TC+1,[Bb,F,Gm,Dm],650,.95);arp(S['b3'],TC,[F,Gm,Dm],.14,72)
put(fx,S['c1']+.2,boom(6,48,22),.9);put(fx,S['c1']-1.2,swell(2.2,150,1200),.05)
r_=noise(TF-TC-1,40,260);put(fx,TC+1.2,r_*env(len(r_),4,3)[:,None],.16)
section(TC+1,TD,[Dm,Bb,Gm,Am],800,1.15);arp(TC+4,TD-.5,[Dm,Bb,Gm,Am],.24)
def lt(t,m,g=.35,d=2.6):put(fx,t,pluck(m,d,.4),g)
for q in(1.,1.9,2.8,3.9,4.9):lt(S['c3']+q,81,.24)
lt(S['c4']+.4,74);[lt(S['c4']+5.6+k*.12,69-k*3,.28) for k in range(5)]
section(TD,S['d3'],[[38,45,50],Dm],600,1.1);put(fx,S['d2']+.1,boom(4,70,34),.45);put(fx,S['d2']-.9,swell(1.2,300,2600),.05)
section(S['d3']-.3,TF,[Bb,F,C_,Dm],1100,1.35);arp(S['d3'],TF-.6,[Bb,F,C_,Dm],.33)
lt(S['d4']+1.8,86,.35);lt(S['d4']+1.95,89,.3)
section(TF,TF3,[Gm,Dm],560,.95)
for k in range(9):lt(S['f1']+1.6+k*.72,90+(k*5)%7,.13,1.2)
section(TF3,TG,[Bb],700,1.2);put(fx,TF3+.2,boom(6,40,24),.6);section(TG,TH_,[Gm,Bb,F],900,1.15);arp(TG+1,TH_-.5,[Gm,Bb,F],.27)
section(TH_,TH2,[D5],420,1.35,1,1.5);section(TH2,TH3,[[33,45,52,57,60],Gm],520,1.1);section(TH3,TI,[[26,38,45]],380,1.3)
for k in range(22):lt(S['h3']+4.6+k*.1,62+(k%4)*3+(k//8)*2,.12,1.)
section(TI,S['i3'],[Dm,Gm],650,1.1);arp(TI+.5,S['i3'],[Dm,Gm],.22,84);section(S['i3']-.3,S['i4'],[Bb],900,1.25);section(S['i4']-.2,S['i5']+1,[C_],1300,1.35);section(S['i5']+.5,TFL,[Am,Dm],1700,1.45,1,.01)
b=S['i3']
while b<TFL-.3:
    x=(b-S['i3'])/(TFL-S['i3']);put(fx,b,boom(.9,72,40)*.8,.16+.22*x);arpn=[62,65,69,74,77,81][int(b*7)%6]+12*(x>.5);lt(b+.05,arpn,.10+.16*x,1.);b+=.95-.68*x**.8
put(fx,TFL-3.4,swell(3.4,120,5000,4),.22)
t=np.arange(int(3.4*SR))/SR;put(fx,TFL-3.4,np.sin(2*np.pi*np.cumsum(110*2**(t/3.4*2.6))/SR)*(t/3.4)**4,.10)
put(fx,TFL,boom(8,80,24),1.7);fl=noise(5,60,3500);put(fx,TFL,fl*np.exp(-np.arange(len(fl))/SR*1.7)[:,None],.32)
section(TFL+1.2,TJ+1,[[38,57,62]],420,.8,2,2)
section(TJ,TJ2,[F,C_],700,1.0);section(TJ2,TK,[Dm,Bb,Gm],780,1.05);arp(TJ2+1,S['j3']+2.4,[Dm,Bb],.2)
h=noise(TK-S['j3']-2.6,500,2800);put(fx,S['j3']+3.0,h[:int((TK-S['j3']-3.2)*SR)]*env(int((TK-S['j3']-3.2)*SR),1.2,.8)[:,None],.030)
section(TK,S['k3']-.3,[Bb,F,C_,Dm],950,1.25);arp(TK2,S['k3'],[Bb,F,C_,Dm],.3);w=noise(END-TK,250,1500);put(fx,TK,w*env(len(w),2,4)[:,None],.045)
section(S['k3']-.4,END,[Gm,C_,Dma],1050,1.35,1.2,3.2);put(fx,S['k3']+3.75,boom(4.5,60,30),.6)
for k,m in enumerate((62,66,69,74,78)):put(mu,S['k3']+3.8+k*.16,pluck(m+12,3.4),.42,.4*(-1)**k)
ir=rng.normal(0,1,(int(3.2*SR),2))*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None];ir=lp(hp(ir,200),4200);ir/=np.sqrt((ir**2).sum(0))
dry=mu+fx;wet=np.stack([sg.fftconvolve(dry[:,c],ir[:,c])[:N] for c in(0,1)],1);bed=dry*.8+wet*.38
rms=lambda x:np.sqrt((x**2).mean());ev=lambda x,f:np.sqrt(sg.sosfiltfilt(sg.butter(1,f,fs=SR,output='sos'),x**2).clip(1e-12))
vo=np.zeros(N)
for k,s in S.items():
    a,r=sf.read(VO+k+'.wav');a=sg.resample_poly(a,2,1);a=a/np.sqrt((a[np.abs(a)>.01]**2).mean())*.1;q=int(s*SR);vo[q:q+len(a)]+=a[:N-q]
vo=hp(vo,75);vo=vo+.18*lp(vo,190)+.10*hp(vo,5000);e=ev(vo,18);vo*=np.where(e>.06,(e/.06)**-.5,1);on=ev(vo,18)>.012;vo*=.11/rms(vo[on]);vo=np.tanh(vo*1.6)/1.6
vr=np.stack([sg.fftconvolve(vo,ir[:,c]*np.exp(-np.arange(len(ir))/SR*3))[:N] for c in(0,1)],1)
act=sg.sosfiltfilt(sg.butter(1,1.2,fs=SR,output='sos'),on.astype(float)).clip(0,1);g=ev(bed.mean(1),.4);bed*=np.where(g>.09,(g/.09)**-.45,1)[:,None]
bed*=.050/rms(bed);bd=bed*(1-.5*act)[:,None];print('voice dB',20*np.log10(rms(vo[on])),'bed under',20*np.log10(rms(bd[on])),'mid bed',20*np.log10(rms(hp(bd,250)[on])))
mx=(bd+vo[:,None]+vr*.045)*1.4
from scipy.ndimage import maximum_filter1d,uniform_filter1d
a=np.abs(mx).max(1);w=int(.004*SR);g=np.minimum(1,.80/uniform_filter1d(maximum_filter1d(a,2*w+1),w).clip(1e-6));mx=np.clip(mx*g[:,None],-.84,.84);n=int(1.4*SR);mx[-n:]*=np.linspace(1,0,n)[:,None]
sf.write('/home/user/hr/out/mix.wav',mx,SR,subtype='PCM_24')
