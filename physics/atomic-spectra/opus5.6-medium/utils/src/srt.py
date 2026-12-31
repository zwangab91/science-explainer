import json,sys
f=lambda t:f"{int(t//3600):02}:{int(t//60%60):02}:{int(t%60):02},{int(t%1*1000):03}"
C=json.load(open('cues.json'))['cues']
open(sys.argv[1],'w').write('\n'.join(f"{i+1}\n{f(c['t0'])} --> {f(max(c['t1'],min(c['t1']+.3,C[i+1]['t0'] if i+1<len(C) else 9e9)))}\n{c['text']}\n" for i,c in enumerate(C)))
