# Compares the pitches in the finished sound with the piano-key glow in the film: venv/bin/python checks/check-tones.py
import numpy as np,soundfile as sf
w,s=sf.read('audio/mix-before-limiter.flac');w=w.mean(1)
for tc,sg in((73.65,.5),(84.85,.06),(86.75,.004),(89.35,.0003)):
    h=5*sg+.002;x=w[int((tc-h)*s):int((tc+h)*s)];F=np.abs(np.fft.rfft(x,2**19))**2;f=np.fft.rfftfreq(2**19,1/s);m=(f<4000);p=F[m]/F[m].sum();f=f[m]
    keys=440*2.**((np.arange(45,94)-69)/12);k=np.interp(keys,f,F[m]/F[m].max());sf_=1/(4*np.pi*sg);S=lambda f:(np.exp(-(f-440)**2/4/sf_**2)+np.exp(-(f+440)**2/4/sf_**2))**2;th=S(keys)/S(np.arange(1.,4000)).max()
    mu=(p*f).sum();print(sg,'pitch sd',round(np.sqrt((p*(f-mu)**2).sum()),2),'theory',round(1/(4*np.pi*sg),2),'keys lit >10%: sound',(k>.1).sum(),'shown',(th>.1).sum(),'max diff',round(abs(k-th).max(),3))
sx=30;print('screen product const',30*330,'= sx*sp')
