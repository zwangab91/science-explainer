# round-2 pace table. Pauses by the same rule as the voice analyzer (level below p90-25 dB for >=0.18 s), words from speech recognition of the film's own soundtrack.
import json, sys, numpy as np
F = json.load(open('WORK_FOLDER/aud/feat_narr.frames.json')); W = json.load(open('WORK_FOLDER/aud/mix_words.json'))
rms = np.array(F['rms'], float); n = len(rms)
p = 10 ** (rms / 10); k = np.ones(5) / 5; sm = 10 * np.log10(np.convolve(p, k, mode='same') + 1e-30)
thr = np.quantile(sm, 0.9) - 25
quiet = sm < thr
P = []; i = 0
while i < n:
    if quiet[i]:
        j = i
        while j < n and quiet[j]: j += 1
        if j - i >= 18: P.append((i / 100, (j - i) / 100))
        i = j
    else: i += 1
first = np.argmax(~quiet) / 100; last = (n - np.argmax(~quiet[::-1])) / 100
P = [(s, d) for s, d in P if s > first and s + d < last]
d = np.array([x[1] for x in P]); span = last - first
print(f'speech span {first:.2f}-{last:.2f} = {span:.1f} s; words {len(W)}; overall wpm {len(W)/span*60:.0f}; while speaking {len(W)/(span-d.sum())*60:.0f}')
print(f'pauses {len(d)} = {len(d)/span*60:.1f}/min; silent share {d.sum()/span:.3f}; median {np.median(d):.2f}; p25 {np.quantile(d,.25):.2f} p75 {np.quantile(d,.75):.2f} p90 {np.quantile(d,.9):.2f} max {d.max():.2f}')
for g in (1.0, 1.5, 2.0, 2.5, 3.0): print(f'  pauses >= {g}: {(d>=g).sum()}')
secs = [("Hook",4.80,21.66),("The trip",23.75,42.81),("Light clock: slant, same speed",44.60,86.50),("Giant clock and the triangle",88.39,189.73),("Every clock keeps step",189.87,197.13),
 ("Ball against light",198.42,273.03),("Way home: ten and six",275.18,280.43),("The paradox",282.52,312.24),("Counting birthday flashes",314.33,410.16),("The turn",412.25,426.06),
 ("Two roads, straight path",428.75,463.86),("Not for Ada: missing years",467.95,498.69),("'Now'; midpoint flash, Ben's map",500.79,534.30),("Same flash on Ada's map",536.19,557.22),
 ("Trip runs: 1.8",559.71,578.33),("Now-line, turn, 8.2",580.42,630.87),("Nothing happened; gentler turn",631.39,643.18),("Telescope",645.47,683.10),("One map, two maps",685.49,696.91),
 ("Experiments",699.00,734.72),("Recap and ending",736.61,760.63)]
NUM = set('zero one two three four five six seven eight nine ten thirty sixty eighty hundred point percent 1.8 8.2 10 6 5 3 30 60% 80% 1971'.split())
print(f"{'section':34s} {'start':>6s} {'dur':>5s} {'wds':>4s} {'wpm':>4s} {'spk':>4s} {'sil%':>4s} {'nP':>3s} {'maxP':>5s} {'gap after':>9s}")
rows = []
for idx, (name, a, b) in enumerate(secs):
    ws = [w for w in W if a - 0.45 <= w['t'] < b]
    pp = [x for x in P if x[0] >= a - 0.2 and x[0] + x[1] <= b + 0.2]
    dur = b - a; pt = sum(x[1] for x in pp)
    gap = (secs[idx + 1][1] - b) if idx + 1 < len(secs) else 0
    rows.append((name, a, dur, len(ws), len(ws) / dur * 60, len(ws) / max(1e-6, dur - pt) * 60, pt / dur, len(pp), max([x[1] for x in pp] or [0]), gap))
    r = rows[-1]; print(f"{name:34s} {a:6.1f} {dur:5.1f} {r[3]:4d} {r[4]:4.0f} {r[5]:4.0f} {100*r[6]:4.0f} {r[7]:3d} {r[8]:5.2f} {gap:9.2f}")
# long pauses and the words before them
print('\npauses >= 1.2 s (start, length, words before | words after):')
for s, dd in P:
    if dd >= 1.2:
        before = [w['w'] for w in W if w['t'] < s + 0.05][-6:]; after = [w['w'] for w in W if w['t'] >= s + dd - 0.25][:4]
        print(f"  {int(s//60)}:{s%60:05.2f} {dd:4.2f}  …{' '.join(before)} | {' '.join(after)}…")
json.dump(dict(pauses=P, rows=rows), open('WORK_FOLDER/aud/pace3.json', 'w'))
