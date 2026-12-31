"""Is the driving field growing or shrinking at the moments looked at in the film?
The film's code uses amplitude .60-.40*cos(1.9*s), s = seconds since the cue. Usage: python3 ring_directions.py cues.json"""
import json,sys,numpy as np
C={(c['id'],c['i']):(c['t0'],c['t1']) for c in json.load(open(sys.argv[1]))['cues']}
w=1.9
t1=C[('c3',1)][0]-.1;te=C[('e1',1)][0]-.1;tf=C[('e1',2)][0]-.1
for n,t0,ts in(('rule 3',t1,(77.0,78.6)),('rule 3, side by side',te,(117,118.5)),('rule 4, side by side',tf,(122.5,))):
    for t in ts:
        s=max(0,t-t0);print(n,t,'amplitude',round(.6-.4*np.cos(w*s),2),'rate',round(.4*w*np.sin(w*s),2))
