"""Recalculates the numbers in the Fourier transform film with code written for this check.
usage: python3 -I recalculation.py PATH_TO_FILM_SRC   (the folder that holds data/ and dsp.py)
Reads only data files (song, cafe, song index, photo); dsp.py is not imported."""
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
from scipy.ndimage import maximum_filter
from scipy.fft import dctn, idctn
D = sys.argv[1] + '/data/'; TAU = 2*np.pi
def wav(p):
    a = wavfile.read(p)[1]; return a.astype(float)/(32768. if a.dtype == np.int16 else 1.)
print('== 1. winding: how far the balance point moves')
f0 = 440*2**(np.array([0, 4, 7])/12); amp = np.array([1, .6, .8]); print('notes', f0.round(2), 'shares %', (100*amp/amp.sum()).round(1))
T = .07; t = np.linspace(-T/2, T/2, 20001); win = .5+.5*np.cos(TAU*t/T)
bal = lambda g, f: abs(np.trapezoid((1+g)*np.exp(-1j*TAU*f*t), t)/T)
one = .55*np.sin(TAU*440*t)*win; three = .8/2.4*(amp[:, None]*np.sin(TAU*f0[:, None]*t)).sum(0)*win
for f in (317, 370, 440, 880): print(f'one note, {f} turns/s: {bal(one, f):.4f}')
F = np.arange(300, 800.01, .5); s = np.array([bal(three, f) for f in F]); s /= s.max()
pk = [i for i in range(1, len(F)-1) if s[i] > s[i-1] and s[i] > s[i+1] and s[i] > .2]
print('three notes, peaks:', [(float(F[i]), round(float(s[i]), 3)) for i in pk], 'largest ripple elsewhere', round(float(max(s[(np.abs(F[:, None]-f0) > 30).all(1) & (F > 340)])), 3))
print('== 2. song matcher (own code, same settings as the film)')
FS, W, H, K = 16000, 2048, 512, 400; w = np.hanning(W)
def spec(y): n = (len(y)-W)//H+1; return np.array([np.abs(np.fft.rfft(y[i*H:i*H+W]*w))[:K] for i in range(n)]).T/(w.sum()/2)
def peaks(S):
    L = np.log(S+1e-6); M = maximum_filter(L, (17, 13)) == L; M[:12] = False; f, t_ = np.where(M); a = S[f, t_]; sec = t_*H//FS; keep = []
    for q in np.unique(sec): j = np.where(sec == q)[0]; keep += list(j[np.argsort(-a[j])[:30]])
    keep = np.array(sorted(keep, key=lambda i: (t_[i], f[i]))); return t_[keep], f[keep], a[keep]
def pairs(t_, f):
    h, tt, P = [], [], []
    for i in range(len(t_)):
        c = [j for j in range(i+1, len(t_)) if 2 <= t_[j]-t_[i] <= 63 and abs(int(f[j])-int(f[i])) <= 127][:8]
        for j in c: h.append((int(f[i]) << 18) | (int(f[j]) << 8) | int(t_[j]-t_[i])); tt.append(t_[i]); P.append((i, j))
    return np.array(h), np.array(tt), P
lib = np.load(D+'lib.npz'); o = np.argsort(lib['h'], kind='stable'); HH, TT, SS = lib['h'][o], lib['t'][o], lib['s'][o]
def look(x):
    t_, f, a = peaks(spec(x)); h, tt, P = pairs(t_, f); lo, hi = np.searchsorted(HH, h), np.searchsorted(HH, h, 'right')
    best = {}; hits = np.zeros(1001, int)
    from collections import Counter
    C = [Counter() for _ in range(1001)]
    for k in range(len(h)):
        for z in range(lo[k], hi[k]): C[SS[z]][TT[z]-tt[k]] += 1; hits[SS[z]] += 1
    b = np.array([max(c.values()) if c else 0 for c in C]); return t_, f, a, h, P, b, hits, C[1000].most_common(1)
song = wav(D+'ode16.wav'); caf = resample_poly(wav(D+'cafe48.wav').mean(1), 1, 3)
def test(t0, c0, L=8., db=0.):
    s_ = song[int(t0*FS):int((t0+L)*FS)]; c = caf[int(c0*FS):int((c0+L)*FS)]; g = np.sqrt((s_**2).mean()/(c**2).mean())*10**(db/20); return s_, s_+g*c, g
s_, x, g = test(14.3, 8.); t_, f, a, h, P, b, hits, top = look(x)
print(f'cafe gain {g:.4f} for equal loudness; {len(t_)} peaks, {len(h)} pairs; right song {b[1000]} in line at {top[0][0]*H/FS:.3f} s, best other {b[:1000].max()}, songs with a match {(hits>0).sum()} (others {(hits[:1000]>0).sum()})')
print('pairs in the index:', len(HH), 'songs:', len(np.unique(SS)))
ct, cf, ca = peaks(spec(s_)); i60 = np.argsort(-ca)[:60]; still = lambda i: ((abs(t_-ct[i]) <= 1) & (abs(f-cf[i]) <= 1)).any()
print('of the 60 strongest song peaks still there with the cafe:', sum(still(i) for i in i60), 'of all', len(ct), ':', sum(still(i) for i in range(len(ct))))
for t0, c0 in ((2., 2.), (6.3+3, 3.), (20., 12.)): r = look(test(t0, c0)[1]); print(f'another 8 s (song {t0} s, cafe {c0} s): right {r[5][1000]}, best other {r[5][:1000].max()}')
for db in (6, 9, 12): r = look(test(14.3, 8., db=db)[1]); print(f'cafe {db} dB louder: right {r[5][1000]}, best other {r[5][:1000].max()}')
f1 = [(f[i]*FS/W, f[j]*FS/W, (t_[j]-t_[i])*H/FS) for i, j in P]; k = np.where(h == 22049041)[0]; print('the pair shown, 22,049,041:', [tuple(np.round(f1[i], 2)) for i in k], '(84<<18|113<<8|17 =', (84 << 18) | (113 << 8) | 17, ')')
print('== 3. ring: four waves plus the average against the full curve')
th = np.linspace(0, TAU, 721); n = np.arange(1, 40)
for tt in (4., 6., 8.): c = np.exp(-n*n*(.05+.008*tt))/np.pi; full = 1/TAU+(c[:, None]*np.cos(n[:, None]*th)).sum(0); four = 1/TAU+(c[:4, None]*np.cos(n[:4, None]*th)).sum(0); print(f't={tt}: largest gap {100*np.abs(full-four).max()/full.max():.1f}% of the peak')
print('== 4. treble clef: how close 400 circles come'); z = np.load(D+'clef.npz')['z']; Z = np.fft.fft(z)/4096; o = np.argsort(-abs(Z)); o = o[o != 0][:400]; Y = np.zeros(4096, complex); Y[o] = Z[o]; e = abs(np.fft.ifft(Y)*4096-(z-z.mean())); print(f'mean miss {100*e.mean()/2:.2f}% of the height, largest {100*e.max()/2:.1f}%')
print('== 5. photo'); from PIL import Image
im = Image.open(D+'photo.png').convert('RGB'); rgb = np.array(im).astype(float); y = np.array(im.convert('YCbCr')).astype(float); print('size', im.size); C = [dctn(y[..., i], norm='ortho') for i in range(3)]; A = np.sort(np.abs(np.stack(C)).ravel())[::-1]; N = A.size
for lab, m in (('9', 9), ('60', 60), ('400', 400), ('3,000', 3000), ('1 in 100', N//100), ('1 in 25', N//25)):
    r = np.stack([idctn(np.where(abs(d) >= A[m-1], d, 0), norm='ortho') for d in C], -1); r = np.array(Image.fromarray(np.clip(r, 0, 255).round().astype('u1'), 'YCbCr').convert('RGB')).astype(float); print(f'{lab} waves: PSNR {10*np.log10(255**2/((r-rgb)**2).mean()):.1f} dB, mean change {abs(r-rgb).mean():.2f} of 255')
Y0 = C[0].copy(); Y0[0, 0] = 0; ix = np.argsort(-abs(Y0).ravel())[:6]; print('strongest brightness waves (down, across):', [(int(i//Y0.shape[1]), int(i % Y0.shape[1])) for i in ix])
print('== 6. ear (Greenwood 1990: F = 165.4 (10^(2.1x) - 0.88))'); gx = lambda F: np.log10(np.asarray(F)/165.4+.88)/2.1
for F_ in (20, 90, 250, 440, 554.37, 659.26, 6000, 12000, 20000): print(F_, 'Hz: %.1f%% of the way from the center end, %.1f mm of 35' % (100*gx(F_), 35*gx(F_)))
erb = lambda F: 24.7*(4.37*F/1000+1)   # width of the ear's own filter at pitch F (Glasberg and Moore 1990)
for a_, b_ in ((0, 1), (1, 2)): m_ = (f0[a_]+f0[b_])/2; print(f'gap {f0[a_]:.0f} to {f0[b_]:.0f} Hz: {f0[b_]-f0[a_]:.0f} Hz, ear filter there {erb(m_):.0f} Hz wide, {35*(gx(f0[b_])-gx(f0[a_])):.1f} mm apart')
