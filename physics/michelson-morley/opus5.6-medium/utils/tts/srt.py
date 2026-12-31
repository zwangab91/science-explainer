import json,re
T=json.load(open("/root/mm/tts/timeline.json"));o=[];n=1
def f(x): return f"{int(x//3600):02d}:{int(x%3600//60):02d}:{x%60:06.3f}".replace('.',',')
for l in T["lines"]:
    q=[]
    for p in re.split(r'(?<=[.?]) ',l["text"]):
        while len(p)>84:
            c=p.rfind(', ',0,84); c=c+1 if c>20 else p.rfind(' ',0,84); q.append(p[:c].strip()); p=p[c:].strip()
        q.append(p)
    m=[]
    for p in q:
        if m and len(m[-1])+len(p)<60: m[-1]+=' '+p
        else: m.append(p)
    tot=sum(map(len,m)); s=l["s"]
    for p in m: e=s+(l["e"]-l["s"])*len(p)/tot; o.append(f"{n}\n{f(s)} --> {f(e)}\n{p}\n"); n+=1; s=e
open("/root/mm/out/captions.srt","w").write("\n".join(o))
