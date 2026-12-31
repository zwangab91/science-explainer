# Pitch of the soundtrack while the 716 Hz pulsar plays. First make the input (from 3:30, 16 s):
#   ffmpeg -ss 210 -t 16 -i FILM.mp4 -ac 1 -ar 16000 -f f32le aud.f32
import sys, numpy as np
a=np.fromfile(sys.argv[1],np.float32);sr=16000;N=8192
for i in range(0,len(a)-N,4000):
    s=np.abs(np.fft.rfft(a[i:i+N]*np.hanning(N)));f=np.fft.rfftfreq(N,1/sr);b=(f>690)&(f<745);k=np.where(b)[0][s[b].argmax()];n=np.median(s[(f>600)&(f<900)])
    if s[k]/n>500: print('%.2f s  %.1f Hz  %.0f times the noise'%(210+(i+N/2)/sr,f[k],s[k]/n))
