"""Who wins Axelrod's second contest, and how often, under different ways of adding up the scores?
usage: python3 -I who_wins.py OUT.bin [OUT.bin ...]     (files written by contest.cpp)"""
import sys, numpy as np
L = np.array([63, 77, 151, 156, 308]); K = np.arange(31, 94)
for f in sys.argv[1:]:
    D = np.fromfile(f, dtype=np.int32).reshape(-1, 2, 5, 63).astype(float); n = len(D); print(f"--- {f.split('/')[-1]}: {n} contests")
    m = D[:, 0].sum(1)/755/63; a = m.mean(0); o = np.argsort(-a); print('average points a round:', ', '.join(f'k{K[i]} {a[i]:.3f}' for i in o[:12]), '... last:', ', '.join(f'k{K[i]} {a[i]:.3f}' for i in o[-4:]))
    e = (D[:, 0]/L[None, :, None]/63).mean((0, 1)); print('   same, but the five lengths counted equally:', ', '.join(f'k{K[i]} {e[i]:.3f}' for i in np.argsort(-e)[:12]))
    print('spread (standard deviation) of one contest result:', ', '.join(f'k{K[i]} {m[:, i].std():.4f}' for i in o[:8]), '| Tit for Tat minus k42:', f'{(m[:, 61]-m[:, 11]).mean():.4f} +- {(m[:, 61]-m[:, 11]).std():.4f}')
    def w(name, s):   # ties shared
        b = s >= s.max(1, keepdims=True)-1e-9; p = (b/b.sum(1, keepdims=True)).mean(0); q = np.argsort(-p)[:7]; print(f'  {name:58s} Tit for Tat first {100*p[61]:5.1f}% | ' + ', '.join(f'k{K[i]} {100*p[i]:.1f}' for i in q if p[i] > 0))
    w('all five games added up, own twin included (Axelrod)', m); w('all five games added up, twin left out', D[:, 1].sum(1)/755/62)
    w('five games count equally, twin included', (D[:, 0]/L[None, :, None]).mean(1)); w('five games count equally, twin left out', (D[:, 1]/L[None, :, None]).mean(1))
    for q in range(5): w(f'only the {L[q]}-round games, twin included', D[:, 0, q])
    w('each length its own contest, all lengths pooled, twin incl.', D[:, 0].reshape(-1, 63)); w('each length its own contest, all lengths pooled, no twin', D[:, 1].reshape(-1, 63))
