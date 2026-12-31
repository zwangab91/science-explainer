"""Checks the film's finished soundtrack, and what singing does to the song matcher.
usage: python3 -I sound_test.py PATH_TO_FILM_SRC FILM_SOUND.wav   (mono, 48 kHz, taken from the finished film with ffmpeg)
Uses recalculation.py's matcher (same folder) and, for one line, the film's own sung() from dsp.py."""
import sys, io, contextlib, importlib.util, os, numpy as np
src, film = sys.argv[1], sys.argv[2]
def load(p, name):
    s = importlib.util.spec_from_file_location(name, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
with contextlib.redirect_stdout(io.StringIO()): R = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'recalculation.py'), 'recalc')
from scipy.signal import resample_poly
x = R.wav(film); FS = 16000
def tones(a, b):
    y = x[int(a*48000):int(b*48000)]; n = len(y); w = np.hanning(n); S = abs(np.fft.rfft(y*w, 8*n)); f = np.fft.rfftfreq(8*n, 1/48000)
    v = np.array([S[abs(f-q) < 3].max() for q in R.f0]); return (v/v.max()).round(3)
print('sound of the notes, strengths of A, C#, E:'); 
for lab, a, b in (('one note', 31.9, 33.2), ('two notes', 37.2, 38.5), ('three notes', 40.1, 41.7), ('first note found', 128.6, 129.6), ('second', 131.1, 132.0), ('third', 132.6, 133.6)): print(f'  {lab} ({a} to {b} s):', tones(a, b))
print('matcher on the finished soundtrack, narration included:')
for a, b in ((4, 12), (8, 16), (14, 22)):
    y = resample_poly(x[a*48000:b*48000], 1, 3); r = R.look(y); print(f'  film {a} to {b} s: right song {r[5][1000]} in line at {r[7][0][0]*512/FS:.2f} s (expected {a+6.3:.2f}), best other {r[5][:1000].max()}')
print('singing:')
D = load(src+'/dsp.py', 'dsp'); z = D.sung(); r = R.look(z[6*FS:14*FS]); print('  the film\'s singer (other key, other tempo): right song', r[5][1000], 'best other', r[5][:1000].max())
A = [66,66,67,69,69,67,66,64,62,62,64,66]; mel = [(m,1) for m in A]+[(66,1.5),(64,.5),(64,2)]+[(m,1) for m in A]+[(64,1.5),(62,.5),(62,2)]+[(64,1),(64,1),(66,1),(62,1),(64,1),(66,.5),(67,.5),(66,1),(62,1),(64,1),(66,.5),(67,.5),(66,1),(64,1),(62,1),(64,1),(57,2)]
def singer(key, bpm, seed, jit=.03, cents=12):
    q = np.random.default_rng(seed); y = np.zeros(40*FS); t = 0.
    for m, l in mel:
        d = l*60/bpm; u = np.arange(int(d*FS))/FS; f = 440*2**((m+key-69+q.normal(0, cents/100))/12)*(1+.01*np.sin(2*np.pi*5.5*u)*np.clip(u/.25, 0, 1)); ph = 2*np.pi*np.cumsum(f)/FS
        v = sum(np.sin(h*ph)/h**1.1 for h in range(1, 11))*np.clip(u/.04, 0, 1)*np.clip((d-u)/.08, 0, 1); i = max(0, int((t+q.normal(0, jit))*FS)); y[i:i+len(v)] += v; t += d
    return y
for lab, k, bpm in (('same key and tempo as the record', 0, 112), ('same, one octave up', 12, 112), ('a little slower and lower', -2, 104)):
    o = [];
    for s in range(6): r = R.look(singer(k, bpm, s)[14*FS:22*FS]); o.append((int(r[5][1000]), int(r[5][:1000].max())))
    print(f'  my singer, {lab}: (right song, best other) in 6 tries', o)
b = R.hits; print('stray matches per wrong song: median', int(np.median(b[:1000])), 'of', len(R.h), 'pairs, largest', b[:1000].max())
