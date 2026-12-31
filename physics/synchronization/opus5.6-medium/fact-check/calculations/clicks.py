"""Do the clicks in the finished film come at the ticks of the simulation, and do they gather into one beat?
usage: python3 -I clicks.py PATH SOUND.wav   (PATH = the film's src folder; SOUND = first 40 s of the finished film, mono, 16 kHz)"""
import sys, json, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
P, W = sys.argv[1:3]; fs, a = wavfile.read(W); a = a/32768.; e = np.abs(sosfiltfilt(butter(4, 3000/(fs/2), 'high', output='sos'), a)); n = fs//200; e = e[:len(e)//n*n].reshape(-1, n).max(1)   # 5 ms steps
t = np.arange(len(e))/200; T = np.sort(np.concatenate(json.load(open(P+'/web/sim/a.json')))); 
for lo, hi in ((1, 5), (6, 10), (15, 19), (20, 24), (26, 28), (32, 33.8)):
    k = T[(T-4 > lo) & (T-4 < hi)]-4; h = np.histogram(k, np.arange(lo, hi, .005))[0]; s = e[int(lo*200):int(lo*200)+len(h)]; c = [np.corrcoef(np.roll(np.convolve(h, np.exp(-np.arange(8)/3))[:len(h)], q), s)[0, 1] for q in range(-20, 21)]
    f = np.fft.rfft(s-s.mean()); fr = np.fft.rfftfreq(len(s), .005); b = np.abs(f[(fr > 3) & (fr < 3.8)]).max()/np.sqrt((np.abs(f[1:])**2).sum()); print(f'film {lo} to {hi} s: match with simulated ticks {max(c):.2f} at shift {5*(int(np.argmax(c))-20)} ms; share of the sound in one common beat {b:.2f}')
