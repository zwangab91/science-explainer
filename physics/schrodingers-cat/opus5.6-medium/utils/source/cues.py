import json
L=json.load(open('/root/f/web/timeline.json'))['lines'] if False else json.load(open('web/timeline.json'))['lines']
def T0(i):return L[i]['t0']
def T1(i):return L[i]['t1']
def w(i,s):
    x=L[i]['text'];return T0(i)+x.index(s)/len(x)*(T1(i)-T0(i))
