import json,re,difflib
A=json.load(open('/tmp/tp2/asr/film_asr.json'))
num={'zero':'0','one':'1','two':'2','three':'3','four':'4','five':'5','six':'6','seven':'7','eight':'8','nine':'9','ten':'10','sixty':'60','eighty':'80','thirty':'30','nineteen':'19','seventy':'70'}
def norm(s):
    s=s.lower().replace('%',' percent').replace('-',' ')
    s=re.sub(r"[^a-z0-9.' ]"," ",s)
    s=re.sub(r"(?<!\d)\.(?!\d)"," ",s)
    w=[num.get(x,x) for x in s.split()]
    return w
tot=0;err=0;bad=[]
for a in A:
    r=norm(a['ref']);h=norm(a['hyp'])
    sm=difflib.SequenceMatcher(None,r,h)
    e=sum(max(i2-i1,j2-j1) for tag,i1,i2,j1,j2 in sm.get_opcodes() if tag!='equal')
    tot+=len(r);err+=e
    if e: bad.append((a['k'],a['id'],a['start'],e,a['ref'],a['hyp']))
print('sentences',len(A),'ref words',tot,'word errors',err,'WER %.2f%%'%(100*err/tot))
for b in bad: print(b[0],b[1],b[2],'err',b[3],'\n   REF:',b[4],'\n   HYP:',b[5])
