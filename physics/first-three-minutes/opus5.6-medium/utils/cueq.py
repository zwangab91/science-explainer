import json
_c={(c['id'],c['i']):(c['t0'],c['t1']) for c in json.load(open('cues.json'))['cues']}
def q(id,i=0,e=0): return _c[(id,i)][e]
