import re, json, numpy as np, soundfile as sf
x, sr = sf.read('narr_film.wav')
# --- pauses from the clean narration (digital silence between clips)
hop = int(sr * 0.005)
n = len(x) // hop
env = np.abs(x[:n * hop]).reshape(n, hop).max(1)
quiet = env < 0.004
pauses = []  # (start, dur)
i = 0
while i < n:
    if quiet[i]:
        j = i
        while j < n and quiet[j]: j += 1
        if (j - i) * 0.005 >= 0.12: pauses.append((i * 0.005, (j - i) * 0.005))
        i = j
    else: i += 1
first_speech = np.argmax(~quiet) * 0.005; last_speech = (n - np.argmax(~quiet[::-1])) * 0.005
P = [(s, d) for s, d in pauses if s > first_speech and s + d < last_speech]
# --- subtitles
def ts(t): h, m, s = t.replace(',', '.').split(':'); return int(h) * 3600 + int(m) * 60 + float(s)
blocks = re.split(r'\n\s*\n', open('film.srt').read().strip())
subs = []
for b in blocks:
    L = b.split('\n'); a, e = L[1].split(' --> '); subs.append((ts(a), ts(e), ' '.join(L[2:])))
def syl(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    if not w: return 0
    c = len(re.findall(r'[aeiouy]+', w))
    if w.endswith('e') and not w.endswith(('le', 'ee')) and c > 1: c -= 1
    if w.endswith('ed') and not w.endswith(('ted', 'ded')) and c > 1: c -= 1
    return max(1, c)
NUM = set('zero one two three four five six seven eight nine ten eleven twelve thirteen twenty thirty sixty seventy eighty ninety hundred point percent third thirds squared'.split())
secs = [("Hook: the birthday", 3.9, 21.0), ("The trip", 21.2, 39.3), ("Light clock: idea", 39.9, 64.0), ("Light clock: 3-4-5 triangle", 64.4, 145.4),
        ("The paradox stated", 146.6, 172.5), ("Counting flashes on Ben's map", 173.2, 241.7), ("What broke the tie", 242.4, 252.4),
        ("Map 2, before the turn (2.4, 3, 1.8)", 253.0, 301.0), ("Map 2, the chase (97.6%, 22%, 13.7, 8.2)", 301.8, 365.2),
        ("Map 3 intro; two clocks on Ben's map", 366.3, 405.6), ("Same flash on Ada's map (3.2)", 406.4, 472.3), ("The trip runs (5, 1.8)", 473.2, 503.5),
        ("Now-line and the 6.4-year jump", 504.7, 541.9), ("What Ada sees (telescope)", 542.9, 561.2), ("One picture, two maps (1.33, 12)", 562.3, 636.1),
        ("Flying home; the sum", 637.2, 654.6), ("Three maps; road analogy", 655.6, 682.5), ("Experiments", 683.2, 709.0), ("Recap and ending", 709.8, 729.0)]
rows = []
print(f"{'section':44s} {'start':>6s} {'dur':>6s} {'words':>5s} {'wpm':>5s} {'syl/s art':>9s} {'pause%':>6s} {'nP':>3s} {'medP':>5s} {'maxP':>5s} {'num%':>5s}")
allw = 0
for name, a, b in secs:
    ws = []
    for (s, e, t) in subs:
        if s >= a - 0.3 and s < b: ws += re.findall(r"[A-Za-z']+", t)
    nw = len(ws); ns = sum(syl(w) for w in ws); allw += nw
    pp = [d for s, d in P if s >= a and s + d <= b + 0.05]
    dur = b - a; ptime = sum(pp); nump = sum(1 for w in ws if w.lower() in NUM) / max(1, nw)
    rows.append(dict(name=name, start=a, dur=round(dur, 1), words=nw, wpm=round(nw / dur * 60), art=round(ns / (dur - ptime), 2), pause_frac=round(ptime / dur, 3), n_pauses=len(pp), med_pause=round(float(np.median(pp)), 2) if pp else 0, max_pause=round(max(pp), 2) if pp else 0, num_frac=round(nump, 2)))
    r = rows[-1]
    print(f"{name:44s} {a:6.1f} {dur:6.1f} {nw:5d} {r['wpm']:5d} {r['art']:9.2f} {100*r['pause_frac']:6.1f} {len(pp):3d} {r['med_pause']:5.2f} {r['max_pause']:5.2f} {100*nump:5.0f}")
d = np.array([d for s, d in P])
print('total words', allw, 'speech span', round(last_speech - first_speech, 1), 'overall wpm', round(allw / (last_speech - first_speech) * 60))
print('pauses n', len(d), 'mean', d.mean().round(3), 'median', np.median(d).round(3), 'p10,p25,p75,p90,max', np.percentile(d, [10, 25, 75, 90]).round(2), d.max().round(2), 'cv', (d.std() / d.mean()).round(2), 'pause share', (d.sum() / (last_speech - first_speech)).round(3))
bins = [0.12, 0.3, 0.45, 0.6, 0.8, 1.0, 1.5, 2.0, 3.0, 99]
print('hist', bins, np.histogram(d, bins)[0].tolist())
# most common pause lengths (rounded to 10 ms)
from collections import Counter
c = Counter((np.round(d, 2)).tolist()); print('most common pause lengths', c.most_common(12))
json.dump(dict(rows=rows, pauses=[(round(s, 3), round(dd, 3)) for s, dd in P]), open('pace_film2.json', 'w'))
# long pauses list
print('pauses >= 0.9 s:', [(round(s, 1), round(dd, 2)) for s, dd in P if dd >= 0.9])
