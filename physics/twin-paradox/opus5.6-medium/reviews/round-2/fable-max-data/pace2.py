import json,re
C=json.load(open('<project files>/twin-paradox/next-cut/with-mechanical-clock/source/cues.json'))
hook={'h1','h2','h3','h4','h5'}
ones='zero one two three four five six seven eight nine ten eleven twelve'.split()
tens='twenty thirty forty fifty sixty seventy eighty ninety'.split()
def words(t): return re.findall(r"[A-Za-z0-9']+",t)
# strict spoken-quantity counter: number words used as quantities; exclude "one" used as pronoun/determiner ("the slow one","one trip","one flash","one picture","just one" counts (quantity))
def numcount(sent):
    s=sent.lower()
    n=0; hits=[]
    s2=s
    # compound numbers first
    for pat,lab in [(r"nineteen seventy one","1971"),(r"one point eight","1.8"),(r"eight point two","8.2"),(r"eighty percent","80%"),(r"sixty percent","60%"),(r"nearly thirty times","30x")]:
        c=len(re.findall(pat,s2)); 
        if c: n+=c; hits+=[lab]*c; s2=re.sub(pat," ",s2)
    for w in re.findall(r"[a-z']+",s2):
        if w in ones[2:] or w in tens: n+=1; hits.append(w)
    # "one" as a quantity: heuristics
    for m in re.finditer(r"\bone\b",s2):
        ctx=s2[max(0,m.start()-25):m.end()+25]
        if re.search(r"(just one|only one|seen just one|one of his birthdays|one triangle|one flash of light|one map is enough|one trip take)",ctx):
            n+=1; hits.append('one*')
    return n,hits
rows=[]
for L in C['lines']:
    off=4.0 if L['id'] in hook else 0.0
    t=L['t']+off; e=L['e']+off
    txt=' '.join(L['text']); nw=len(words(txt))
    nn=0;hh=[]
    for s in L['text']:
        a,b=numcount(s); nn+=a; hh+=b
    rows.append((L['id'],t,e,nw,nn,hh,len(L['text'])))
tot=sum(r[3] for r in rows); totn=sum(r[4] for r in rows)
print('lines',len(rows),'words',tot,'sentences',sum(r[6] for r in rows),'spoken numbers (strict)',totn)
print('film 768.73 s; narration first word %.2f last word %.2f'%(rows[0][1],rows[-1][2]))
print('overall wpm over whole film %.1f ; over span first-last word %.1f'%(tot/768.73*60,tot/(rows[-1][2]-rows[0][1])*60))
print('words per sentence %.1f'%(tot/sum(r[6] for r in rows)))
sp=sum(r[2]-r[1] for r in rows); print('sum of line durations %.1f s; wpm inside lines %.1f'%(sp,tot/sp*60))
print()
print('%-4s %8s %8s %6s %5s %6s %4s  %s'%('id','start','end','dur','words','wpm','nums','gap_before'))
prev=None
for r in rows:
    gap=(r[1]-prev) if prev is not None else r[1]
    print('%-4s %8.2f %8.2f %6.2f %5d %6.1f %4d  %5.2f  %s'%(r[0],r[1],r[2],r[2]-r[1],r[3],r[3]/(r[2]-r[1])*60,r[4],gap,' '.join(r[5])))
    prev=r[2]
json.dump(rows,open('/tmp/tp2/pace_rows.json','w'))
