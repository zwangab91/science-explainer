import json
C={(c['id'],c['i']):(c['t0'],c['t1']) for c in json.load(open('cues.json'))['cues']}
def q(id,i=0,e=0):return C[(id,i)][e]
